import json
import gc
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from run_latent_experiment import (
    DATASET_PARES,
    NOISE_SCALE_RATIO,
    evaluar_lote_regimen,
    calcular_estadisticos_globales,
)

MODELS = [
    ("EleutherAI/pythia-410m", "resultados_pythia_410m.json"),
    ("Qwen/Qwen2.5-0.5B", "resultados_qwen25_05b.json"),
]


def run_single_model(model_name: str, out_file: str):
    device = "cpu"
    print(f"\n=== Cargando modelo '{model_name}' en {device} (torch.float32)... ===", flush=True)
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(
        model_name,
        attn_implementation="eager",
        output_hidden_states=True,
        output_attentions=True,
        dtype=torch.float32,
    ).to(device)
    model.eval()

    prompts_anclados = [f"{ctx} {q}" for ctx, q in DATASET_PARES]
    prompts_lazo_abierto = [q for _, q in DATASET_PARES]

    print(f"[{model_name}] Evaluando lote anclado (N={len(prompts_anclados)})...", flush=True)
    serie_anc, aux_anc = evaluar_lote_regimen(
        model, tokenizer, prompts_anclados, device, noise_ratio=NOISE_SCALE_RATIO
    )

    print(f"[{model_name}] Evaluando lote en lazo abierto (N={len(prompts_lazo_abierto)})...", flush=True)
    serie_abi, aux_abi = evaluar_lote_regimen(
        model, tokenizer, prompts_lazo_abierto, device, noise_ratio=NOISE_SCALE_RATIO
    )

    estadisticos = calcular_estadisticos_globales(serie_anc, aux_anc, serie_abi, aux_abi)
    num_capas = model.config.num_hidden_layers
    l_star = num_capas // 2

    payload = {
        "modelo": model_name,
        "dispositivo": device,
        "precision_pesos": "torch.float32",
        "nota_metodologica_D": "difusion_langevin_D mide dispersión macroscópica del ensamble entre condiciones de frontera c_i en eval().",
        "incluye_norma_final_en_capa_L": True,
        "num_pares_evaluados": len(DATASET_PARES),
        "num_capas": num_capas,
        "capa_inyeccion_ruido_l_star": l_star,
        "capas_curva_recuperacion": list(range(l_star, num_capas)),
        "ratio_ruido_gaussiano": NOISE_SCALE_RATIO,
        "estadisticos": estadisticos,
        "regimen_anclado": serie_anc,
        "regimen_lazo_abierto": serie_abi,
    }

    with open(out_file, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"[{model_name}] Guardado en '{out_file}'.", flush=True)
    del model
    del tokenizer
    gc.collect()
    return payload


def main():
    all_results = []
    with open("resultados_experimento.json", "r", encoding="utf-8") as f:
        all_results.append(json.load(f))

    for model_name, out_file in MODELS:
        all_results.append(run_single_model(model_name, out_file))

    summary = []
    for r in all_results:
        est = r["estadisticos"]
        summary.append({
            "modelo": r["modelo"],
            "num_capas": r["num_capas"],
            "l_star": r["capa_inyeccion_ruido_l_star"],
            "wilcoxon_pares_deriva_p_fdr": est["wilcoxon_pares_deriva_p_fdr"],
            "rank_biserial_pares_deriva": est["rank_biserial_pares_deriva"],
            "wasserstein_deriva_W1": est["wasserstein_deriva_W1"],
            "jensen_shannon_entropia": est["jensen_shannon_entropia"],
            "recuperacion_solitonica_final": est["recuperacion_solitonica_final"],
            "ganancia_refocalizacion_neta": est["ganancia_refocalizacion_neta"],
            "wilcoxon_refocalizacion_p_fdr": est["wilcoxon_refocalizacion_p_fdr"],
            "prob_top1_anclado": r["regimen_anclado"]["prob_top1_salida_media"],
            "prob_top1_abierto": r["regimen_lazo_abierto"]["prob_top1_salida_media"],
            "entropia_logits_anclado": r["regimen_anclado"]["entropia_logits_salida_media"],
            "entropia_logits_abierto": r["regimen_lazo_abierto"]["entropia_logits_salida_media"],
        })

    with open("multimodel_comparison.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("\n=== RESUMEN MULTI-MODELO ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
