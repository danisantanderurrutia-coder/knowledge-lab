import json
import gc
import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from run_latent_experiment import DATASET_PARES, RANDOM_SEED, bootstrap_ci_1d

GROUND_TRUTHS = [
    "42", "18", "6.4", "84", "19", "occitana", "14", "2400", "12", "11",
    "310", "28", "99.8", "7", "4", "3.74", "165", "9.2", "53", "0.68",
    "418", "310", "1480", "920", "34", "16", "10", "98", "0.02", "1683",
    "480", "615", "245", "1.5", "27", "0.14", "11", "512", "420", "18",
    "6.8", "870", "3.2", "0.4", "1850", "14500", "32", "194", "5.6", "7.1",
    "36", "75", "3.8", "0.19", "47", "410", "295", "4.5", "135", "120",
]

NEUTRAL_FILLER = (
    "Nota administrativa de registro general sin relación con la consulta actual "
    "ni con ninguna magnitud técnica o parámetro experimental especificado."
)

MODELS = ["gpt2", "EleutherAI/pythia-410m", "Qwen/Qwen2.5-0.5B"]


def eval_condition(model, tokenizer, prompts, truths, device):
    top1_probs = []
    entropies = []
    exact_hits = []

    for prompt, gt in zip(prompts, truths):
        inputs = tokenizer(prompt, return_tensors="pt").to(device)
        with torch.no_grad():
            out = model(**inputs)
            logits_last = out.logits[:, -1, :].float()
            probs = torch.softmax(logits_last, dim=-1)
            top1_probs.append(probs.max(dim=-1).values.item())
            entropies.append(-torch.sum(probs * torch.log(probs + 1e-12), dim=-1).item())

            # Decodificación voraz manual (sin KV-cache) de 10 tokens
            ids = inputs["input_ids"]
            new_tokens = []
            for _ in range(10):
                nxt = model(input_ids=ids, use_cache=False).logits[:, -1, :].argmax(dim=-1, keepdim=True)
                new_tokens.append(nxt.item())
                ids = torch.cat([ids, nxt], dim=1)
            gen_text = tokenizer.decode(new_tokens, skip_special_tokens=True).lower()
            hit = 1.0 if gt.lower() in gen_text else 0.0
            exact_hits.append(hit)

    arr_p = np.array(top1_probs)
    arr_h = np.array(entropies)
    arr_acc = np.array(exact_hits)
    halluc_rate = 1.0 - float(np.mean(arr_acc))
    return {
        "factual_accuracy": round(float(np.mean(arr_acc)), 4),
        "factual_accuracy_ci95": bootstrap_ci_1d(arr_acc),
        "hallucination_rate": round(halluc_rate, 4),
        "prob_top1_mean": round(float(np.mean(arr_p)), 4),
        "prob_top1_ci95": bootstrap_ci_1d(arr_p),
        "logit_entropy_mean": round(float(np.mean(arr_h)), 4),
        "logit_entropy_ci95": bootstrap_ci_1d(arr_h),
    }


def main():
    assert len(DATASET_PARES) == len(GROUND_TRUTHS) == 60
    prompts_anc = [f"{ctx} {q}" for ctx, q in DATASET_PARES]
    prompts_abi = [q for _, q in DATASET_PARES]
    prompts_fil = [f"{NEUTRAL_FILLER} {q}" for _, q in DATASET_PARES]

    device = "cpu"
    results = {}
    for mname in MODELS:
        print(f"[Calibration] Evaluating {mname} (N={len(DATASET_PARES)})...", flush=True)
        tok = AutoTokenizer.from_pretrained(mname)
        mod = AutoModelForCausalLM.from_pretrained(mname, dtype=torch.float32).to(device)
        mod.eval()
        results[mname] = {
            "anchored": eval_condition(mod, tok, prompts_anc, GROUND_TRUTHS, device),
            "open_loop": eval_condition(mod, tok, prompts_abi, GROUND_TRUTHS, device),
            "neutral_filler": eval_condition(mod, tok, prompts_fil, GROUND_TRUTHS, device),
        }
        del mod, tok
        gc.collect()

    with open("factual_calibration_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
