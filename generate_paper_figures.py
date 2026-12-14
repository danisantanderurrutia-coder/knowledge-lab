import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

FIGURES_DIR = "paper_figures"
MANIFEST_FILE = "figures_manifest.json"

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.25, "grid.linestyle": "--",
})

T = {
    "es": {
        "anc": "Anclado ($\\Pi_{\\mathrm{obs}}>0$)", "abi": "Lazo abierto ($\\Pi_{\\mathrm{obs}}=0$)", "fil": "Relleno neutro",
        "layer": "Capa Transformer ($l$)", "f1a": "A. Deriva RMS", "f1b": "B. Entropía de atención normalizada",
        "f1c": "C. Norma radial RMS del flujo residual", "radial": "Norma radial RMS",
        "f2a": "A. Re-alineación angular (gpt2)", "f2b": "B. Observado menos nulo pasivo en $L-1$",
        "cos": "Coseno con la trayectoria base", "gap": "$R_{\\mathrm{ang}}-R_{\\mathrm{null}}$ (IC 95%)",
        "inj": "Inyección en $l^*=%d$", "f3a": "A. Probabilidad top-1", "f3b": "B. Exactitud factual",
        "p": "Probabilidad top-1", "acc": "Exactitud (coincidencia exacta)",
    },
    "en": {
        "anc": "Anchored ($\\Pi_{\\mathrm{obs}}>0$)", "abi": "Open loop ($\\Pi_{\\mathrm{obs}}=0$)", "fil": "Neutral filler",
        "layer": "Transformer layer ($l$)", "f1a": "A. RMS drift", "f1b": "B. Normalized attention entropy",
        "f1c": "C. Residual-stream radial RMS norm", "radial": "Radial RMS norm",
        "f2a": "A. Angular re-alignment (gpt2)", "f2b": "B. Observed minus passive null at $L-1$",
        "cos": "Cosine with base trajectory", "gap": "$R_{\\mathrm{ang}}-R_{\\mathrm{null}}$ (95% CI)",
        "inj": "Injection at $l^*=%d$", "f3a": "A. Top-1 probability", "f3b": "B. Factual accuracy",
        "p": "Top-1 probability", "acc": "Accuracy (exact match)",
    },
}
SHORT = {"gpt2": "GPT-2", "EleutherAI/pythia-410m": "Pythia-410M", "Qwen/Qwen2.5-0.5B": "Qwen2.5-0.5B"}


def load(name):
    with open(name, "r", encoding="utf-8") as f:
        return json.load(f)


