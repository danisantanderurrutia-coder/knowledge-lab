import json
import os
import numpy as np
import matplotlib.pyplot as plt

INPUT_RESULTS = "resultados_experimento.json"
FIGURES_DIR = "paper_figures"
MANIFEST_FILE = "figures_manifest.json"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.alpha": 0.25,
    "grid.linestyle": "--",
})


def main():
    if not os.path.exists(INPUT_RESULTS):
        raise FileNotFoundError(f"No se encontró '{INPUT_RESULTS}'. Ejecuta primero run_latent_experiment.py.")

    with open(INPUT_RESULTS, "r", encoding="utf-8") as f:
        data = json.load(f)

    os.makedirs(FIGURES_DIR, exist_ok=True)

    modelo = data["modelo"]
    n_pares = data["num_pares_evaluados"]
    num_capas = data["num_capas"]
    capas = np.arange(1, num_capas + 1)

    anc = data["regimen_anclado"]
    abi = data["regimen_lazo_abierto"]
    est = data["estadisticos"]

    manifest = []

    # FIGURA 1: Regla de Tres (Deriva RMS, Entropía Normalizada y Norma Radial)
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.2), dpi=300)

    axes[0].plot(capas, anc["deriva_langevin_media"], "o-", color="#1d4ed8", lw=2, label="Anclado ($\\Pi_{\\text{obs}} > 0$)")
    axes[0].plot(capas, abi["deriva_langevin_media"], "s--", color="#dc2626", lw=2, label="Lazo Abierto ($\\Pi_{\\text{obs}} \\to 0$)")
    axes[0].set_title(f"A. Deriva RMS ($W_1 = {est['wasserstein_deriva_W1']}$)")
    axes[0].set_xlabel("Capa Transformer ($l$)")
    axes[0].set_ylabel("$\\|\\Delta \\mathbf{z}_l\\|_2 / \\sqrt{d}$")
    axes[0].legend(frameon=False)

    axes[1].plot(capas, anc["entropia_atencion"], "o-", color="#1d4ed8", lw=2, label="Anclado")
    axes[1].plot(capas, abi["entropia_atencion"], "s--", color="#dc2626", lw=2, label="Lazo Abierto")
    axes[1].set_title(f"B. Entropía Atención ($D_{{JS}} = {est['jensen_shannon_entropia']}$)")
    axes[1].set_xlabel("Capa Transformer ($l$)")
    axes[1].set_ylabel("$\\tilde{H}_l = H_l / \\ln(T)$")

    axes[2].plot(capas, anc["norma_radial_rms"], "o-", color="#0f766e", lw=2, label="Norma Radial RMS")
    axes[2].plot(capas, anc["varianza_latente"], "^:", color="#64748b", lw=1.8, label="Varianza Transversal")
    axes[2].set_title("C. Confinamiento Radial y LayerNorm")
    axes[2].set_xlabel("Capa Transformer ($l$)")
    axes[2].set_ylabel("Magnitud en $\\mathcal{Z}$")
    axes[2].legend(frameon=False)

    plt.tight_layout()
    fig1_path = os.path.join(FIGURES_DIR, "fig1_regla_de_tres.png")
    plt.savefig(fig1_path, dpi=300)
    plt.close()

    manifest.append({
        "id": "fig_1",
        "filename": "fig1_regla_de_tres.png",
        "path": fig1_path,
        "title": "Evolución capa por capa de la Regla de Tres en el espacio latente",
        "caption": (
            f"Comparación de observables hidrodinámicos de grano grueso en {modelo} (N={n_pares} pares). "
            f"(A) Desplazamiento RMS de deriva de Langevin (W_1 = {est['wasserstein_deriva_W1']}, p_FDR = {est['wilcoxon_deriva_p_fdr']}). "
            f"(B) Entropía de atención normalizada por longitud de contexto (D_JS = {est['jensen_shannon_entropia']}). "
            "(C) Expansión radial en bloques Pre-LN y proyección final sobre la frontera esférica S^{d-1}."
        )
    })

    # FIGURA 2: Perturbación Solitónica (Re-focalización tras ruido en l*)
    capas_rec = np.array(data["capas_curva_recuperacion"]) + 1
    l_star = data["capa_inyeccion_ruido_l_star"] + 1

    fig, ax = plt.subplots(figsize=(7.2, 4.3), dpi=300)
    ax.plot(capas_rec, anc["recuperacion_coseno_ruido"], "o-", color="#1d4ed8", lw=2.2,
            label=f"Régimen Anclado ($\\Delta R = {est['ganancia_refocalizacion_anclado']:+.4f}$)")
    ax.plot(capas_rec, abi["recuperacion_coseno_ruido"], "s--", color="#dc2626", lw=2.2,
            label=f"Lazo Abierto ($\\Delta R = {est['ganancia_refocalizacion_abierto']:+.4f}$)")
    ax.axvline(l_star, color="#475569", linestyle=":", lw=1.5, label=f"Inyección $\\mathcal{{N}}(0, \\sigma^2 I)$ en $l^*={l_star}$")

    ax.set_title(f"Estabilidad Solitónica: Re-focalización Angular Tras Ruido ($p_{{FDR}} = {est['wilcoxon_refocalizacion_p_fdr']}$)")
    ax.set_xlabel("Capa Transformer ($l \\geq l^*$)")
    ax.set_ylabel("Similitud Coseno $R_{\\text{sol}}(l)$ respecto a trayectoria base")
    ax.set_ylim(min(0.5, min(anc["recuperacion_coseno_ruido"]) - 0.05), 1.02)
    ax.legend(frameon=False)

    plt.tight_layout()
    fig2_path = os.path.join(FIGURES_DIR, "fig2_perturbacion_solitonica.png")
    plt.savefig(fig2_path, dpi=300)
    plt.close()

    manifest.append({
        "id": "fig_2",
        "filename": "fig2_perturbacion_solitonica.png",
        "path": fig2_path,
        "title": "Curva de re-focalización solitónica tras perturbación gaussiana en capa intermedia",
        "caption": (
            f"Recuperación de alineación angular R_sol(l) tras inyectar ruido gaussiano calibrado (ratio = {data['ratio_ruido_gaussiano']}) "
            f"en la capa intermedia l*={l_star} de {modelo}. La contracción angular neta (Delta R_sol = {est['ganancia_refocalizacion_neta']:+.4f}, "
            f"test unilateral de Wilcoxon p_FDR = {est['wilcoxon_refocalizacion_p_fdr']}) evalúa la curvatura restauradora del atractor."
        )
    })

    # FIGURA 3: Paradoja de Certeza en Lazo Abierto (Friston Pi_obs -> 0)
    fig, axes = plt.subplots(1, 2, figsize=(9.5, 4.0), dpi=300)

    regimenes = ["Anclado\n($\\Pi_{\\text{obs}} > 0$)", "Lazo Abierto\n($\\Pi_{\\text{obs}} \\to 0$)"]
    probs_top1 = [anc["prob_top1_salida_media"], abi["prob_top1_salida_media"]]
    entropias_logits = [anc["entropia_logits_salida_media"], abi["entropia_logits_salida_media"]]

    bars1 = axes[0].bar(regimenes, probs_top1, color=["#1d4ed8", "#dc2626"], width=0.5)
    axes[0].set_title("A. Probabilidad Top-1 Emitida (Certeza Aparente)")
    axes[0].set_ylabel("$\\max_w P(w_{T+1} \\mid \\mathbf{z}_L)$")
    axes[0].set_ylim(0, max(probs_top1) * 1.25 + 0.05)
    for b in bars1:
        axes[0].text(b.get_x() + b.get_width() / 2, b.get_height() + 0.01, f"{b.get_height():.3f}", ha="center", fontsize=9)

    bars2 = axes[1].bar(regimenes, entropias_logits, color=["#0f766e", "#d97706"], width=0.5)
    axes[1].set_title("B. Entropía de Distribución de Salida (nats)")
    axes[1].set_ylabel("$H(P_{\\text{vocab}})$")
    axes[1].set_ylim(0, max(entropias_logits) * 1.25 + 0.2)
    for b in bars2:
        axes[1].text(b.get_x() + b.get_width() / 2, b.get_height() + 0.05, f"{b.get_height():.2f}", ha="center", fontsize=9)

    plt.tight_layout()
    fig3_path = os.path.join(FIGURES_DIR, "fig3_certeza_lazo_abierto.png")
    plt.savefig(fig3_path, dpi=300)
    plt.close()

    manifest.append({
        "id": "fig_3",
        "filename": "fig3_certeza_lazo_abierto.png",
        "path": fig3_path,
        "title": "Estabilidad interna y confianza de emisión en régimen de lazo abierto",
        "caption": (
            f"Comparación de la distribución final de vocabulario en {modelo} entre consultas con anclaje factual y consultas sobre "
            "entidades sintéticas sin contexto (lazo abierto). En ausencia de error de predicción ascendente, el sistema colapsa hacia "
            "mínimos locales de V_prior manteniendo alta confianza de emisión."
        )
    })

    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"Generadas {len(manifest)} figuras en '{FIGURES_DIR}/' y manifiesto en '{MANIFEST_FILE}'.")


if __name__ == "__main__":
    main()
