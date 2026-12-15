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
    l_star_1based = num_capas // 2

    payload = {
        "modelo": model_name,
        "dispositivo": device,
        "precision_pesos": "torch.float32",
        "nota_metodologica_D": "difusion_langevin_D mide dispersión macroscópica del ensamble entre condiciones de frontera c_i en eval().",
        "indexacion_capas": "1-based (capa l* = floor(L/2) corresponde al bloque 0-based l*-1).",
        "incluye_norma_final_en_capa_L": False,
        "num_pares_evaluados": len(DATASET_PARES),
        "num_capas": num_capas - 1,
        "capa_inyeccion_ruido_l_star": l_star_1based,
        "capas_curva_recuperacion": list(range(l_star_1based, num_capas)),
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
        ci = est.get("intervalos_confianza_bootstrap_95", {})
        summary.append({
            "modelo": r["modelo"],
            "num_pares": r["num_pares_evaluados"],
            "num_capas": r["num_capas"],
            "l_star": r["capa_inyeccion_ruido_l_star"],
            "wilcoxon_pares_deriva_p_fdr": est["wilcoxon_pares_deriva_p_fdr"],
            "rank_biserial_pares_deriva": est["rank_biserial_pares_deriva"],
            "rank_biserial_ci95": ci.get("rank_biserial_pares_deriva_ci95"),
            "cliffs_delta_deriva": est["cliffs_delta_deriva"],
            "cliffs_delta_ci95": ci.get("cliffs_delta_deriva_ci95"),
            "wasserstein_deriva_W1": est["wasserstein_deriva_W1"],
            "wilcoxon_pares_entropia_p_fdr": est["wilcoxon_pares_entropia_p_fdr"],
            "jensen_shannon_entropia": est["jensen_shannon_entropia"],
            "recuperacion_solitonica_final": est["recuperacion_solitonica_final"],
            "ganancia_refocalizacion_neta": est["ganancia_refocalizacion_neta"],
            "ganancia_refocalizacion_ci95": ci.get("ganancia_refocalizacion_neta_ci95"),
            "wilcoxon_refocalizacion_p_fdr": est["wilcoxon_refocalizacion_p_fdr"],
            "prob_top1_anclado": r["regimen_anclado"]["prob_top1_salida_media"],
            "prob_top1_anclado_ci95": ci.get("prob_top1_anclado_ci95"),
            "prob_top1_abierto": r["regimen_lazo_abierto"]["prob_top1_salida_media"],
            "prob_top1_abierto_ci95": ci.get("prob_top1_abierto_ci95"),
            "entropia_logits_anclado": r["regimen_anclado"]["entropia_logits_salida_media"],
            "entropia_logits_abierto": r["regimen_lazo_abierto"]["entropia_logits_salida_media"],
        })

    with open("multimodel_comparison.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    print("\n=== RESUMEN MULTI-MODELO (N=60) ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