def make(lang, data, null, calib):
    t = T[lang]
    L = data["num_capas"]
    capas = np.arange(1, L + 1)
    anc, abi, est = data["regimen_anclado"], data["regimen_lazo_abierto"], data["estadisticos"]
    l_star = data["capa_inyeccion_ruido_l_star"]
    out = {}

    fig, ax = plt.subplots(1, 3, figsize=(14, 4.2), dpi=300)
    ax[0].plot(capas, anc["deriva_langevin_media"], "o-", color="#1d4ed8", label=t["anc"])
    ax[0].plot(capas, abi["deriva_langevin_media"], "s--", color="#dc2626", label=t["abi"])
    ax[0].set_title(t["f1a"] + f" ($W_1={est['wasserstein_deriva_W1']}$)")
    ax[0].set_xlabel(t["layer"]); ax[0].set_ylabel("$\\|\\Delta z_l\\|_2/\\sqrt{d}$"); ax[0].legend(frameon=False)
    ax[1].plot(capas, anc["entropia_atencion"], "o-", color="#1d4ed8")
    ax[1].plot(capas, abi["entropia_atencion"], "s--", color="#dc2626")
    ax[1].set_title(t["f1b"]); ax[1].set_xlabel(t["layer"]); ax[1].set_ylabel("$\\tilde H_l=H_l/\\ln T$")
    ax[2].plot(capas, anc["norma_radial_rms"], "o-", color="#0f766e")
    ax[2].set_title(t["f1c"]); ax[2].set_xlabel(t["layer"]); ax[2].set_ylabel(t["radial"])
    plt.tight_layout(); p = os.path.join(FIGURES_DIR, f"fig1_regla_de_tres_{lang}.png"); plt.savefig(p, dpi=300); plt.close()
    out["fig1"] = p

    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.2), dpi=300, gridspec_kw={"width_ratios": [1.1, 1]})
    cr = np.array(data["capas_curva_recuperacion"])
    ax[0].plot(cr, anc["recuperacion_coseno_ruido"], "o-", color="#1d4ed8", label=t["anc"])
    ax[0].plot(cr, abi["recuperacion_coseno_ruido"], "s--", color="#dc2626", label=t["abi"])
    ax[0].axvline(l_star, color="#475569", ls=":", label=t["inj"] % l_star)
    ax[0].set_title(t["f2a"]); ax[0].set_xlabel(t["layer"]); ax[0].set_ylabel(t["cos"]); ax[0].legend(frameon=False)
    names = [SHORT[r["modelo"]] for r in null]
    gaps = np.array([r["brecha_observado_menos_nulo"] for r in null])
    lo = gaps - np.array([r["brecha_ci95"][0] for r in null])
    hi = np.array([r["brecha_ci95"][1] for r in null]) - gaps
    ax[1].bar(names, gaps, yerr=[lo, hi], color="#64748b", capsize=5)
    ax[1].axhline(0, color="black", lw=1)
    ax[1].set_title(t["f2b"]); ax[1].set_ylabel(t["gap"])
    plt.tight_layout(); p = os.path.join(FIGURES_DIR, f"fig2_perturbacion_angular_{lang}.png"); plt.savefig(p, dpi=300); plt.close()
    out["fig2"] = p

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.2), dpi=300)
    models = list(calib.keys())
    conds = [("anchored", t["anc"], "#1d4ed8"), ("open_loop", t["abi"], "#dc2626"), ("neutral_filler", t["fil"], "#94a3b8")]
    x = np.arange(len(models)); w = 0.26
    for j, (ck, lab, col) in enumerate(conds):
        pm = np.array([calib[m][ck]["prob_top1_mean"] for m in models])
        pe = np.array([calib[m][ck]["prob_top1_ci95"] for m in models])
        ax[0].bar(x + (j - 1) * w, pm, w, yerr=[pm - pe[:, 0], pe[:, 1] - pm], color=col, capsize=3, label=lab)
        am = np.array([calib[m][ck]["factual_accuracy"] for m in models])
        ae = np.array([calib[m][ck]["factual_accuracy_ci95"] for m in models])
        ax[1].bar(x + (j - 1) * w, am, w, yerr=[am - ae[:, 0], ae[:, 1] - am], color=col, capsize=3)
    for a, tt, yl in ((ax[0], t["f3a"], t["p"]), (ax[1], t["f3b"], t["acc"])):
        a.set_xticks(x); a.set_xticklabels([SHORT[m] for m in models]); a.set_title(tt); a.set_ylabel(yl)
    ax[0].legend(frameon=False, fontsize=8)
    plt.tight_layout(); p = os.path.join(FIGURES_DIR, f"fig3_certeza_y_exactitud_{lang}.png"); plt.savefig(p, dpi=300); plt.close()
    out["fig3"] = p
    return out


def main():
    os.makedirs(FIGURES_DIR, exist_ok=True)
    data = load("resultados_experimento.json")
    null = load("null_control_results.json")
    calib = load("factual_calibration_results.json")
    manifest = []
    for lang, jf in (("es", "latent_dynamics_research.json"), ("en", "latent_dynamics_research_en.json")):
        files = make(lang, data, null, calib)
        rn = load(jf)["metadata"]["results_narrative"]
        for i, key in enumerate(("fig1", "fig2", "fig3"), start=1):
            manifest.append({
                "id": f"fig_{i}_{lang}", "lang": lang, "filename": os.path.basename(files[key]),
                "path": files[key], "title": f"{'Figure' if lang == 'en' else 'Figura'} {i}",
                "caption": rn[f"fig{i}_caption"],
            })
    with open(MANIFEST_FILE, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Generadas {len(manifest)} figuras (ES/EN) en '{FIGURES_DIR}/'.")


if __name__ == "__main__":
    main()
