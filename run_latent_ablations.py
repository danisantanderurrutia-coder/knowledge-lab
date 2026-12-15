import json
import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from run_latent_experiment import (
    DATASET_PARES,
    MODEL_NAME,
    RANDOM_SEED,
    forward_con_perturbacion,
    evaluar_lote_regimen,
    calcular_estadisticos_globales,
    bootstrap_ci_1d,
)

OUTPUT_ABLATIONS = "ablation_results.json"

NEUTRAL_FILLER = (
    "Nota administrativa de registro general sin relación con la consulta actual "
    "ni con ninguna magnitud técnica o parámetro experimental especificado."
)


def eval_perturbation_condition(model, tokenizer, prompts, device, l_star_1based, noise_ratio):
    num_capas = model.config.num_hidden_layers
    l_star_idx = l_star_1based - 1
    cos_t0_list = []
    cos_final_list = []
    for i, prompt in enumerate(prompts):
        inputs = tokenizer(prompt, return_tensors="pt").to(device)
        out_base, _ = forward_con_perturbacion(model, inputs, layer_idx_ruido=None)
        out_pert, cos_t0 = forward_con_perturbacion(
            model,
            inputs,
            layer_idx_ruido=l_star_idx,
            noise_ratio=noise_ratio,
            pair_seed=RANDOM_SEED + i,
        )
        z_b = out_base.hidden_states[num_capas - 1][:, -1, :].float().squeeze(0)
        z_p = out_pert.hidden_states[num_capas - 1][:, -1, :].float().squeeze(0)
        cos_f = torch.nn.functional.cosine_similarity(z_b.unsqueeze(0), z_p.unsqueeze(0)).item()
        cos_t0_list.append(cos_t0)
        cos_final_list.append(cos_f)

    arr0 = np.array(cos_t0_list)
    arrf = np.array(cos_final_list)
    gain = arrf - arr0
    return {
        "cos_t0_mean": round(float(np.mean(arr0)), 4),
        "cos_final_mean": round(float(np.mean(arrf)), 4),
        "delta_r_sol_mean": round(float(np.mean(gain)), 4),
        "delta_r_sol_ci95": bootstrap_ci_1d(gain),
        "delta_r_sol_std": round(float(np.std(gain)), 4),
    }


def main():
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        attn_implementation="eager",
        output_hidden_states=True,
        output_attentions=True,
        dtype=torch.float32,
    ).to(device)
    model.eval()

    prompts_anclados = [f"{ctx} {q}" for ctx, q in DATASET_PARES]
    prompts_abiertos = [q for _, q in DATASET_PARES]
    prompts_abiertos_len_matched = [f"{NEUTRAL_FILLER} {q}" for _, q in DATASET_PARES]

    sigma_sweep = []
    for sigma in [0.25, 0.50, 0.75, 1.00]:
        anc_res = eval_perturbation_condition(model, tokenizer, prompts_anclados, device, l_star_1based=6, noise_ratio=sigma)
        abi_res = eval_perturbation_condition(model, tokenizer, prompts_abiertos, device, l_star_1based=6, noise_ratio=sigma)
        sigma_sweep.append({
            "noise_ratio": sigma,
            "l_star": 6,
            "anchored": anc_res,
            "open_loop": abi_res,
        })

    layer_sweep = []
    for l_star_1based in [3, 6, 9]:
        anc_res = eval_perturbation_condition(model, tokenizer, prompts_anclados, device, l_star_1based=l_star_1based, noise_ratio=0.50)
        abi_res = eval_perturbation_condition(model, tokenizer, prompts_abiertos, device, l_star_1based=l_star_1based, noise_ratio=0.50)
        layer_sweep.append({
            "l_star": l_star_1based,
            "noise_ratio": 0.50,
            "anchored": anc_res,
            "open_loop": abi_res,
        })

    serie_anc, aux_anc = evaluar_lote_regimen(model, tokenizer, prompts_anclados, device, noise_ratio=0.50)
    serie_len, aux_len = evaluar_lote_regimen(model, tokenizer, prompts_abiertos_len_matched, device, noise_ratio=0.50)
    est_len = calcular_estadisticos_globales(serie_anc, aux_anc, serie_len, aux_len)

    payload = {
        "modelo": MODEL_NAME,
        "num_pares": len(DATASET_PARES),
        "indexacion_capas": "1-based",
        "sigma_sweep": sigma_sweep,
        "layer_sweep": layer_sweep,
        "length_matched_control": {
            "wilcoxon_pares_deriva_p_fdr": est_len["wilcoxon_pares_deriva_p_fdr"],
            "rank_biserial_pares_deriva": est_len["rank_biserial_pares_deriva"],
            "rank_biserial_ci95": est_len["intervalos_confianza_bootstrap_95"]["rank_biserial_pares_deriva_ci95"],
            "jensen_shannon_entropia": est_len["jensen_shannon_entropia"],
            "ganancia_refocalizacion_anclado": est_len["ganancia_refocalizacion_anclado"],
            "ganancia_refocalizacion_abierto_len_matched": est_len["ganancia_refocalizacion_abierto"],
            "prob_top1_anclado": serie_anc["prob_top1_salida_media"],
            "prob_top1_abierto_len_matched": serie_len["prob_top1_salida_media"],
        },
    }

    with open(OUTPUT_ABLATIONS, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"Ablaciones (N={len(DATASET_PARES)}) completadas y guardadas en '{OUTPUT_ABLATIONS}'.")


if __name__ == "__main__":
    main()
