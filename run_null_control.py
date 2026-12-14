"""Control nulo de 'identidad pasiva' para la re-alineación angular.

Pregunta: ¿la recuperación coseno tras el ruido en l* es mayor que la que predice
una simple propagación pasiva del ruido sobre un flujo residual cuya norma crece?

Hipótesis nula (H0): la perturbación eta se transporta sin contracción hasta la capa m
(z_m^pert = z_m^base + eta). Entonces cos_null(m) = cos(z_m^base, z_m^base + eta).
Se compara con el coseno observado en la pasada perturbada real, usando m = L-1
(antes de la normalización final ln_f, que se aplica en hidden_states[L]).
"""
import json
import gc
import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from run_latent_experiment import (
    DATASET_PARES, RANDOM_SEED, NOISE_SCALE_RATIO, forward_con_perturbacion, bootstrap_ci_1d,
)

MODELS = ["gpt2", "EleutherAI/pythia-410m", "Qwen/Qwen2.5-0.5B"]


def run_model(name):
    tok = AutoTokenizer.from_pretrained(name)
    model = AutoModelForCausalLM.from_pretrained(
        name, attn_implementation="eager", dtype=torch.float32
    ).eval()
    L = model.config.num_hidden_layers
    l_star = L // 2
    m = L - 1  # capa previa a la normalización final
    prompts = [f"{c} {q}" for c, q in DATASET_PARES] + [q for _, q in DATASET_PARES]
    obs, null, shuffled = [], [], []
    for i, p in enumerate(prompts):
        seed = RANDOM_SEED + (i % len(DATASET_PARES))
        inp = tok(p, return_tensors="pt")
        with torch.no_grad():
            base = model(**inp, output_hidden_states=True)
        pert, _ = forward_con_perturbacion(
            model.__class__ and model, {**inp, "output_hidden_states": True},
            layer_idx_ruido=l_star - 1, noise_ratio=NOISE_SCALE_RATIO, pair_seed=seed,
        )
        z_l = base.hidden_states[l_star][:, -1, :].float()
        sigma = z_l.std().item() * NOISE_SCALE_RATIO
        g = torch.Generator().manual_seed(seed)
        eta = torch.randn(z_l.shape, generator=g) * sigma
        z_m = base.hidden_states[m][:, -1, :].float()
        cos_null = torch.nn.functional.cosine_similarity(z_m, z_m + eta).item()
        cos_obs = torch.nn.functional.cosine_similarity(
            z_m, pert.hidden_states[m][:, -1, :].float()
        ).item()
        # control 2: ruido de igual magnitud pero inyectado como vector aleatorio de otra semilla
        g2 = torch.Generator().manual_seed(seed + 10_000)
        eta2 = torch.randn(z_l.shape, generator=g2) * sigma
        cos_alt = torch.nn.functional.cosine_similarity(z_m, z_m + eta2).item()
        obs.append(cos_obs); null.append(cos_null); shuffled.append(cos_alt)
    obs, null = np.array(obs), np.array(null)
    gap = obs - null
    out = {
        "modelo": name, "num_capas": L, "l_star": l_star, "capa_comparacion": m,
        "n_prompts": len(prompts),
        "cos_observado_medio": round(float(obs.mean()), 4),
        "cos_nulo_pasivo_medio": round(float(null.mean()), 4),
        "brecha_observado_menos_nulo": round(float(gap.mean()), 4),
        "brecha_ci95": bootstrap_ci_1d(gap),
        "fraccion_prompts_obs_mayor_que_nulo": round(float((gap > 0).mean()), 4),
    }
    del model, tok
    gc.collect()
    return out


def main():
    res = []
    for name in MODELS:
        print(f"[null-control] {name}", flush=True)
        res.append(run_model(name))
        print(json.dumps(res[-1], indent=1), flush=True)
    with open("null_control_results.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
