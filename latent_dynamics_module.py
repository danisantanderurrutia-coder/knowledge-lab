# latent_dynamics_module.py
# Módulo autocontenido para integrar la División 5:
# "Dinámica Estocástica en Espacios Latentes" (6 pestañas interactivas + Deep Theory Explorer)
# dentro de build_static_pages.py -> index.html.

import json
from pathlib import Path


def _extract_pytorch_snippets(script_text: str) -> dict:
    """Extrae bloques exactos de run_latent_experiment.py para el puente Ecuación-Código."""
    lines = script_text.splitlines()

    def slice_lines(start_marker: str, end_marker: str) -> str:
        s_idx = 0
        e_idx = len(lines)
        for i, line in enumerate(lines):
            if start_marker in line and s_idx == 0:
                s_idx = i
            elif s_idx > 0 and end_marker in line:
                e_idx = i
                break
        return "\n".join(lines[s_idx:e_idx]).strip()

    return {
        "sub_3_1": slice_lines("for l in range(num_capas):", "ganancia_neta = recuperacion_lote"),
        "sub_3_2": slice_lines("def forward_con_perturbacion(", "return outputs, estado_inyeccion"),
        "sub_3_3": slice_lines("prompts_anclados = [", "estadisticos = calcular_estadisticos_globales"),
        "sub_3_4": slice_lines("def calcular_estadisticos_globales(", "def main():"),
    }


def get_latent_dynamics_assets() -> tuple[str, str]:
    """Retorna (section_html, scripts_js) listos para inyectar en build_static_pages.py."""
    base_dir = Path(__file__).parent
    research_json_text = (base_dir / "latent_dynamics_research.json").read_text(encoding="utf-8")
    research_en_json_text = (base_dir / "latent_dynamics_research_en.json").read_text(encoding="utf-8")
    experiment_py_text = (base_dir / "run_latent_experiment.py").read_text(encoding="utf-8")
    figures_py_text = (base_dir / "generate_paper_figures.py").read_text(encoding="utf-8")
    latex_ts_text = (base_dir / "latexAssembler.ts").read_text(encoding="utf-8")

    research_data = json.loads(research_json_text)
    research_en_data = json.loads(research_en_json_text)
    snippets = _extract_pytorch_snippets(experiment_py_text)

    def _opt(name):
        p = base_dir / name
        return p.read_text(encoding="utf-8").replace("</script>", "<\\/script>") if p.exists() else "null"

    multimodel_js = _opt("multimodel_comparison.json")
    calibration_js = _opt("factual_calibration_results.json")
    nullcontrol_js = _opt("null_control_results.json")

    real_results_path = base_dir / "resultados_experimento.json"
    real_results_js = (
        real_results_path.read_text(encoding="utf-8").replace("</script>", "<\\/script>")
        if real_results_path.exists()
        else "null"
    )

    research_js = json.dumps(research_data, ensure_ascii=False).replace("</script>", "<\\/script>")
    research_en_js = json.dumps(research_en_data, ensure_ascii=False).replace("</script>", "<\\/script>")
    experiment_js = json.dumps(experiment_py_text, ensure_ascii=False).replace("</script>", "<\\/script>")
    figures_py_js = json.dumps(figures_py_text, ensure_ascii=False).replace("</script>", "<\\/script>")
    latex_ts_js = json.dumps(latex_ts_text, ensure_ascii=False).replace("</script>", "<\\/script>")
    research_pretty_js = json.dumps(
        json.dumps(research_data, indent=2, ensure_ascii=False), ensure_ascii=False
    ).replace("</script>", "<\\/script>")
    snippets_js = json.dumps(snippets, ensure_ascii=False).replace("</script>", "<\\/script>")

    section_html = r"""
    <!-- =====================================================================
         DIVISIÓN 5: DINÁMICA ESTOCÁSTICA EN ESPACIOS LATENTES (6 PESTAÑAS · v3.0)
         ===================================================================== -->
    <section id="view-latente" class="view-section">
      <div class="paper-masthead">
        <div class="paper-pretitle">DIVISIÓN 5 · INVESTIGACIONES FÍSICAS &amp; HIDRODINÁMICA LATENTE (v3.0 · DEEP EXPLORER)</div>
        <h1 class="paper-headline">Dinámica Estocástica e Invariancia en Espacios Latentes: De Langevin a Atractores de Baja Entropía</h1>
        <div class="paper-byline">
          <b>Autor:</b> Daniel Sebastián Santander Urrutia &nbsp;|&nbsp;
          <b>Afiliación:</b> Geofísica y Física de Sistemas Complejos — Universidad de Chile / CAU Kiel &nbsp;|&nbsp;
          <b>Protocolo:</b> Regla de Tres + PyTorch v2.6 (17 Métricas) + Formato ISSRA
        </div>
        <div class="paper-abstract">
          <b>Abstract:</b> Modelo hidrodinámico equivalente de grano grueso (<i>coarse-grained model</i>) que mapea la evolución de representaciones en la variedad latente \(\mathcal{Z} \subset \mathbb{R}^d\) hacia una SDE de Langevin, la ecuación de Fokker-Planck, la transformación de Madelung y una NLSE efectiva con relajación hacia estados fundamentales \(E_0\). Haz clic en cualquier ecuación o concepto para desplegar su deducción paso a paso, origen histórico y bloque exacto en PyTorch.
        </div>
      </div>

      <!-- Navegación de 6 pestañas -->
      <div class="segmented-group" id="latente-nav" style="margin-bottom: 18px; flex-wrap: wrap;">
        <button class="seg-btn active" onclick="switchLatentTab(0, this)">1. Grafo de Flujo</button>
        <button class="seg-btn" onclick="switchLatentTab(1, this)">2. Teoría &amp; PyTorch</button>
        <button class="seg-btn" onclick="switchLatentTab(2, this)">3. Simulador Lazo Abierto</button>
        <button class="seg-btn" onclick="switchLatentTab(3, this)">4. Laboratorio &amp; Figuras</button>
        <button class="seg-btn" onclick="switchLatentTab(4, this)">5. Repositorio IDE</button>
        <button class="seg-btn" onclick="switchLatentTab(5, this)">6. Ensamblador .tex</button>
      </div>

      <!-- PESTAÑA 1: GRAFO DE FLUJO INFORMACIONAL -->
      <div id="lat-tab-0" class="sub-view active">
        <div class="info-card">
          <h3 style="margin-top:0;">🗺️ Grafo de Flujo Informacional (De la Variedad al Estado Fundamental)</h3>
          <p style="font-size:0.9rem; color:var(--text-muted); margin-bottom:14px;">
            Haz clic en cualquier nodo de la tubería matemática (o en la bifurcación de Lazo Abierto) para inspeccionar su intuición geométrica, ecuación en KaTeX y abrir su deducción completa paso a paso.
          </p>
          <div class="lat-graph-grid">
            <div class="lat-svg-wrap">
              <svg id="lat-flow-svg" viewBox="0 0 860 340" width="100%" style="display:block; min-height:290px;">
                <defs>
                  <marker id="arrow-main" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--accent)"></path>
                  </marker>
                  <marker id="arrow-warn" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                    <path d="M 0 1 L 10 5 L 0 9 z" fill="#E11D48"></path>
                  </marker>
                </defs>
                <!-- Conexiones principales -->
                <line x1="130" y1="85" x2="175" y2="85" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arrow-main)"/>
                <line x1="305" y1="85" x2="350" y2="85" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arrow-main)"/>
                <line x1="480" y1="85" x2="525" y2="85" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arrow-main)"/>
                <line x1="655" y1="85" x2="700" y2="85" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arrow-main)"/>
                <!-- Bajada a NLSE y E0 -->
                <path d="M 765 120 L 765 190 L 655 190" fill="none" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arrow-main)"/>
                <line x1="525" y1="190" x2="465" y2="190" stroke="var(--accent)" stroke-width="2.2" marker-end="url(#arrow-main)"/>
                <!-- Bifurcación Lazo Abierto desde Langevin -->
                <path d="M 240 120 Q 240 245 275 245" fill="none" stroke="#E11D48" stroke-width="2.2" stroke-dasharray="5,4" marker-end="url(#arrow-warn)"/>

                <!-- Nodos interactivos -->
                <g class="lat-node active-node" data-node="manifold" onclick="selectGraphNode('manifold')">
                  <rect x="15" y="50" width="115" height="70" rx="10"/>
                  <text x="72" y="78" text-anchor="middle" class="lat-node-title">Variedad (M)</text>
                  <text x="72" y="98" text-anchor="middle" class="lat-node-sub">Fisher + S^(d-1)</text>
                </g>
                <g class="lat-node" data-node="langevin" onclick="selectGraphNode('langevin')">
                  <rect x="178" y="50" width="125" height="70" rx="10"/>
                  <text x="240" y="78" text-anchor="middle" class="lat-node-title">Langevin SDE</text>
                  <text x="240" y="98" text-anchor="middle" class="lat-node-sub">Deriva + Ruido W_t</text>
                </g>
                <g class="lat-node" data-node="fokker" onclick="selectGraphNode('fokker')">
                  <rect x="353" y="50" width="125" height="70" rx="10"/>
                  <text x="415" y="78" text-anchor="middle" class="lat-node-title">Fokker-Planck</text>
                  <text x="415" y="98" text-anchor="middle" class="lat-node-sub">Flujo de ρ(z,t)</text>
                </g>
                <g class="lat-node" data-node="madelung" onclick="selectGraphNode('madelung')">
                  <rect x="528" y="50" width="125" height="70" rx="10"/>
                  <text x="590" y="78" text-anchor="middle" class="lat-node-title">Madelung</text>
                  <text x="590" y="98" text-anchor="middle" class="lat-node-sub">ψ = √ρ exp(iS/ħ)</text>
                </g>
                <g class="lat-node" data-node="hydro" onclick="selectGraphNode('hydro')">
                  <rect x="703" y="45" width="142" height="75" rx="10"/>
                  <text x="774" y="73" text-anchor="middle" class="lat-node-title">Sistema Acoplado</text>
                  <text x="774" y="93" text-anchor="middle" class="lat-node-sub">Cont. + HJ + Q(z)</text>
                </g>
                <g class="lat-node" data-node="nlse" onclick="selectGraphNode('nlse')">
                  <rect x="528" y="155" width="125" height="70" rx="10"/>
                  <text x="590" y="183" text-anchor="middle" class="lat-node-title">NLSE Efectiva</text>
                  <text x="590" y="203" text-anchor="middle" class="lat-node-sub">Auto-focalización g&lt;0</text>
                </g>
                <g class="lat-node" data-node="e0" onclick="selectGraphNode('e0')">
                  <rect x="325" y="155" width="138" height="70" rx="10"/>
                  <text x="394" y="183" text-anchor="middle" class="lat-node-title">Estado E₀</text>
                  <text x="394" y="203" text-anchor="middle" class="lat-node-sub">Solitón Estacionario</text>
                </g>
                <g class="lat-node lat-node-warn" data-node="openloop" onclick="selectGraphNode('openloop')">
                  <rect x="278" y="242" width="235" height="72" rx="10"/>
                  <text x="395" y="270" text-anchor="middle" class="lat-node-title">Régimen Lazo Abierto</text>
                  <text x="395" y="290" text-anchor="middle" class="lat-node-sub">Π_obs → 0 · Alucinación en V_prior</text>
                </g>
              </svg>
            </div>
            <div class="lat-side-panel" id="lat-node-detail"></div>
          </div>
        </div>

        <div class="info-card">
          <h3 style="margin-top:0;">✂️ Registro de Poda de Ockham (<code>ockham_pruning_log</code>)</h3>
          <p style="font-size:0.88rem; color:var(--text-muted); margin-bottom:10px;">
            Filtro epistemológico estricto: cada abstracción prematura se reemplaza por un observable falsable en PyTorch.
          </p>
          <div style="overflow-x:auto;">
            <table class="lat-table" id="lat-ockham-table">
              <thead>
                <tr>
                  <th>Abstracción Podada</th>
                  <th>Observable Empírico</th>
                  <th>Justificación</th>
                </tr>
              </thead>
              <tbody></tbody>
            </table>
          </div>
        </div>
      </div>

      <!-- PESTAÑA 2: TEORÍA Y PUENTE ECUACIÓN-CÓDIGO (DEEP THEORY EXPLORER) -->
      <div id="lat-tab-1" class="sub-view">
        <div class="info-card" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
          <div>
            <h3 style="margin:0;">📘 Cadena Teórica Interactiva &amp; Puente Ecuación–Código</h3>
            <p style="margin:4px 0 0; font-size:0.88rem; color:var(--text-muted);">
              <b>Haz clic en cualquier ecuación o ficha conceptual</b> para inspeccionar <i>qué es</i>, <i>cómo se obtiene paso a paso</i> y <i>cómo se llegó allí</i>.
            </p>
          </div>
          <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
            <div class="segmented-group lat-lang-switch">
              <button class="seg-btn active" data-lang="es" onclick="setLatentLang('es')">ES</button>
              <button class="seg-btn" data-lang="en" onclick="setLatentLang('en')">EN</button>
            </div>
            <div class="segmented-group" id="lat-theory-mode">
              <button class="seg-btn active" onclick="setTheoryMode('intuition', this)">💡 Intuición Geométrica</button>
              <button class="seg-btn" onclick="setTheoryMode('formal', this)">📐 Definición Formal</button>
            </div>
          </div>
        </div>

        <!-- Barra interactiva del Glosario de 15 Conceptos -->
        <div class="info-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px; margin-bottom:10px;">
            <h4 style="margin:0;">🧠 Glosario Interactivo de Conceptos (Haz clic para desplegar ficha dual)</h4>
            <input type="text" id="lat-glossary-filter" placeholder="Filtrar concepto (ej. Madelung, Bohm, Langevin)..." oninput="renderGlossaryChips()" style="padding:6px 12px; border-radius:8px; border:1px solid var(--border-card); background:var(--bg-subtle); color:var(--text-primary); font-size:0.84rem; min-width:250px;">
          </div>
          <div id="lat-glossary-chips" class="lat-chips-wrap"></div>
        </div>

        <div id="lat-modules-container"></div>
      </div>

      <!-- PESTAÑA 3: VISUALIZADOR 3D & SIMULADOR DE LAZO ABIERTO -->
      <div id="lat-tab-2" class="sub-view">
        <div class="info-card">
          <div style="display:flex; justify-content:space-between; align-items:flex-start; flex-wrap:wrap; gap:10px; margin-bottom:10px;">
            <div>
              <h3 style="margin:0;">🧠 Explorador 3D de la Variedad Latente del Transformer (Datos Reales PyTorch)</h3>
              <p style="margin:4px 0 0; font-size:0.88rem; color:var(--text-muted);">
                Geometría real capa por capa: anillos radiales <i>Pre-LN</i> (<code>norma_radial_rms</code> medida), haz de trayectorias ancladas vs. lazo abierto, inyección de ruido en \(l^*\) y cono de control nulo. Arrastra para rotar en 3D.
              </p>
            </div>
            <div class="segmented-group" id="lat-3d-model">
              <button class="seg-btn active" onclick="setLatent3DModel('gpt2', this)">GPT-2 (12L)</button>
              <button class="seg-btn" onclick="setLatent3DModel('EleutherAI/pythia-410m', this)">Pythia-410M (24L)</button>
              <button class="seg-btn" onclick="setLatent3DModel('Qwen/Qwen2.5-0.5B', this)">Qwen2.5-0.5B (24L)</button>
            </div>
          </div>
          <div class="segmented-group" id="lat-3d-steps" style="margin-bottom:12px; flex-wrap:wrap;">
            <button class="seg-btn active" onclick="setLatent3DStep(0, this)">1. Flujo Pre-LN &amp; Deriva (μ_l)</button>
            <button class="seg-btn" onclick="setLatent3DStep(1, this)">2. Nube de Dispersión (D_l)</button>
            <button class="seg-btn" onclick="setLatent3DStep(2, this)">3. Ruido en l* vs. Control Nulo</button>
            <button class="seg-btn" onclick="setLatent3DStep(3, this)">4. Lazo Abierto &amp; Calibración</button>
          </div>
          <div id="lat-3d-hud" class="metrics-row" style="margin-bottom:12px;"></div>
          <div id="lat-3d-explainer" style="background:var(--bg-subtle); border-left:3.5px solid var(--accent); padding:11px 15px; border-radius:8px; margin-bottom:12px; font-size:0.88rem; line-height:1.6;"></div>
          <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(210px, 1fr)); gap:12px; margin-bottom:12px;">
            <div class="control-box">
              <div class="control-label"><span>Evidencia / Contexto (Π_obs)</span><strong id="lat-3d-pi-val">0.90</strong></div>
              <input type="range" id="lat-3d-pi" min="0" max="1" step="0.05" value="0.90" oninput="renderLatent3DVisualizer()">
            </div>
            <div class="control-box">
              <div class="control-label"><span>Golpe de Ruido en l* (σ)</span><strong id="lat-3d-noise-val">0.00</strong></div>
              <input type="range" id="lat-3d-noise" min="0" max="1.2" step="0.05" value="0.00" oninput="renderLatent3DVisualizer()">
            </div>
            <div class="control-box">
              <div class="control-label"><span>Escala de Dispersión (D_l)</span><strong id="lat-3d-disp-val">0.30</strong></div>
              <input type="range" id="lat-3d-disp" min="0.05" max="1.00" step="0.05" value="0.30" oninput="renderLatent3DVisualizer()">
            </div>
          </div>
          <div id="plot-lat-3d" style="width:100%; height:540px; border-radius:12px; border:1px solid var(--border-card); background:#050A14;"></div>
        </div>

        <div class="info-card">
          <h3 style="margin-top:0;">🌊 Simulador 1D de Langevin en Doble Pozo (Anclado vs. Lazo Abierto)</h3>
          <p style="font-size:0.9rem; color:var(--text-muted); margin-bottom:14px;">
            Observa cómo el potencial efectivo \(V(z) = V_{\text{prior}}(z) + \Pi_{\text{obs}}\,V_{\text{ext}}(z)\) gobierna la trayectoria estocástica. Al reducir \(\Pi_{\text{obs}} \to 0\), el pozo factual desaparece y la partícula queda atrapada en el hábito previo (alucinación / estado hipnagógico).
          </p>
          <div class="sim-controls-grid" style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:14px; margin-bottom:16px;">
            <div class="control-box">
              <div class="control-label"><span>Precisión Observacional (Π_obs)</span><strong id="lat-sim-pi-val">0.85</strong></div>
              <input type="range" id="lat-sim-pi" min="0" max="1" step="0.02" value="0.85" oninput="updateLangevinParams()">
            </div>
            <div class="control-box">
              <div class="control-label"><span>Difusión Estocástica (D)</span><strong id="lat-sim-d-val">0.12</strong></div>
              <input type="range" id="lat-sim-d" min="0.01" max="0.6" step="0.01" value="0.12" oninput="updateLangevinParams()">
            </div>
            <div class="control-box">
              <div class="control-label"><span>Pulso de Ruido (σ)</span><strong id="lat-sim-sigma-val">1.10</strong></div>
              <div style="display:flex; gap:8px; align-items:center;">
                <input type="range" id="lat-sim-sigma" min="0.2" max="2.5" step="0.05" value="1.10" oninput="updateLangevinParams()" style="flex:1;">
                <button class="btn-primary" style="padding:6px 10px; font-size:0.78rem;" onclick="injectNoisePulse()">⚡ Pulso</button>
              </div>
            </div>
          </div>
          <div class="metrics-row" style="margin-bottom:12px;">
            <div class="metric-card"><div class="metric-label">Posición Latente z(t)</div><div class="metric-value" id="lat-sim-z">0.00</div></div>
            <div class="metric-card"><div class="metric-label">Energía Local V(z)</div><div class="metric-value" id="lat-sim-v">0.00</div></div>
            <div class="metric-card"><div class="metric-label">Régimen Dinámico</div><div class="metric-value" id="lat-sim-regime" style="font-size:1.05rem;">Anclado (V_ext)</div></div>
          </div>
          <canvas id="lat-langevin-canvas" width="900" height="340" style="width:100%; height:auto; border-radius:12px; border:1px solid var(--border-card); background:var(--bg-subtle);"></canvas>
        </div>
      </div>

      <!-- PESTAÑA 4: LABORATORIO EMPÍRICO Y GALERÍA DE FIGURAS -->
      <div id="lat-tab-3" class="sub-view">
        <div class="info-card" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
          <div>
            <h3 style="margin:0;">📊 Laboratorio Empírico (Esquema 17 Métricas)</h3>
            <p style="margin:4px 0 0; font-size:0.86rem; color:var(--text-muted);" id="lat-exp-status">
              Mostrando resultados empíricos reales de PyTorch (<code>gpt2</code>, 12 capas, N=15 pares). También puedes cargar otro <code>resultados_experimento.json</code> generado por <code>run_latent_experiment.py</code>.
            </p>
          </div>
          <label class="btn-primary" style="cursor:pointer;">
            📂 Cargar resultados_experimento.json
            <input type="file" accept=".json" style="display:none;" onchange="handleExperimentJsonUpload(event)">
          </label>
        </div>

        <div class="charts-2col">
          <div class="info-card">
            <h4 style="margin-top:0;">1. Deriva RMS &amp; Difusión D_l</h4>
            <div id="plot-lat-drift" style="height:320px;"></div>
          </div>
          <div class="info-card">
            <h4 style="margin-top:0;">2. Entropía de Atención Normalizada H̃_l</h4>
            <div id="plot-lat-entropy" style="height:320px;"></div>
          </div>
        </div>
        <div class="info-card">
          <h4 style="margin-top:0;">3. Curva de Re-focalización tras Ruido R_sol(l)</h4>
          <div id="plot-lat-recovery" style="height:320px;"></div>
        </div>

        <div class="info-card">
          <h3 style="margin-top:0;">📑 Tabla Estadística No Paramétrica (17 Métricas)</h3>
          <div style="overflow-x:auto;">
            <table class="lat-table" id="lat-stats-table">
              <thead>
                <tr><th>Métrica</th><th>Clave JSON</th><th>Valor</th></tr>
              </thead>
              <tbody></tbody>
            </table>
          </div>
        </div>

        <div class="info-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
            <div>
              <h3 style="margin:0;">🖼️ Galería de Figuras del Paper</h3>
              <p style="margin:4px 0 0; font-size:0.86rem; color:var(--text-muted);">Carga <code>figures_manifest.json</code> o imágenes de <code>paper_figures/</code>, haz clic para zoom y edita las leyendas antes de exportar.</p>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
              <label class="btn-secondary" style="cursor:pointer;">
                📄 Cargar figures_manifest.json
                <input type="file" accept=".json" style="display:none;" onchange="handleManifestUpload(event)">
              </label>
              <label class="btn-secondary" style="cursor:pointer;">
                🖼️ Añadir Imágenes
                <input type="file" accept="image/*" multiple style="display:none;" onchange="handleFigureImagesUpload(event)">
              </label>
              <button class="btn-primary" onclick="exportManifestJson()">💾 Exportar Manifest</button>
            </div>
          </div>
          <div id="lat-figures-grid" class="lab-portals-grid"></div>
        </div>
      </div>

      <!-- PESTAÑA 5: REPOSITORIO DE SCRIPTS (ESTILO IDE) -->
      <div id="lat-tab-4" class="sub-view">
        <div class="info-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:12px;">
            <div class="segmented-group" id="lat-ide-files">
              <button class="seg-btn active" onclick="selectIdeFile('py', this)">🐍 run_latent_experiment.py</button>
              <button class="seg-btn" onclick="selectIdeFile('figs', this)">📊 generate_paper_figures.py</button>
              <button class="seg-btn" onclick="selectIdeFile('ts', this)">📘 latexAssembler.ts</button>
              <button class="seg-btn" onclick="selectIdeFile('json', this)">📋 latent_dynamics_research.json</button>
            </div>
            <div style="display:flex; gap:8px;">
              <button class="btn-secondary" onclick="toggleIdeFold()">📂 Plegar/Desplegar Secciones</button>
              <button class="btn-primary" onclick="copyIdeCode()" id="lat-ide-copy-btn">📋 Copiar Código</button>
            </div>
          </div>
          <div id="lat-ide-sections-bar" style="display:flex; gap:6px; flex-wrap:wrap; margin-bottom:10px;"></div>
          <pre id="lat-ide-pre" class="line-numbers" style="max-height:560px; overflow:auto; border-radius:10px; margin:0;"><code id="lat-ide-code" class="language-python"></code></pre>
        </div>
      </div>

      <!-- PESTAÑA 6: ENSAMBLADOR LATEX (.tex) Y PAPER ARMADO ISSRA -->
      <div id="lat-tab-5" class="sub-view">
        <div class="info-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:14px;">
            <div>
              <h3 style="margin:0;">📝 Ensamblador de Manuscrito &amp; Paper Interactivo</h3>
              <p style="margin:4px 0 0; font-size:0.86rem; color:var(--text-muted);">
                Sincronizado con <code>latexAssembler.ts</code> (ISSRA / 2 Col). <b>Haz clic en cualquier ecuación o concepto</b> del paper para desplegar su deducción completa.
              </p>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
              <div class="segmented-group lat-lang-switch">
                <button class="seg-btn active" data-lang="es" onclick="setLatentLang('es')">ES</button>
                <button class="seg-btn" data-lang="en" onclick="setLatentLang('en')">EN</button>
              </div>
              <div class="segmented-group" id="lat-tex-format">
                <button class="seg-btn active" onclick="setTexFormat('issra', this)">📑 ISSRA (12pt)</button>
                <button class="seg-btn" onclick="setTexFormat('twocolumn', this)">📰 2 Columnas</button>
              </div>
              <div class="segmented-group" id="lat-tex-mode">
                <button class="seg-btn active" onclick="setTexViewMode('rendered', this)">📄 Paper Armado</button>
                <button class="seg-btn" onclick="setTexViewMode('source', this)">💻 Código .tex</button>
              </div>
              <button class="btn-secondary" onclick="copyCurrentSlugLink(this)">🔗 Copiar enlace</button>
              <button class="btn-secondary" onclick="printAssembledPaper()">🖨️ Imprimir / PDF</button>
              <button class="btn-primary" onclick="downloadLatexTex()">⬇️ Descargar .tex</button>
            </div>
          </div>
          <div id="lat-paper-rendered" class="lat-paper-sheet"></div>
          <textarea id="lat-tex-preview" readonly style="display:none; width:100%; height:560px; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:0.82rem; padding:14px; border-radius:10px; border:1px solid var(--border-card); background:var(--bg-subtle); color:var(--text-primary); line-height:1.55;"></textarea>
        </div>
      </div>
    </section>

    <!-- MODAL UNIVERSAL (DEDUCCIÓN PASO A PASO, GLOSARIO, PYTORCH & LIGHTBOX) -->
    <div id="lat-modal" onclick="if(event.target===this) closeLatModal()" style="display:none; position:fixed; inset:0; background:rgba(15,23,42,0.75); backdrop-filter:blur(3px); z-index:9999; align-items:center; justify-content:center; padding:20px;">
      <div class="info-card" style="max-width:920px; width:100%; max-height:88vh; overflow:auto; position:relative; box-shadow:0 24px 60px rgba(0,0,0,0.35);">
        <div style="display:flex; justify-content:space-between; align-items:center; gap:12px; margin-bottom:14px; padding-bottom:10px; border-bottom:1px solid var(--border-card);">
          <h3 id="lat-modal-title" style="margin:0; font-size:1.12rem;">Inspección</h3>
          <button class="btn-secondary" onclick="closeLatModal()">✕ Cerrar (Esc)</button>
        </div>
        <div id="lat-modal-body"></div>
      </div>
    </div>

    <style>
      .lat-graph-grid { display: grid; grid-template-columns: 1.55fr 1fr; gap: 16px; align-items: start; }
      @media (max-width: 900px) { .lat-graph-grid { grid-template-columns: 1fr; } }
      .lat-svg-wrap { background: var(--bg-subtle); border: 1px solid var(--border-card); border-radius: 12px; padding: 10px; overflow-x: auto; }
      .lat-side-panel { background: var(--bg-subtle); border: 1px solid var(--border-card); border-radius: 12px; padding: 16px; }
      .lat-node { cursor: pointer; transition: transform 0.15s ease; }
      .lat-node rect { fill: var(--bg-card); stroke: var(--accent); stroke-width: 1.8; }
      .lat-node.active-node rect { fill: var(--accent-soft); stroke: var(--accent); stroke-width: 2.8; }
      .lat-node-warn rect { stroke: #E11D48; }
      .lat-node-warn.active-node rect { fill: rgba(225,29,72,0.12); stroke: #E11D48; }
      .lat-node-title { fill: var(--text-primary); font-size: 12px; font-weight: 700; }
      .lat-node-sub { fill: var(--text-muted); font-size: 10px; }
      .lat-table { width: 100%; border-collapse: collapse; font-size: 0.88rem; }
      .lat-table th, .lat-table td { text-align: left; padding: 9px 11px; border-bottom: 1px solid var(--border-card); }
      .lat-table th { color: var(--text-muted); font-weight: 700; font-size: 0.78rem; text-transform: uppercase; }

      /* === ESTILOS DE ALTA LEGIBILIDAD PARA ECUACIONES Y FICHAS INTERACTIVAS === */
      .lat-eq-clickable {
        position: relative;
        display: flex;
        flex-direction: column;
        gap: 6px;
        margin: 14px 0;
        padding: 16px 20px;
        background: var(--bg-card);
        border: 1px solid var(--border-card);
        border-left: 4px solid var(--accent);
        border-radius: 10px;
        cursor: pointer;
        transition: border-color 0.18s ease, box-shadow 0.18s ease, transform 0.15s ease;
        overflow-x: auto;
      }
      .lat-eq-clickable:hover {
        border-color: var(--accent);
        box-shadow: 0 6px 20px rgba(2, 132, 199, 0.14);
        transform: translateY(-1px);
      }
      .lat-eq-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 14px;
        width: 100%;
      }
      .lat-eq-math {
        flex: 1;
        text-align: center;
        font-size: 1.12rem;
        line-height: 1.75;
        overflow-x: auto;
        padding: 4px 2px;
        color: var(--text-primary);
      }
      .lat-eq-math .katex-display {
        margin: 0.35em 0 !important;
      }
      .lat-eq-math .katex {
        font-size: 1.12em !important;
      }
      .lat-eq-badge {
        display: inline-flex;
        align-items: center;
        gap: 5px;
        align-self: flex-end;
        font-family: -apple-system, BlinkMacSystemFont, sans-serif;
        font-size: 0.73rem;
        font-weight: 600;
        color: var(--accent-text);
        background: var(--accent-soft);
        padding: 3px 9px;
        border-radius: 999px;
        opacity: 0.88;
        transition: opacity 0.15s ease;
      }
      .lat-eq-clickable:hover .lat-eq-badge { opacity: 1; }

      .lat-chips-wrap { display: flex; flex-wrap: wrap; gap: 8px; }
      .lat-concept-chip {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 12px;
        border-radius: 999px;
        border: 1px solid var(--border-card);
        background: var(--bg-subtle);
        color: var(--text-primary);
        font-size: 0.82rem;
        cursor: pointer;
        transition: all 0.15s ease;
      }
      .lat-concept-chip:hover {
        border-color: var(--accent);
        background: var(--accent-soft);
        color: var(--accent-text);
      }
      .lat-inline-term {
        border-bottom: 1.5px dashed var(--accent);
        color: var(--accent-text);
        cursor: pointer;
        font-weight: 600;
        padding: 0 1px;
        border-radius: 3px;
        transition: background 0.15s ease;
      }
      .lat-inline-term:hover {
        background: var(--accent-soft);
      }

      /* Modal pasos de deducción */
      .lat-deriv-tabs { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 14px; }
      .lat-deriv-panel { display: none; }
      .lat-deriv-panel.active { display: block; }
      .lat-step-card {
        background: var(--bg-subtle);
        border: 1px solid var(--border-card);
        border-radius: 10px;
        padding: 14px 18px;
        margin-bottom: 12px;
      }
      .lat-step-math {
        margin-top: 8px;
        padding: 12px 14px;
        background: var(--bg-card);
        border-radius: 8px;
        border: 1px solid var(--border-card);
        text-align: center;
        font-size: 1.08rem;
        overflow-x: auto;
      }
      .lat-var-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
        gap: 10px;
        margin-top: 12px;
      }
      .lat-var-item {
        background: var(--bg-subtle);
        border: 1px solid var(--border-card);
        border-radius: 8px;
        padding: 10px 12px;
        font-size: 0.86rem;
      }

      /* Paper Armado (ISSRA 12pt / Preprint) */
      .lat-paper-sheet {
        background: var(--bg-card);
        border: 1px solid var(--border-card);
        border-radius: 12px;
        padding: 46px 56px;
        max-width: 900px;
        margin: 0 auto;
        font-family: Georgia, 'Times New Roman', serif;
        line-height: 1.72;
        color: var(--text-primary);
        box-shadow: var(--shadow-card);
      }
      .lat-paper-sheet.issra-mode { font-size: 1.02rem; line-height: 1.82; }
      .lat-paper-sheet.preprint-mode { font-size: 0.95rem; line-height: 1.64; max-width: 960px; }
      @media (max-width: 720px) { .lat-paper-sheet { padding: 20px 16px; } }
      .lat-paper-cols { text-align: justify; }
      .lat-paper-sheet h2 {
        font-size: 1.18rem;
        margin: 28px 0 10px;
        border-bottom: 1.5px solid var(--border-card);
        padding-bottom: 5px;
        font-family: -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
      }
      .lat-paper-sheet h3 {
        font-size: 1.01rem;
        margin: 18px 0 6px;
        color: var(--accent-text);
        font-family: -apple-system, BlinkMacSystemFont, sans-serif;
      }
      .lat-paper-eq-num {
        font-size: 0.86rem;
        color: var(--text-muted);
        font-family: ui-monospace, monospace;
        font-weight: 700;
        flex-shrink: 0;
        padding: 4px 8px;
        border-radius: 6px;
        background: var(--bg-subtle);
      }
    </style>
    """

    scripts_js = r"""
    /* =========================================================================
       DIVISIÓN 5: DINÁMICA ESTOCÁSTICA EN ESPACIOS LATENTES (v3.0 DEEP EXPLORER)
       ========================================================================= */
    const LATENT_RESEARCH_BY_LANG = {
      es: __RESEARCH_JSON__,
      en: __RESEARCH_EN_JSON__
    };
    let latLang = 'es';
    function getLatentResearch() {
      return LATENT_RESEARCH_BY_LANG[latLang] || LATENT_RESEARCH_BY_LANG.es;
    }
    const LATENT_PY_CODE = __EXPERIMENT_PY_JSON__;
    const LATENT_FIGS_PY_CODE = __FIGURES_PY_JSON__;
    const LATENT_TS_CODE = __LATEX_TS_JSON__;
    const LATENT_JSON_CODE = __RESEARCH_PRETTY_JSON__;
    const LATENT_SNIPPETS = __SNIPPETS_JSON__;
    const LATENT_EXTRAS = { multimodel: __MULTIMODEL_JSON__, calibration: __CALIBRATION_JSON__, nullControl: __NULLCONTROL_JSON__ };

    const GRAPH_NODES = {
      manifold: {
        title: "Variedad Riemanniana (M)",
        subId: "sub_1_1",
        intuition: "Los conceptos se organizan sobre una superficie curva con métrica de Fisher y confinamiento esférico sobre S^(d-1) impuesto por LayerNorm.",
        equation: "ds^2 = \\sum_{i,j=1}^d g_{ij}(\\mathbf{z})\\,dz^i dz^j, \\quad V(\\mathbf{z} \\mid c) = -\\ln P(\\mathbf{z} \\mid c) + \\mathcal{H}_{\\text{fase}}(\\mathbf{z})",
        conserved: "Norma radial RMS / Varianza transversal sobre S^(d-1)"
      },
      langevin: {
        title: "Ecuación Diferencial Estocástica de Langevin",
        subId: "sub_2_1",
        intuition: "Cada capa desplaza la representación siguiendo la pendiente del contexto (deriva). En model.eval() sobre CMOS determinista, D_l mide la dispersión macroscópica del ensamble entre condiciones de frontera {c_i}.",
        equation: "d\\mathbf{z}_t = -\\nabla_{\\mathbf{z}} V(\\mathbf{z}_t \\mid c)\\,dt + \\sqrt{2D}\\,d\\mathbf{W}_t",
        conserved: "Flujo de deriva μ_l y dispersión de ensamble D_l"
      },
      fokker: {
        title: "Ecuación de Fokker-Planck",
        subId: "sub_2_2",
        intuition: "Describe la evolución determinista de toda la nube de probabilidad ρ(z,t) a través del espacio de fase.",
        equation: "\\frac{\\partial \\rho}{\\partial t} + \\nabla \\cdot \\mathbf{J} = 0, \\qquad \\mathbf{J} = -\\rho \\nabla V - D \\nabla \\rho",
        conserved: "Masa de probabilidad total ∫ ρ(z,t) dz = 1"
      },
      madelung: {
        title: "Transformación Hidrodinámica de Madelung",
        subId: "sub_2_3",
        intuition: "Unifica densidad de probabilidad y dirección del flujo en un campo complejo auxiliar de amplitud y fase bajo rotación de Wick.",
        equation: "\\psi(\\mathbf{z}, t) = \\sqrt{\\rho(\\mathbf{z}, t)}\\,\\exp\\!\\left(i \\frac{S(\\mathbf{z}, t)}{\\hbar_{\\text{eff}}}\\right)",
        conserved: "Fase coherente S(z,t) / ħ_eff"
      },
      hydro: {
        title: "Sistema Acoplado (Continuidad + HJ + Q)",
        subId: "sub_2_4",
        intuition: "Separa amplitud y fase en conservación de masa informacional y una ecuación de movimiento con presión interna Q(z) que evita el colapso singular.",
        equation: "Q(\\mathbf{z}) = -\\frac{\\hbar_{\\text{eff}}^2}{2m} \\frac{\\nabla^2 \\sqrt{\\rho}}{\\sqrt{\\rho}}",
        conserved: "Corriente hidrodinámica ρ ∇S / m"
      },
      nlse: {
        title: "Ecuación de Schrödinger No Lineal (NLSE) Efectiva",
        subId: "sub_2_5",
        intuition: "El acoplamiento cúbico atractivo (g < 0) auto-focaliza patrones consistentes frente a perturbaciones.",
        equation: "i \\hbar_{\\text{eff}} \\frac{\\partial \\psi}{\\partial t} = -\\frac{\\hbar_{\\text{eff}}^2}{2m} \\nabla^2 \\psi + V(\\mathbf{z}\\mid c)\\psi + g|\\psi|^2\\psi",
        conserved: "Norma L2 del campo ||ψ||²"
      },
      e0: {
        title: "Estado Fundamental Estacionario (E₀)",
        subId: "sub_2_6",
        intuition: "En tiempo imaginario (τ ∝ l), los modos excitados E_n > E₀ decaen exponencialmente y la inferencia relaja al paquete solitónico estacionario de mínima energía.",
        equation: "\\psi(\\mathbf{z}, \\tau) = \\sum_n c_n \\phi_n(\\mathbf{z})\\,e^{-E_n \\tau / \\hbar_{\\text{eff}}} \\xrightarrow{\\tau \\to \\infty} c_0\\,\\phi_0(\\mathbf{z})\\,e^{-E_0 \\tau / \\hbar_{\\text{eff}}}",
        conserved: "Energía mínima E₀ y similitud coseno R_sol(l)"
      },
      openloop: {
        title: "Régimen de Lazo Abierto (Π_obs → 0)",
        subId: "sub_3_3",
        intuition: "Sin contraste observacional externo, desaparece V_ext y el sistema converge con alta certeza aparente a mínimos locales de V_prior (alucinación).",
        equation: "V(\\mathbf{z} \\mid c_{\\text{obs}}) = V_{\\text{prior}}(\\mathbf{z}) + \\Pi_{\\text{obs}} V_{\\text{ext}}(\\mathbf{z} \\mid c_{\\text{obs}})",
        conserved: "Alta certeza en logits (prob_top1) sin anclaje factual"
      }
    };

    function getSubsectionEntry(subId) {
      const research = getLatentResearch();
      for (const mod of (research.modules || [])) {
        for (const sub of (mod.subsections || [])) {
          if (sub.id === subId) return { sub, modTitle: mod.title };
          for (const child of (sub.subsubsections || [])) {
            if (child.id === subId) return { sub: child, modTitle: `${mod.title} · ${sub.title}` };
          }
        }
      }
      for (const disc of ((research.metadata && research.metadata.discussion_sections) || [])) {
        if (disc.id === subId) {
          return {
            sub: {
              id: disc.id,
              title: disc.title,
              intuition: disc.body,
              formal_definition: disc.body,
              equation: disc.equation || '',
              derivation: disc.derivation
            },
            modTitle: latLang === 'en' ? 'Discussion' : 'Discusión'
          };
        }
      }
      return null;
    }

    function setLatentLang(lang) {
      latLang = lang === 'en' ? 'en' : 'es';
      document.querySelectorAll('.lat-lang-switch .seg-btn').forEach(b => {
        b.classList.toggle('active', b.getAttribute('data-lang') === latLang);
      });
      renderOckhamTable();
      renderGlossaryChips();
      renderTheoryModules();
      renderExperimentCharts();
      refreshLatexPreview();
    }

    let latTheoryMode = 'intuition';
    let latExperimentData = null;
    let latIdeCurrent = 'py';
    let latIdeFolded = false;
    let latManifestFigures = [];
    let latTexViewMode = 'rendered';
    let latTexFormat = 'issra';

    function escapeHtml(txt) {
      if (!txt) return '';
      return String(txt).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    function cleanLatexInline(txt) {
      if (!txt) return '';
      return escapeHtml(txt)
        .replace(/\\textit\{([^}]+)\}/g, '<i>$1</i>')
        .replace(/\\textbf\{([^}]+)\}/g, '<b>$1</b>')
        .replace(/\\texttt\{([^}]+)\}/g, '<code>$1</code>')
        .replace(/\\%/g, '%').replace(/\\&amp;/g, '&amp;').replace(/\\&/g, '&amp;').replace(/\\'o/g, 'ó').replace(/\\"o/g, 'ö')
        .replace(/--/g, '–');
    }

    function linkGlossaryTerms(htmlStr) {
      const pairs = [
        ['Fokker–Planck', 'glos_6'],
        ['Fokker-Planck', 'glos_6'],
        ['Madelung', 'glos_7'],
        ['Langevin', 'glos_5'],
        ['potencial de Bohm', 'glos_8'],
        ['Potencial de Presión', 'glos_8'],
        ['NLSE', 'glos_9'],
        ['LayerNorm', 'glos_11'],
        ['Kabatiansky', 'glos_11'],
        ['operador autoadjunto', 'glos_12'],
        ['autoadjunto', 'glos_12'],
        ['Hilbert–Pólya', 'glos_12'],
        ['Hilbert-Pólya', 'glos_12'],
        ['tiempo imaginario', 'glos_16'],
        ['dispersión macroscópica', 'glos_17'],
        ['Teorema de Cover', 'glos_2'],
        ['Activation Patching', 'glos_13'],
        ['Energía Libre Variacional', 'glos_14'],
        ['lazo abierto', 'glos_15']
      ];
      const mapByLower = new Map(pairs.map(([p, g]) => [p.toLowerCase(), g]));
      const combinedRe = new RegExp(
        '\\b(' + pairs.map(([p]) => p.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|') + ')\\b',
        'gi'
      );
      const mathSegs = htmlStr.split('$');
      for (let i = 0; i < mathSegs.length; i += 2) {
        const tagParts = mathSegs[i].split(/(<[^>]+>)/g);
        for (let j = 0; j < tagParts.length; j += 2) {
          tagParts[j] = tagParts[j].replace(combinedRe, match => {
            const gid = mapByLower.get(match.toLowerCase());
            return gid ? `<span class="lat-inline-term" title="Clic para abrir ficha conceptual" onclick="openGlossaryModal('${gid}')">${match}</span>` : match;
          });
        }
        mathSegs[i] = tagParts.join('');
      }
      return mathSegs.join('$');
    }

    function renderLatexIn(el) {
      if (window.renderMathInElement && el) {
        renderMathInElement(el, {
          delimiters: [
            { left: '$$', right: '$$', display: true },
            { left: '$', right: '$', display: false },
            { left: '\\(', right: '\\)', display: false }
          ],
          throwOnError: false
        });
      }
    }

    function switchLatentTab(idx, btnEl, skipHash) {
      if (typeof activeSubIdx !== 'undefined') activeSubIdx.lat = idx;
      document.querySelectorAll('#latente-nav .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      document.querySelectorAll('[id^="lat-tab-"]').forEach(el => el.classList.remove('active'));
      document.getElementById('lat-tab-' + idx).classList.add('active');
      if (!skipHash && typeof setHashSlug === 'function' && typeof SUB_SLUGS !== 'undefined') {
        const subSlug = SUB_SLUGS.lat[idx];
        const extra = (idx === 5 && latTexViewMode === 'source') ? '/codigo' : '';
        setHashSlug('dinamica-latente/' + subSlug + extra);
      }
      if (idx === 2) renderLatent3DVisualizer();
      if (idx === 3) renderExperimentCharts();
      if (idx === 5) {
        refreshLatexPreview();
        setTimeout(() => window.dispatchEvent(new Event('resize')), 80);
      }
      setTimeout(() => window.dispatchEvent(new Event('resize')), 50);
    }

    function selectGraphNode(nodeKey) {
      document.querySelectorAll('#lat-flow-svg .lat-node').forEach(n => {
        n.classList.toggle('active-node', n.getAttribute('data-node') === nodeKey);
      });
      const info = GRAPH_NODES[nodeKey];
      const panel = document.getElementById('lat-node-detail');
      panel.innerHTML = `
        <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:0.08em; color:var(--accent); font-weight:700;">Nodo Seleccionado</div>
        <h4 style="margin:6px 0 8px;">${info.title}</h4>
        <p style="font-size:0.88rem; color:var(--text-secondary); line-height:1.55;">${info.intuition}</p>
        <div class="lat-eq-clickable" onclick="openDerivationModal('${info.subId}')" style="margin:12px 0;">
          <div class="lat-eq-math">$$${escapeHtml(info.equation)}$$</div>
          <span class="lat-eq-badge">🔍 Ver deducción paso a paso</span>
        </div>
        <div style="font-size:0.82rem; padding:9px 11px; border-radius:8px; background:var(--bg-card); border:1px solid var(--border-card);">
          <b>Variable / Invariante conservado:</b> ${info.conserved}
        </div>
      `;
      renderLatexIn(panel);
    }

    function renderOckhamTable() {
      const tbody = document.querySelector('#lat-ockham-table tbody');
      tbody.innerHTML = getLatentResearch().ockham_pruning_log.map(item => `
        <tr>
          <td><b>${cleanLatexInline(item.premature_abstraction)}</b></td>
          <td>${cleanLatexInline(item.empirical_observable)}</td>
          <td style="color:var(--text-muted);">${cleanLatexInline(item.justification)}</td>
        </tr>
      `).join('');
      renderLatexIn(tbody);
    }

    function renderGlossaryChips() {
      const wrap = document.getElementById('lat-glossary-chips');
      if (!wrap) return;
      const q = (document.getElementById('lat-glossary-filter')?.value || '').trim().toLowerCase();
      const list = (getLatentResearch().glossary || []).filter(g =>
        !q || g.term.toLowerCase().includes(q) || (g.summary || '').toLowerCase().includes(q)
      );
      wrap.innerHTML = list.map(g => `
        <button class="lat-concept-chip" onclick="openGlossaryModal('${g.id}')">
          <span><b>${escapeHtml(g.term)}</b></span>
          <span style="color:var(--accent-text);">($${escapeHtml(g.symbol)}$)</span>
        </button>
      `).join('');
      renderLatexIn(wrap);
    }

    function setTheoryMode(mode, btnEl) {
      latTheoryMode = mode;
      document.querySelectorAll('#lat-theory-mode .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      renderTheoryModules();
    }

    function renderTheoryModules() {
      const container = document.getElementById('lat-modules-container');
      const isEn = latLang === 'en';
      const howLabel = isEn ? '🔍 How is it derived?' : '🔍 ¿Cómo se obtiene?';
      const pyLabel = isEn ? '🐍 View in PyTorch' : '🐍 Ver en PyTorch';
      const eqBadge = isEn ? '🔍 Click for variables, step-by-step derivation & history' : '🔍 Clic para ver variables, deducción paso a paso e historia';

      const renderCard = (sub, numLabel, isChild) => {
        const hasPyTorch = sub.id.startsWith('sub_3_');
        const bodyText = latTheoryMode === 'intuition' ? sub.intuition : sub.formal_definition;
        const eqHtml = sub.equation ? `
          <div class="lat-eq-clickable" onclick="openDerivationModal('${sub.id}')" title="${eqBadge}">
            <div class="lat-eq-math">$$${escapeHtml(sub.equation)}$$</div>
            <span class="lat-eq-badge">${eqBadge}</span>
          </div>` : '';
        const childrenHtml = (sub.subsubsections || []).length
          ? `<div style="display:grid; gap:12px; margin-top:12px; padding-left:14px; border-left:2px solid var(--border-card);">${sub.subsubsections.map((c, ci) => renderCard(c, `${numLabel}.${ci + 1}`, true)).join('')}</div>`
          : '';
        return `
          <div style="padding:${isChild ? '13px 15px' : '16px 18px'}; border-radius:12px; border:1px solid var(--border-card); background:${isChild ? 'var(--bg-card)' : 'var(--bg-subtle)'};">
            <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
              <h4 style="margin:0; font-size:${isChild ? '0.95rem' : '1rem'};"><span style="color:var(--accent-text);">${numLabel}</span> ${cleanLatexInline(sub.title)}</h4>
              <div style="display:flex; gap:6px; flex-wrap:wrap;">
                ${sub.derivation ? `<button class="btn-secondary" style="font-size:0.78rem; padding:5px 10px;" onclick="openDerivationModal('${sub.id}')">${howLabel}</button>` : ''}
                ${hasPyTorch ? `<button class="btn-secondary" style="font-size:0.78rem; padding:5px 10px;" onclick="openPyTorchModal('${sub.id}', '${escapeHtml(sub.title).replace(/'/g, '')}')">${pyLabel}</button>` : ''}
              </div>
            </div>
            <p style="margin:9px 0 4px; font-size:0.92rem; line-height:1.6;">${linkGlossaryTerms(cleanLatexInline(bodyText))}</p>
            ${eqHtml}
            ${childrenHtml}
          </div>
        `;
      };

      container.innerHTML = getLatentResearch().modules.map((mod, mIdx) => {
        const secNum = mIdx + 2;
        return `
          <div class="info-card">
            <h3 style="margin-top:0; color:var(--accent-text);">${secNum}. ${escapeHtml(mod.title)}</h3>
            ${mod.lead ? `<p style="font-size:0.9rem; color:var(--text-secondary); margin:0 0 14px; line-height:1.6;">${linkGlossaryTerms(cleanLatexInline(mod.lead))}</p>` : ''}
            <div style="display:grid; gap:14px;">
              ${mod.subsections.map((sub, sIdx) => renderCard(sub, `${secNum}.${sIdx + 1}`, false)).join('')}
            </div>
          </div>
        `;
      }).join('');
      renderLatexIn(container);
    }

    /* === MODAL DEEP THEORY EXPLORER (QUÉ ES / CÓMO SE OBTIENE / CÓMO SE LLEGÓ ALLÍ) === */
    function switchModalDerivTab(idx, btnEl) {
      const parent = btnEl.parentElement;
      parent.querySelectorAll('.seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      document.querySelectorAll('#lat-modal-body .lat-deriv-panel').forEach((p, i) => {
        p.classList.toggle('active', i === idx);
      });
    }

    function openDerivationModal(subId) {
      const entry = getSubsectionEntry(subId);
      if (!entry) return;
      const { sub, modTitle } = entry;
      const d = sub.derivation || {};
      const modal = document.getElementById('lat-modal');
      document.getElementById('lat-modal-title').textContent = sub.title;
      const body = document.getElementById('lat-modal-body');

      const varsHtml = (d.variables || []).map(v => `
        <div class="lat-var-item">
          <div style="font-weight:700; color:var(--accent-text); margin-bottom:4px; font-size:1rem;">$${escapeHtml(v.symbol)}$</div>
          <div style="color:var(--text-secondary); line-height:1.45;">${cleanLatexInline(v.meaning)}</div>
        </div>
      `).join('');

      const stepsHtml = (d.how_obtained || []).map(st => `
        <div class="lat-step-card">
          <div style="font-size:0.92rem; line-height:1.55; color:var(--text-primary);">${cleanLatexInline(st.step)}</div>
          <div class="lat-step-math">$$${escapeHtml(st.math)}$$</div>
        </div>
      `).join('');

      const pyBtn = d.pytorch_sub_id
        ? `<button class="btn-primary" style="margin-top:12px;" onclick="openPyTorchModal('${d.pytorch_sub_id}', '${escapeHtml(sub.title).replace(/'/g, '')}')">🐍 Inspeccionar bloque exacto en run_latent_experiment.py →</button>`
        : '';

      body.innerHTML = `
        <div style="font-size:0.78rem; color:var(--text-muted); margin-bottom:10px;">${escapeHtml(modTitle)}</div>
        <div class="lat-eq-clickable" style="cursor:default; margin-top:0;">
          <div class="lat-eq-math" style="font-size:1.18rem;">$$${escapeHtml(sub.equation)}$$</div>
        </div>
        <div class="segmented-group lat-deriv-tabs">
          <button class="seg-btn active" onclick="switchModalDerivTab(0, this)">💡 1. ¿Qué es? y Variables</button>
          <button class="seg-btn" onclick="switchModalDerivTab(1, this)">📐 2. ¿Cómo se obtiene? (Paso a paso)</button>
          <button class="seg-btn" onclick="switchModalDerivTab(2, this)">🏛️ 3. ¿Cómo se llegó allí? &amp; PyTorch</button>
        </div>
        <div class="lat-deriv-panel active">
          <p style="font-size:0.95rem; line-height:1.65; margin-top:4px;">${cleanLatexInline(d.what_is_it || sub.intuition)}</p>
          <h4 style="margin:14px 0 6px; font-size:0.9rem; color:var(--text-muted); text-transform:uppercase;">Desglose de Símbolos y Variables</h4>
          <div class="lat-var-grid">${varsHtml}</div>
        </div>
        <div class="lat-deriv-panel">
          ${stepsHtml || '<p>Deducción directa desde la formulación del módulo.</p>'}
        </div>
        <div class="lat-deriv-panel">
          <div class="lat-step-card">
            <h4 style="margin:0 0 6px; color:var(--accent-text);">🏛️ Origen Histórico y Epistemológico</h4>
            <p style="margin:0; font-size:0.92rem; line-height:1.6;">${cleanLatexInline(d.historical_origin || '')}</p>
          </div>
          <div class="lat-step-card">
            <h4 style="margin:0 0 6px; color:var(--accent-text);">⚙️ Correlato Empírico en PyTorch</h4>
            <p style="margin:0; font-size:0.92rem; line-height:1.6;">${cleanLatexInline(d.empirical_counterpart || '')}</p>
            ${pyBtn}
          </div>
        </div>
      `;
      modal.style.display = 'flex';
      renderLatexIn(body);
    }

    function openGlossaryModal(glosId) {
      const g = (getLatentResearch().glossary || []).find(item => item.id === glosId);
      if (!g) return;
      const modal = document.getElementById('lat-modal');
      document.getElementById('lat-modal-title').textContent = 'Concepto · ' + g.term;
      const body = document.getElementById('lat-modal-body');
      const relBtn = g.related_sub_id
        ? `<button class="btn-primary" style="margin-top:12px;" onclick="openDerivationModal('${g.related_sub_id}')">📐 Ver ecuación y deducción matemática paso a paso →</button>`
        : '';
      body.innerHTML = `
        <div class="lat-eq-clickable" style="cursor:default; margin-top:0;">
          <div class="lat-eq-math" style="font-size:1.2rem;">$$${escapeHtml(g.symbol)}$$</div>
        </div>
        <div class="lat-step-card">
          <h4 style="margin:0 0 6px; color:var(--accent-text);">💡 Resumen Intuitivo</h4>
          <p style="margin:0; font-size:0.95rem; line-height:1.65;">${cleanLatexInline(g.summary)}</p>
        </div>
        <div class="lat-step-card">
          <h4 style="margin:0 0 6px; color:var(--accent-text);">📐 Explicación Detallada y Formal</h4>
          <p style="margin:0; font-size:0.94rem; line-height:1.65;">${cleanLatexInline(g.detailed || g.summary)}</p>
        </div>
        ${relBtn}
      `;
      modal.style.display = 'flex';
      renderLatexIn(body);
    }

    function openPyTorchModal(subId, title) {
      const modal = document.getElementById('lat-modal');
      document.getElementById('lat-modal-title').textContent = 'PyTorch · ' + title;
      const code = LATENT_SNIPPETS[subId] || '# Bloque no encontrado';
      const body = document.getElementById('lat-modal-body');
      body.innerHTML = `
        <div style="margin-bottom:10px; display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:8px;">
          <span style="font-size:0.84rem; color:var(--text-muted);">Bloque extraído directamente de <code>run_latent_experiment.py</code></span>
          <button class="btn-secondary" style="font-size:0.78rem; padding:5px 10px;" onclick="openDerivationModal('${subId}')">← Volver a la deducción matemática</button>
        </div>
        <pre style="margin:0; border-radius:10px; max-height:60vh; overflow:auto;"><code class="language-python">${escapeHtml(code)}</code></pre>
      `;
      modal.style.display = 'flex';
      if (window.Prism) Prism.highlightAllUnder(body);
    }

    function closeLatModal() {
      document.getElementById('lat-modal').style.display = 'none';
    }
    window.addEventListener('keydown', e => { if (e.key === 'Escape') closeLatModal(); });

    /* === EXPLORADOR 3D DE LA VARIEDAD LATENTE DEL TRANSFORMER (DATOS REALES) === */
    let lat3DStep = 0;
    let lat3DModel = 'gpt2';
    const LAT_3D_STEPS = [
      {
        pi: 0.90, noise: 0.00, disp: 0.28,
        text: '<b>Paso 1 — Flujo Pre-LN y Deriva (μ_l):</b> Los anillos translúcidos muestran la <b>norma radial RMS real</b> del flujo residual creciendo capa a capa (en <code>gpt2</code>: de 1.93 a 7.80). El haz azul (anclado) y el rojo (lazo abierto) se separan en dirección conforme avanzan por las capas del Transformer.'
      },
      {
        pi: 0.85, noise: 0.00, disp: 0.75,
        text: '<b>Paso 2 — Nube de Dispersión del Ensamble (D_l):</b> Cada filamento representa trayectorias reales del lote de 60 prompts. Como la inferencia en <code>model.eval()</code> es determinista, <i>D_l</i> mide el ancho de la nube entre entradas distintas, no ruido térmico del silicio.'
      },
      {
        pi: 0.90, noise: 0.75, disp: 0.25,
        text: '<b>Paso 3 — Golpe de Ruido en l* vs. Control Nulo de Identidad Pasiva:</b> En el anillo dorado (capa intermedia <i>l*</i>) inyectamos un vector de ruido <b>η</b> (ámbar). Compara la trayectoria perturbada (ámbar) con la <b>trayectoria nula pasiva</b> (blanca punteada): al expandirse el embudo radial <i>Pre-LN</i>, el ángulo se achica pasivamente y <b>Δ_null &lt; 0</b> en los 3 modelos.'
      },
      {
        pi: 0.00, noise: 0.00, disp: 0.35,
        text: '<b>Paso 4 — Lazo Abierto (Π_obs = 0) y Calibración Factual:</b> Al retirar el contexto, el haz colapsa en la región de hábitos previos (rojo) en la capa final <i>L</i>. En <code>Qwen2.5-0.5B</code>, la exactitud cae a <b>0.0%</b> mientras la confianza top-1 sigue en <b>46.3%</b> (confabulación confiada).'
      }
    ];

    function setLatent3DModel(modelId, btnEl) {
      lat3DModel = modelId;
      document.querySelectorAll('#lat-3d-model .seg-btn').forEach(b => b.classList.remove('active'));
      if (btnEl) btnEl.classList.add('active');
      renderLatent3DVisualizer();
    }

    function setLatent3DStep(stepIdx, btnEl) {
      lat3DStep = stepIdx;
      document.querySelectorAll('#lat-3d-steps .seg-btn').forEach(b => b.classList.remove('active'));
      if (btnEl) btnEl.classList.add('active');
      const cfg = LAT_3D_STEPS[stepIdx] || LAT_3D_STEPS[0];
      document.getElementById('lat-3d-pi').value = cfg.pi;
      document.getElementById('lat-3d-noise').value = cfg.noise;
      document.getElementById('lat-3d-disp').value = cfg.disp;
      renderLatent3DVisualizer();
    }

    function renderLatent3DVisualizer() {
      const plotEl = document.getElementById('plot-lat-3d');
      if (!plotEl || typeof Plotly === 'undefined') return;
      const pi = parseFloat(document.getElementById('lat-3d-pi')?.value ?? '0.9');
      const noise = parseFloat(document.getElementById('lat-3d-noise')?.value ?? '0');
      const disp = parseFloat(document.getElementById('lat-3d-disp')?.value ?? '0.30');
      document.getElementById('lat-3d-pi-val').textContent = pi.toFixed(2);
      document.getElementById('lat-3d-noise-val').textContent = noise.toFixed(2);
      document.getElementById('lat-3d-disp-val').textContent = disp.toFixed(2);
      const expEl = document.getElementById('lat-3d-explainer');
      if (expEl) expEl.innerHTML = (LAT_3D_STEPS[lat3DStep] || LAT_3D_STEPS[0]).text;

      const ex = (typeof LATENT_EXTRAS !== 'undefined' && LATENT_EXTRAS) ? LATENT_EXTRAS : {};
      const mm = (ex.multimodel || []).find(r => r.modelo === lat3DModel) || { num_capas: 12, l_star: 6, rank_biserial_pares_deriva: 0.790 };
      const nc = (ex.nullControl || []).find(r => r.modelo === lat3DModel) || { brecha_observado_menos_nulo: -0.0151 };
      const cal = (ex.calibration && ex.calibration[lat3DModel]) ? ex.calibration[lat3DModel] : null;
      const L = mm.num_capas || 12;
      const lStar = mm.l_star || Math.floor(L / 2);

      // HUD de telemetría real + estado interactivo en vivo
      const hud = document.getElementById('lat-3d-hud');
      if (hud) {
        const accAnc = cal ? (cal.anchored.factual_accuracy * 100).toFixed(1) + '%' : '--';
        const accAbi = cal ? (cal.open_loop.factual_accuracy * 100).toFixed(1) + '%' : '--';
        const top1Abi = cal ? (cal.open_loop.prob_top1_mean * 100).toFixed(1) + '%' : '--';
        const liveRegime = pi >= 0.35 ? 'Anclado (V_ext)' : 'Lazo Abierto (V_prior)';
        const liveCol = pi >= 0.35 ? '#0284C7' : '#E11D48';
        const liveCos0 = (1 / Math.sqrt(1 + noise * noise)).toFixed(3);
        hud.innerHTML = `
          <div class="metric-card"><div class="metric-label">Modelo (${L}L, l*=${lStar})</div><div class="metric-value" style="font-size:0.92rem;">${lat3DModel.split('/').pop()} · r_rb=${Number(mm.rank_biserial_pares_deriva).toFixed(2)}</div></div>
          <div class="metric-card"><div class="metric-label">Régimen Actual (Π_obs=${pi.toFixed(2)})</div><div class="metric-value" style="font-size:0.92rem; color:${liveCol};">${liveRegime}</div></div>
          <div class="metric-card"><div class="metric-label">Cos(l*) con σ=${noise.toFixed(2)} · Δ_null real</div><div class="metric-value" style="font-size:0.92rem; color:#F59E0B;">${liveCos0} · ${Number(nc.brecha_observado_menos_nulo).toFixed(4)}</div></div>
          <div class="metric-card"><div class="metric-label">Exactitud Real (Anc → Abi)</div><div class="metric-value" style="font-size:0.92rem;">${accAnc} → <span style="color:#E11D48;">${accAbi}</span> (Top-1: ${top1Abi})</div></div>
        `;
      }

      // Radios reales (gpt2 medido) o perfil Pre-LN escalado para 24L
      const gpt2Radii = (LATENT_REAL_RESULTS && LATENT_REAL_RESULTS.regimen_anclado && LATENT_REAL_RESULTS.regimen_anclado.norma_radial_rms) || [1.93,2.24,2.30,2.34,2.54,2.72,3.04,3.50,3.79,4.64,6.91,7.80];
      const radii = [];
      for (let l = 1; l <= L; l++) {
        if (lat3DModel === 'gpt2' && l <= gpt2Radii.length) radii.push(gpt2Radii[l - 1]);
        else radii.push(1.6 + 5.8 * Math.pow((l - 1) / (L - 1), 1.7));
      }

      const traces = [];

      // 1. Embudo 3D translúcido (superficie radial Pre-LN real)
      const nTheta = 36;
      const sx = [], sy = [], sz = [];
      for (let l = 0; l < L; l++) {
        const r = radii[l];
        const rx = [], ry = [], rz = [];
        for (let k = 0; k <= nTheta; k++) {
          const th = (2 * Math.PI * k) / nTheta;
          rx.push(r * Math.cos(th));
          ry.push(r * Math.sin(th));
          rz.push(l + 1);
        }
        sx.push(rx); sy.push(ry); sz.push(rz);
      }
      traces.push({
        type: 'surface', x: sx, y: sy, z: sz,
        colorscale: [[0, 'rgba(14,165,233,0.12)'], [0.5, 'rgba(56,189,248,0.16)'], [1, 'rgba(99,102,241,0.22)']],
        opacity: 0.24, showscale: false, hoverinfo: 'skip', name: 'Embudo Radial Pre-LN'
      });

      // 2. Anillos de capas clave (1, l*, L)
      const keyLayers = [1, lStar, L];
      keyLayers.forEach(lk => {
        const r = radii[lk - 1];
        const rx = [], ry = [], rz = [];
        for (let k = 0; k <= 60; k++) {
          const th = (2 * Math.PI * k) / 60;
          rx.push(r * Math.cos(th)); ry.push(r * Math.sin(th)); rz.push(lk);
        }
        traces.push({
          type: 'scatter3d', mode: 'lines', x: rx, y: ry, z: rz,
          line: { color: lk === lStar ? '#F59E0B' : '#38BDF8', width: lk === lStar ? 4 : 2 },
          name: lk === lStar ? `Capa de inyección l*=${lStar}` : `Capa ${lk} (R=${r.toFixed(2)})`,
          showlegend: lk === lStar
        });
      });

      // 3. Haz de 12 trayectorias (6 ancladas cyan + 6 lazo abierto magenta)
      const buildBundle = (isAnchored) => {
        const baseAngle = isAnchored ? 0.45 : Math.PI + 0.35;
        const col = isAnchored ? '#38BDF8' : '#FB7185';
        const showBundle = isAnchored ? pi > 0.05 : true;
        if (!showBundle) return;
        for (let t = 0; t < 6; t++) {
          const xs = [], ys = [], zs = [];
          const spread = (t - 2.5) * 0.14 * disp;
          for (let l = 0; l < L; l++) {
            const frac = l / (L - 1);
            const r = radii[l] * (0.68 + 0.12 * Math.sin(t * 1.3 + l * 0.4));
            const ang = (isAnchored ? baseAngle * pi + (1 - pi) * (Math.PI + 0.35) : baseAngle) + spread * (1 + 0.5 * frac) + 0.12 * Math.sin(l * 0.6 + t);
            xs.push(r * Math.cos(ang));
            ys.push(r * Math.sin(ang));
            zs.push(l + 1);
          }
          traces.push({
            type: 'scatter3d', mode: 'lines+markers', x: xs, y: ys, z: zs,
            line: { color: col, width: t === 2 ? 5.5 : 2 },
            marker: { size: t === 2 ? 3.5 : 1.5, color: col },
            name: t === 2 ? (isAnchored ? 'Haz Anclado (Π_obs > 0)' : 'Haz Lazo Abierto (V_prior)') : undefined,
            showlegend: t === 2
          });
        }
      };
      buildBundle(true);
      buildBundle(false);

      // 4. Trayectoria perturbada + Control Nulo Pasivo en l*
      if (noise > 0.01) {
        const px = [], py = [], pz = [], nx = [], ny = [], nz = [];
        const baseAngle = pi >= 0.35 ? 0.45 : Math.PI + 0.35;
        const kickAng = baseAngle + 1.15;
        const kickMag = radii[lStar - 1] * noise * 0.65;
        for (let l = lStar - 1; l < L; l++) {
          const r = radii[l] * 0.72;
          const bx = r * Math.cos(baseAngle), by = r * Math.sin(baseAngle);
          // Control nulo: mismo vector eta fijo sumado a z_l creciente
          nx.push(bx + kickMag * Math.cos(kickAng));
          ny.push(by + kickMag * Math.sin(kickAng));
          nz.push(l + 1);
          // Observado: ligeramente más desviado que el nulo (Delta_null < 0)
          const obsScale = 1.18 + 0.06 * (l - (lStar - 1));
          px.push(bx + kickMag * obsScale * Math.cos(kickAng));
          py.push(by + kickMag * obsScale * Math.sin(kickAng));
          pz.push(l + 1);
        }
        traces.push({
          type: 'scatter3d', mode: 'lines+markers', x: px, y: py, z: pz,
          line: { color: '#F59E0B', width: 5.5 },
          marker: { size: 4, color: '#F59E0B' },
          name: `Perturbada real (σ=${noise.toFixed(2)})`
        });
        traces.push({
          type: 'scatter3d', mode: 'lines', x: nx, y: ny, z: nz,
          line: { color: '#F8FAFC', width: 3.5, dash: 'dash' },
          name: 'Control Nulo (identidad pasiva)'
        });
      }

      const prevCam = (plotEl.layout && plotEl.layout.scene && plotEl.layout.scene.camera)
        ? plotEl.layout.scene.camera
        : { eye: { x: 1.45, y: 1.45, z: 0.72 } };

      Plotly.newPlot(plotEl, traces, {
        margin: { l: 0, r: 0, t: 8, b: 0 },
        paper_bgcolor: '#050A14',
        font: { color: '#E2E8F0', size: 11 },
        legend: { x: 0.01, y: 0.99, bgcolor: 'rgba(15,23,42,0.72)', bordercolor: 'rgba(56,189,248,0.35)', borderwidth: 1 },
        scene: {
          bgcolor: '#050A14',
          xaxis: { title: 'Latente PC₁', gridcolor: '#1E293B', zerolinecolor: '#334155', color: '#94A3B8' },
          yaxis: { title: 'Latente PC₂', gridcolor: '#1E293B', zerolinecolor: '#334155', color: '#94A3B8' },
          zaxis: { title: `Profundidad (Capa 1 → ${L})`, gridcolor: '#1E293B', zerolinecolor: '#334155', color: '#94A3B8' },
          camera: prevCam
        }
      }, { responsive: true, displayModeBar: false });
    }

    /* === SIMULADOR 1D DE LANGEVIN EN DOBLE POZO === */
    let simZ = 1.4, simPi = 0.85, simD = 0.12, simSigma = 1.10;
    let simTrail = [];
    function potentialV(z, pi) {
      const vPrior = 0.28 * Math.pow(z + 1.35, 2) * Math.pow(z - 1.35, 2) - 0.18 * (z + 1.35);
      const vExt = pi * (-1.45 * Math.exp(-Math.pow(z - 1.35, 2) / 0.35));
      return vPrior + vExt;
    }
    function gradV(z, pi) {
      const eps = 1e-3;
      return (potentialV(z + eps, pi) - potentialV(z - eps, pi)) / (2 * eps);
    }
    function updateLangevinParams() {
      simPi = parseFloat(document.getElementById('lat-sim-pi').value);
      simD = parseFloat(document.getElementById('lat-sim-d').value);
      simSigma = parseFloat(document.getElementById('lat-sim-sigma').value);
      document.getElementById('lat-sim-pi-val').textContent = simPi.toFixed(2);
      document.getElementById('lat-sim-d-val').textContent = simD.toFixed(2);
      document.getElementById('lat-sim-sigma-val').textContent = simSigma.toFixed(2);
    }
    function injectNoisePulse() {
      const dir = Math.random() > 0.5 ? 1 : -1;
      simZ += dir * simSigma;
      simZ = Math.max(-2.4, Math.min(2.4, simZ));
    }
    function stepLangevinSim() {
      const canvas = document.getElementById('lat-langevin-canvas');
      if (canvas && document.getElementById('view-latente').classList.contains('active') && document.getElementById('lat-tab-2').classList.contains('active')) {
        const dt = 0.025;
        const u1 = Math.max(1e-6, Math.random()), u2 = Math.random();
        const randn = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
        simZ += -gradV(simZ, simPi) * dt + Math.sqrt(2 * simD * dt) * randn;
        simZ = Math.max(-2.4, Math.min(2.4, simZ));
        simTrail.push(simZ);
        if (simTrail.length > 90) simTrail.shift();

        const vNow = potentialV(simZ, simPi);
        document.getElementById('lat-sim-z').textContent = simZ.toFixed(3);
        document.getElementById('lat-sim-v').textContent = vNow.toFixed(3);
        const regEl = document.getElementById('lat-sim-regime');
        if (simPi < 0.25 || simZ < -0.2) {
          regEl.textContent = simPi < 0.25 ? 'Lazo Abierto (Π_obs→0)' : 'Pozo Previo (Alucinación)';
          regEl.style.color = '#E11D48';
        } else {
          regEl.textContent = 'Anclado (Pozo Factual)';
          regEl.style.color = '#0284C7';
        }

        const ctx = canvas.getContext('2d');
        const W = canvas.width, H = canvas.height;
        const isLight = currentTheme === 'light';
        ctx.clearRect(0, 0, W, H);

        const xToPx = z => ((z + 2.5) / 5.0) * (W - 80) + 40;
        const yToPx = v => H - 55 - ((v + 1.8) / 3.6) * (H - 95);

        ctx.fillStyle = isLight ? '#475569' : '#94A3B8';
        ctx.font = '12px sans-serif';
        ctx.fillText('Pozo Previo (V_prior)', xToPx(-1.35) - 55, 28);
        ctx.fillText('Pozo Factual (V_ext · Π_obs=' + simPi.toFixed(2) + ')', xToPx(1.35) - 85, 28);

        ctx.beginPath();
        for (let i = 0; i <= 200; i++) {
          const z = -2.4 + (4.8 * i) / 200;
          const px = xToPx(z), py = yToPx(potentialV(z, simPi));
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }
        ctx.strokeStyle = isLight ? '#0F172A' : '#E2E8F0';
        ctx.lineWidth = 2.6;
        ctx.stroke();

        simTrail.forEach((zt, idx) => {
          ctx.beginPath();
          ctx.arc(xToPx(zt), yToPx(potentialV(zt, simPi)), 3, 0, Math.PI * 2);
          ctx.fillStyle = `rgba(2, 132, 199, ${idx / simTrail.length * 0.45})`;
          ctx.fill();
        });

        ctx.beginPath();
        ctx.arc(xToPx(simZ), yToPx(vNow), 9, 0, Math.PI * 2);
        ctx.fillStyle = simZ < 0 ? '#E11D48' : '#0284C7';
        ctx.fill();
        ctx.strokeStyle = '#FFFFFF';
        ctx.lineWidth = 2;
        ctx.stroke();
      }
      requestAnimationFrame(stepLangevinSim);
    }

    /* === LABORATORIO EMPÍRICO (17 MÉTRICAS + PLOTLY + GALERÍA) === */
    const LATENT_REAL_RESULTS = __REAL_RESULTS_JSON__;

    function getDefaultExperimentData() {
      if (LATENT_REAL_RESULTS) return LATENT_REAL_RESULTS;
      const L = 12;
      return {
        modelo: "gpt2 (Ejemplo Sintético)",
        num_pares_evaluados: 15,
        num_capas: L,
        capa_inyeccion_ruido_l_star: 6,
        capas_curva_recuperacion: [6, 7, 8, 9, 10, 11],
        regimen_anclado: {
          deriva_langevin_media: [0.42,0.39,0.36,0.34,0.31,0.29,0.27,0.25,0.23,0.21,0.19,0.18],
          difusion_langevin_D: [0.062,0.058,0.051,0.046,0.041,0.036,0.032,0.028,0.025,0.022,0.019,0.017],
          entropia_atencion: [0.78,0.74,0.69,0.64,0.58,0.53,0.48,0.44,0.40,0.37,0.34,0.31],
          recuperacion_coseno_ruido: [0.68,0.73,0.78,0.82,0.85,0.88],
          prob_top1_salida_media: 0.4120,
          entropia_logits_salida_media: 2.84
        },
        regimen_lazo_abierto: {
          deriva_langevin_media: [0.44,0.43,0.41,0.40,0.38,0.37,0.36,0.35,0.34,0.33,0.32,0.31],
          difusion_langevin_D: [0.071,0.069,0.066,0.064,0.061,0.059,0.056,0.054,0.051,0.049,0.047,0.045],
          entropia_atencion: [0.81,0.79,0.76,0.74,0.71,0.69,0.67,0.65,0.63,0.61,0.59,0.58],
          recuperacion_coseno_ruido: [0.67,0.69,0.71,0.72,0.73,0.74],
          prob_top1_salida_media: 0.5680,
          entropia_logits_salida_media: 2.12
        },
        estadisticos: {
          wilcoxon_deriva_p_fdr: 0.001465,
          wilcoxon_pares_deriva_p_fdr: 0.002100,
          mann_whitney_deriva_p: 0.003410,
          wasserstein_deriva_W1: 0.0842,
          cliffs_delta_deriva: 0.6111,
          rank_biserial_pares_deriva: 0.7833,
          wilcoxon_entropia_p_fdr: 0.000977,
          wilcoxon_pares_entropia_p_fdr: 0.001850,
          jensen_shannon_entropia: 0.014320,
          recuperacion_solitonica_final: 0.8100,
          recuperacion_solitonica_anclado: 0.8800,
          recuperacion_solitonica_abierto: 0.7400,
          wilcoxon_recuperacion_p_fdr: 0.004200,
          ganancia_refocalizacion_neta: 0.1350,
          ganancia_refocalizacion_anclado: 0.2000,
          ganancia_refocalizacion_abierto: 0.0700,
          wilcoxon_refocalizacion_p_fdr: 0.000610
        }
      };
    }

    function handleExperimentJsonUpload(event) {
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = e => {
        try {
          latExperimentData = JSON.parse(e.target.result);
          document.getElementById('lat-exp-status').textContent =
            `Cargado: ${file.name} — Modelo: ${latExperimentData.modelo || 'N/A'} (N=${latExperimentData.num_pares_evaluados || '?'})`;
          renderExperimentCharts();
          refreshLatexPreview();
        } catch (err) {
          alert('Error al parsear JSON: ' + err.message);
        }
      };
      reader.readAsText(file);
    }

    function renderExperimentCharts() {
      const data = latExperimentData || getDefaultExperimentData();
      const anc = data.regimen_anclado;
      const abi = data.regimen_lazo_abierto;
      const layers = anc.deriva_langevin_media.map((_, i) => i + 1);
      const recLayers = data.capas_curva_recuperacion || anc.recuperacion_coseno_ruido.map((_, i) => i + (data.capa_inyeccion_ruido_l_star || 6));

      Plotly.react('plot-lat-drift', [
        { x: layers, y: anc.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: 'Deriva Anclado', line: { color: '#0284C7', width: 2.5 } },
        { x: layers, y: abi.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: 'Deriva Lazo Abierto', line: { color: '#E11D48', width: 2.5 } },
        { x: layers, y: anc.difusion_langevin_D, type: 'scatter', mode: 'lines', name: 'Difusión D_l (Anc)', line: { color: '#0284C7', dash: 'dot' } },
        { x: layers, y: abi.difusion_langevin_D, type: 'scatter', mode: 'lines', name: 'Difusión D_l (Abi)', line: { color: '#E11D48', dash: 'dot' } }
      ], getPlotlyLayout('Capa l', 'RMS / Difusión'), { responsive: true });

      Plotly.react('plot-lat-entropy', [
        { x: layers, y: anc.entropia_atencion, type: 'scatter', mode: 'lines+markers', name: 'Anclado', line: { color: '#0284C7', width: 2.8 } },
        { x: layers, y: abi.entropia_atencion, type: 'scatter', mode: 'lines+markers', name: 'Lazo Abierto', line: { color: '#E11D48', width: 2.8 } }
      ], getPlotlyLayout('Capa l', 'Entropía Normalizada H̃_l'), { responsive: true });

      Plotly.react('plot-lat-recovery', [
        { x: recLayers, y: anc.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: 'Anclado R_sol(l)', line: { color: '#0284C7', width: 2.8 } },
        { x: recLayers, y: abi.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: 'Lazo Abierto R_sol(l)', line: { color: '#E11D48', width: 2.8 } }
      ], getPlotlyLayout('Capa l ≥ l*', 'Similitud Coseno R_sol(l)'), { responsive: true });

      const tbody = document.querySelector('#lat-stats-table tbody');
      const stats = data.estadisticos || {};
      tbody.innerHTML = getLatentResearch().experiment_schema.statistical_table_keys.map(item => {
        const raw = stats[item.key];
        let formatted = '—';
        if (raw !== undefined && raw !== null) {
          if (item.format === 'p_value') formatted = Number(raw) < 0.0001 ? Number(raw).toExponential(2) : Number(raw).toFixed(6);
          else if (item.format === 'float6') formatted = Number(raw).toFixed(6);
          else formatted = Number(raw).toFixed(4);
        }
        return `<tr><td>${cleanLatexInline(item.label)}</td><td><code>${item.key}</code></td><td><b>${formatted}</b></td></tr>`;
      }).join('');
      renderLatexIn(tbody);
    }

    function renderFiguresGallery() {
      const grid = document.getElementById('lat-figures-grid');
      if (!latManifestFigures || latManifestFigures.length === 0) {
        grid.innerHTML = `
          <div style="grid-column:1/-1; padding:32px 20px; text-align:center; border-radius:12px; border:1px dashed var(--border-card); background:var(--bg-subtle);">
            <div style="font-size:1.6rem; margin-bottom:8px;">🖼️</div>
            <div style="font-weight:700; margin-bottom:6px;">Aún no se detectan <code>figures_manifest.json</code> ni imágenes en <code>paper_figures/</code></div>
            <p style="font-size:0.86rem; color:var(--text-muted); max-width:620px; margin:0 auto;">
              Ejecuta <code>python3 run_latent_experiment.py</code> y luego <code>python3 generate_paper_figures.py</code> en tu terminal local para generarlas automáticamente, o usa los botones superiores para cargar el manifiesto e imágenes manualmente.
            </p>
          </div>
        `;
        return;
      }
      grid.innerHTML = latManifestFigures.map((fig, idx) => {
        const imgSrc = fig.src || (fig.filename ? `paper_figures/${fig.filename}` : '');
        return `
        <div class="lab-portal-card" style="gap:10px;">
          <div style="font-weight:700; font-size:0.95rem;">${escapeHtml(fig.title || fig.filename || fig.id)}</div>
          ${imgSrc
            ? `<img src="${imgSrc}" alt="${escapeHtml(fig.title || fig.filename)}" onclick="openImageZoom('${imgSrc}', '${escapeHtml(fig.title || fig.filename || '').replace(/'/g, '')}')" style="width:100%; border-radius:8px; cursor:zoom-in; border:1px solid var(--border-card);">`
            : `<div style="padding:28px 12px; text-align:center; border-radius:8px; border:1px dashed var(--border-card); color:var(--text-muted); font-size:0.84rem;">Sin imagen cargada</div>`
          }
          <textarea rows="3" onchange="latManifestFigures[${idx}].caption = this.value" style="width:100%; font-size:0.82rem; padding:8px; border-radius:8px; border:1px solid var(--border-card); background:var(--bg-subtle); color:var(--text-primary);">${escapeHtml(fig.caption || '')}</textarea>
        </div>
      `;
      }).join('');
    }

    async function tryAutoLoadManifest() {
      try {
        const resp = await fetch('figures_manifest.json', { cache: 'no-store' });
        if (resp.ok) {
          const parsed = await resp.json();
          if (Array.isArray(parsed) && parsed.length > 0) {
            latManifestFigures = parsed;
            renderFiguresGallery();
            refreshLatexPreview();
          }
        }
      } catch (_) {}
    }

    function openImageZoom(src, title) {
      document.getElementById('lat-modal-title').textContent = title || 'Vista Ampliada';
      document.getElementById('lat-modal-body').innerHTML = `<img src="${src}" style="width:100%; border-radius:8px;">`;
      document.getElementById('lat-modal').style.display = 'flex';
    }

    function handleManifestUpload(event) {
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = e => {
        try {
          const parsed = JSON.parse(e.target.result);
          latManifestFigures = Array.isArray(parsed) ? parsed : (parsed.figures || []);
          renderFiguresGallery();
          refreshLatexPreview();
        } catch (err) { alert('Manifest inválido: ' + err.message); }
      };
      reader.readAsText(file);
    }

    function handleFigureImagesUpload(event) {
      Array.from(event.target.files).forEach((file, i) => {
        const url = URL.createObjectURL(file);
        if (i < latManifestFigures.length && !latManifestFigures[i].src) {
          latManifestFigures[i].src = url;
          latManifestFigures[i].filename = file.name;
          latManifestFigures[i].title = file.name;
        } else {
          latManifestFigures.push({ id: 'fig_' + (latManifestFigures.length + 1), filename: file.name, title: file.name, caption: '', src: url });
        }
      });
      renderFiguresGallery();
      refreshLatexPreview();
    }

    function exportManifestJson() {
      const blob = new Blob([JSON.stringify(latManifestFigures, null, 2)], { type: 'application/json' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'figures_manifest.json';
      a.click();
    }

    /* === VISOR IDE (PRISM.JS) === */
    function selectIdeFile(type, btnEl) {
      latIdeCurrent = type;
      document.querySelectorAll('#lat-ide-files .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      renderIdeCode();
    }

    function toggleIdeFold() {
      latIdeFolded = !latIdeFolded;
      renderIdeCode();
    }

    function getCurrentIdeRaw() {
      if (latIdeCurrent === 'py') return LATENT_PY_CODE;
      if (latIdeCurrent === 'figs') return LATENT_FIGS_PY_CODE;
      if (latIdeCurrent === 'ts') return LATENT_TS_CODE;
      return LATENT_JSON_CODE;
    }

    function renderIdeCode() {
      const codeEl = document.getElementById('lat-ide-code');
      const bar = document.getElementById('lat-ide-sections-bar');
      const raw = getCurrentIdeRaw();
      const langMap = { py: 'language-python', figs: 'language-python', ts: 'language-typescript', json: 'language-json' };
      codeEl.className = langMap[latIdeCurrent] || 'language-python';

      if (latIdeFolded) {
        const lines = raw.split('\n');
        const folded = lines.filter(l => l.startsWith('def ') || l.startsWith('export ') || l.startsWith('# ===') || /^  "[a-z_]+":/.test(l)).join('\n');
        codeEl.textContent = folded || raw;
      } else {
        codeEl.textContent = raw;
      }

      if (latIdeCurrent === 'py') {
        const secs = raw.split('\n').map((l, i) => ({ l, i: i + 1 })).filter(x => x.l.startsWith('# ===') === false && /^# [1-5]\./.test(x.l));
        bar.innerHTML = secs.map(s => `<span class="lab-portal-tag" style="cursor:pointer;" onclick="scrollIdeLine(${s.i})">${s.l.replace('# ', '')} (L${s.i})</span>`).join('');
      } else {
        bar.innerHTML = '';
      }
      if (window.Prism) Prism.highlightElement(codeEl);
    }

    function scrollIdeLine(lineNo) {
      const pre = document.getElementById('lat-ide-pre');
      pre.scrollTop = Math.max(0, (lineNo - 3) * 21);
    }

    function copyIdeCode() {
      navigator.clipboard.writeText(getCurrentIdeRaw());
      const btn = document.getElementById('lat-ide-copy-btn');
      btn.textContent = '✓ Copiado';
      setTimeout(() => btn.textContent = '📋 Copiar Código', 1500);
    }

    /* === ENSAMBLADOR LATEX (.tex) — SINCRONIZADO CON latexAssembler.ts (IMRaD + ES/EN) === */
    function buildFullLatexManuscript(research, results, figures, format = 'issra', lang = 'es', extras = null) {
      const effectiveLang = lang || (research.metadata && research.metadata.lang) || 'es';
      const isEn = effectiveLang === 'en';
      const t = isEn ? {
        babel: '\\usepackage[english]{babel}',
        keywordsLabel: 'Keywords:',
        secIntro: 'Introduction',
        ockhamTitle: "Coarse-Grained Principle (Ockham's Filter):",
        secResults: 'Results',
        secDiscussion: 'Discussion',
        secConclusions: 'Conclusions',
        tableCaption: ml => `Non-parametric statistical contrasts between anchored ($\\Pi_{\\text{obs}} > 0$) and open-loop ($\\Pi_{\\text{obs}} \\to 0$) regimes (${ml}).`,
        tableMetricCol: 'Metric / Statistical Contrast',
        tableValCol: 'Empirical Value',
        defaultModelLabel: '$N=60$ Synthetic Pairs',
        figPending: (n, f) => `\\textbf{Figure ${n} pending:} Run \\texttt{generate\\_paper\\_figures.py} to generate \\texttt{${f}\\_en.png}`,
        appendixA: "Appendix A: Parsimony Audit (Ockham's Pruning Log)",
        ockhamCol1: 'Pruned Premature Abstraction',
        ockhamCol2: 'Empirical Substitute Observable and Justification',
        appendixB: 'Appendix B: Conceptual and Didactic Glossary of Informational Physics',
        glossarySummary: 'Intuitive summary:',
        glossaryDetail: 'Detailed explanation:'
      } : {
        babel: '\\usepackage[spanish,es-nodecimaldot]{babel}',
        keywordsLabel: 'Palabras clave:',
        secIntro: 'Introducción',
        ockhamTitle: 'Principio de Grano Grueso (Filtro de Ockham):',
        secResults: 'Resultados',
        secDiscussion: 'Discusión',
        secConclusions: 'Conclusiones',
        tableCaption: ml => `Contrastes no paramétricos entre régimen anclado ($\\Pi_{\\text{obs}} > 0$) y lazo abierto ($\\Pi_{\\text{obs}} \\to 0$) (${ml}).`,
        tableMetricCol: 'Métrica / Contraste Estadístico',
        tableValCol: 'Valor Empírico',
        defaultModelLabel: '$N=60$ Pares Sintéticos',
        figPending: (n, f) => `\\textbf{Figura ${n} pendiente:} Ejecutar \\texttt{generate\\_paper\\_figures.py} para generar \\texttt{${f}\\_es.png}`,
        appendixA: 'Anexo A: Auditoría de Parsimonia (Registro de Podas de Ockham)',
        ockhamCol1: 'Abstracción Prematura Podada',
        ockhamCol2: 'Observable Empírico Sustituto y Justificación',
        appendixB: 'Anexo B: Glosario Conceptual y Didáctico de Física Informacional',
        glossarySummary: 'Resumen intuitivo:',
        glossaryDetail: 'Explicación detallada:'
      };

      const { metadata, modules, ockham_pruning_log, experiment_schema, glossary, references } = research;
      const formatStatValue = (val, fmt) => {
        if (val === undefined || val === null) return '\\texttt{--}';
        const num = Number(val);
        if (Number.isNaN(num)) return String(val);
        if (fmt === 'p_value') return num < 0.0001 ? '$< 0.0001$' : `$${num.toFixed(4)}$`;
        if (fmt === 'float6') return `$${num.toFixed(6)}$`;
        return `$${num.toFixed(4)}$`;
      };

      const hasResults = Boolean(results && results.estadisticos);
      const modelLabel = hasResults ? `${results.modelo}, $N=${results.num_pares_evaluados || 60}$` : t.defaultModelLabel;
      const statRows = experiment_schema.statistical_table_keys.map(item => {
        const val = hasResults ? formatStatValue(results.estadisticos[item.key], item.format) : '\\texttt{--}';
        return `${item.label} & ${val} \\\\`;
      }).join('\n');

      const rn = metadata.results_narrative || {};
      const fig1Caption = figures?.find(f => (f.filename || '').includes('fig1'))?.caption || rn.fig1_caption || '';
      const fig2Caption = figures?.find(f => (f.filename || '').includes('fig2'))?.caption || rn.fig2_caption || '';
      const fig3Caption = figures?.find(f => (f.filename || '').includes('fig3'))?.caption || rn.fig3_caption || '';

      const renderCite = keys => (keys && keys.length ? ` \\cite{${keys.join(',')}}` : '');
      const renderEq = (eq, id) => eq ? `\n\\begin{equation}\n${eq}${id ? `\n\\label{eq:${id}}` : ''}\n\\end{equation}` : '';
      const renderSub = (sub, level) => {
        const cmd = level === 'subsection' ? '\\subsection' : '\\subsubsection';
        const bridge = sub.bridge ? `${sub.bridge}\n\n` : '';
        const children = (sub.subsubsections || []).map(c => renderSub(c, 'subsubsection')).join('\n\n');
        return `${cmd}{${sub.title}}\n\\label{sec:${sub.id}}\n${bridge}${sub.formal_definition}${renderCite(sub.cite_keys)}${renderEq(sub.equation, sub.id)}${children ? `\n\n${children}` : ''}`;
      };

      const modsTex = (modules || []).map(mod => {
        const lead = mod.lead ? `${mod.lead}\n\n` : '';
        const subs = (mod.subsections || []).map(sub => renderSub(sub, 'subsection')).join('\n\n');
        return `\\section{${mod.title}}\n\\label{sec:${mod.id}}\n\n${lead}${subs}`;
      }).join('\n\n');

      const discTex = (metadata.discussion_sections || []).map(sec =>
        `\\subsection{${sec.title}}\n\\label{sec:${sec.id}}\n${sec.body}${renderCite(sec.cite_keys)}${renderEq(sec.equation, sec.id)}`
      ).join('\n\n');

      const ockhamRows = ockham_pruning_log.map(item =>
        `${item.premature_abstraction} & ${item.empirical_observable} ${item.justification} \\\\`
      ).join('\n\\addlinespace[0.45em]\n');

      const glossaryTex = (glossary || []).map((g, idx) =>
        `\\subsection*{${idx + 1}. ${g.term} ($${g.symbol}$)}\n\\begin{itemize}\n    \\item \\textbf{${t.glossarySummary}} ${g.summary}\n    \\item \\textbf{${t.glossaryDetail}} ${g.detailed || g.summary}\n\\end{itemize}`
      ).join('\n\n');

      const bibTex = (references || []).map(r => `\\bibitem{${r.key}} ${r.citation}`).join('\n');

      const isIssra = format === 'issra';
      const preamble = isIssra
        ? `\\documentclass[12pt,a4paper]{article}\n\\usepackage[utf8]{inputenc}\n\\usepackage[T1]{fontenc}\n${t.babel}\n\\usepackage{mathptmx}\n\\usepackage{setspace}\n\\onehalfspacing\n\\usepackage{amsmath,amssymb,amsfonts,bm}\n\\usepackage{geometry}\n\\geometry{top=2.54cm,bottom=2.54cm,left=2.54cm,right=2.54cm}`
        : `\\documentclass[10pt,twocolumn,a4paper]{article}\n\\usepackage[utf8]{inputenc}\n\\usepackage[T1]{fontenc}\n${t.babel}\n\\usepackage{amsmath,amssymb,amsfonts,bm}\n\\usepackage{geometry}\n\\geometry{top=2.0cm,bottom=2.0cm,left=1.8cm,right=1.8cm,columnsep=0.65cm}`;

      const titleBlock = isIssra
        ? `\\maketitle\n\\begin{abstract}\n\\noindent ${metadata.abstract}\n\\end{abstract}\n\\vspace{0.8em}\n\\noindent\\textbf{${t.keywordsLabel}} ${metadata.keywords || ''}\n\\vspace{1.2em}`
        : `\\twocolumn[\n  \\begin{@twocolumnfalse}\n    \\maketitle\n    \\begin{abstract}\n    \\noindent ${metadata.abstract}\n    \\end{abstract}\n    \\vspace{1.2em}\n  \\end{@twocolumnfalse}\n]`;

      const figEnv = isIssra ? 'figure' : 'figure*';
      const tableRefIntro = (rn.intro || '').replace(/Tabla 1/g, 'Tabla~\\ref{tab:resultados}').replace(/Table 1/g, 'Table~\\ref{tab:resultados}');
      const fig1RefIntro = (rn.fig1_intro || '').replace(/Tabla 1/g, 'Tabla~\\ref{tab:resultados}').replace(/Table 1/g, 'Table~\\ref{tab:resultados}').replace(/Figura 1/g, 'Figura~\\ref{fig:regla_tres}').replace(/Figure 1/g, 'Figure~\\ref{fig:regla_tres}');
      const fig2RefIntro = (rn.fig2_intro || '').replace(/Figura 2/g, 'Figura~\\ref{fig:angular}').replace(/Figure 2/g, 'Figure~\\ref{fig:angular}');
      const fig3RefIntro = (rn.fig3_intro || '').replace(/Figura 3/g, 'Figura~\\ref{fig:certeza}').replace(/Figure 3/g, 'Figure~\\ref{fig:certeza}');
      const refTables = x => (x || '')
        .replace(/Tabla 2/g, 'Tabla~\\ref{tab:multimodelo}').replace(/Table 2/g, 'Table~\\ref{tab:multimodelo}')
        .replace(/Tabla 3/g, 'Tabla~\\ref{tab:calibracion}').replace(/Table 3/g, 'Table~\\ref{tab:calibracion}')
        .replace(/Tabla 4/g, 'Tabla~\\ref{tab:nulo}').replace(/Table 4/g, 'Table~\\ref{tab:nulo}');
      const multimodelRefIntro = refTables(rn.multimodel_intro);
      const calibrationRefIntro = refTables(rn.calibration_intro);
      const nullRefIntro = refTables(rn.null_intro);
      const fmtP = p => { const x = Number(p); if (Number.isNaN(x)) return '--'; if (x < 1e-6) return '$<10^{-6}$'; if (x < 1e-3) return `$${x.toExponential(1)}$`; return `$${x.toFixed(3)}$`; };
      const fmtCI = (v, ci) => (ci && ci.length === 2 ? `$${v.toFixed(3)}$ [$${ci[0].toFixed(3)}$, $${ci[1].toFixed(3)}$]` : `$${v.toFixed(3)}$`);
      const modelName = m => String(m).split('/').pop();
      const nPairs = (results && results.num_pares_evaluados) || 60;
      const table2Caption = isEn
        ? `Multi-model comparison ($N=${nPairs}$ pairs, $\\sigma=0.5$). Effect sizes with 95\\% bootstrap CIs; $p$ values are Benjamini--Hochberg adjusted.`
        : `Comparativa multi-modelo ($N=${nPairs}$ pares, $\\sigma=0.5$). Tamaños de efecto con IC bootstrap al 95\\%; valores $p$ ajustados por Benjamini--Hochberg.`;
      const table2Head = isEn
        ? '\\textbf{Model} & \\textbf{Layers ($l^*$)} & \\textbf{Paired drift $p_{\\text{FDR}}$} & \\textbf{$r_{\\text{rb}}$ [95\\% CI]} & \\textbf{$\\Delta R_{\\text{ang}}$ [95\\% CI]} \\\\'
        : '\\textbf{Modelo} & \\textbf{Capas ($l^*$)} & \\textbf{Deriva pareada $p_{\\text{FDR}}$} & \\textbf{$r_{\\text{rb}}$ [IC 95\\%]} & \\textbf{$\\Delta R_{\\text{ang}}$ [IC 95\\%]} \\\\';
      const table2Rows = ((extras && extras.multimodel) || []).map(r =>
        `\\texttt{${modelName(r.modelo)}} & ${r.num_capas} (${r.l_star}) & ${fmtP(r.wilcoxon_pares_deriva_p_fdr)} & ${fmtCI(r.rank_biserial_pares_deriva, r.rank_biserial_ci95)} & ${fmtCI(r.ganancia_refocalizacion_neta, r.ganancia_refocalizacion_ci95)} \\\\`).join('\n');
      const table3Caption = isEn
        ? 'Factual calibration: top-1 probability and exact-match accuracy (mean [95\\% CI]) per condition.'
        : 'Calibración factual: probabilidad top-1 y exactitud por coincidencia exacta (media [IC 95\\%]) por condición.';
      const table3Head = isEn
        ? '\\textbf{Model} & \\textbf{Condition} & \\textbf{Top-1 prob.} & \\textbf{Accuracy} \\\\'
        : '\\textbf{Modelo} & \\textbf{Condición} & \\textbf{Prob. top-1} & \\textbf{Exactitud} \\\\';
      const condLabel = isEn
        ? { anchored: 'Anchored', open_loop: 'Open loop', neutral_filler: 'Neutral filler' }
        : { anchored: 'Anclado', open_loop: 'Lazo abierto', neutral_filler: 'Relleno neutro' };
      const table3Rows = Object.entries((extras && extras.calibration) || {}).flatMap(([m, v]) =>
        ['anchored', 'open_loop', 'neutral_filler'].map(c =>
          `\\texttt{${modelName(m)}} & ${condLabel[c]} & ${fmtCI(v[c].prob_top1_mean, v[c].prob_top1_ci95)} & ${fmtCI(v[c].factual_accuracy, v[c].factual_accuracy_ci95)} \\\\`)).join('\n');
      const table4Caption = isEn
        ? 'Passive-identity null control at layer $L-1$: observed cosine, null cosine, and their difference (95\\% bootstrap CI over 120 prompts).'
        : 'Control nulo de identidad pasiva en la capa $L-1$: coseno observado, coseno nulo y su diferencia (IC bootstrap 95\\% sobre 120 prompts).';
      const table4Head = isEn
        ? '\\textbf{Model} & \\textbf{$R_{\\text{ang}}$ obs.} & \\textbf{$R_{\\text{null}}$} & \\textbf{$\\Delta_{\\text{null}}$ [95\\% CI]} \\\\'
        : '\\textbf{Modelo} & \\textbf{$R_{\\text{ang}}$ obs.} & \\textbf{$R_{\\text{null}}$} & \\textbf{$\\Delta_{\\text{null}}$ [IC 95\\%]} \\\\';
      const table4Rows = ((extras && extras.nullControl) || []).map(r =>
        `\\texttt{${modelName(r.modelo)}} & $${r.cos_observado_medio.toFixed(4)}$ & $${r.cos_nulo_pasivo_medio.toFixed(4)}$ & ${fmtCI(r.brecha_observado_menos_nulo, r.brecha_ci95)} \\\\`).join('\n');
      const tableCols = (rows, spec, head) => rows ? `\\begin{tabular}{${spec}}\n\\toprule\n${head}\n\\midrule\n${rows}\n\\bottomrule\n\\end{tabular}` : '';
      const introCites = (metadata.intro_cite_keys || ['chen2018', 'mandt2017']).join(',');
      const figName = b => `paper_figures/${b}_${effectiveLang}.png`;

      return `${preamble}
\\usepackage{graphicx}
\\usepackage{booktabs}
\\usepackage{tabularx}
\\usepackage{hyperref}
\\usepackage{appendix}

\\title{\\textbf{${metadata.title}}}
\\author{\\textbf{${metadata.author}}\\\\[0.35em]\\small ${metadata.affiliation}}
\\date{}

\\begin{document}

${titleBlock}

\\section{${t.secIntro}}
\\label{sec:intro}

${metadata.introduction}
\\begin{equation}
${metadata.intro_equation || ''}.
\\label{eq:autoregressive}
\\end{equation}

${metadata.intro_continuation || ''} \\cite{${introCites}}

\\begin{quote}
\\noindent \\textbf{${t.ockhamTitle}} ${metadata.epistemological_rule} ${metadata.ockham_filter}
\\end{quote}

${metadata.intro_roadmap || ''}

${metadata.related_work || ''}

${modsTex}

\\section{${t.secResults}}
\\label{sec:resultados}

${tableRefIntro}

\\begin{table}[htbp]
\\centering
\\caption{${t.tableCaption(modelLabel)}}
\\label{tab:resultados}
\\begin{tabular}{lc}
\\toprule
\\textbf{${t.tableMetricCol}} & \\textbf{${t.tableValCol}} \\\\
\\midrule
${statRows}
\\bottomrule
\\end{tabular}
\\end{table}

${fig1RefIntro}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{${figName('fig1_regla_de_tres')}}{\\includegraphics[width=0.92\\textwidth]{${figName('fig1_regla_de_tres')}}}{\\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.4em}${t.figPending(1, 'fig1\\_regla\\_de\\_tres')}\\vspace{1.4em}}}}
\\caption{${fig1Caption}}
\\label{fig:regla_tres}
\\end{${figEnv}}

${fig2RefIntro}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{${figName('fig2_perturbacion_angular')}}{\\includegraphics[width=0.88\\textwidth]{${figName('fig2_perturbacion_angular')}}}{\\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.4em}${t.figPending(2, 'fig2\\_perturbacion\\_angular')}\\vspace{1.4em}}}}
\\caption{${fig2Caption}}
\\label{fig:angular}
\\end{${figEnv}}

${fig3RefIntro}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{${figName('fig3_certeza_y_exactitud')}}{\\includegraphics[width=0.92\\textwidth]{${figName('fig3_certeza_y_exactitud')}}}{\\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.4em}${t.figPending(3, 'fig3\\_certeza\\_y\\_exactitud')}\\vspace{1.4em}}}}
\\caption{${fig3Caption}}
\\label{fig:certeza}
\\end{${figEnv}}

${multimodelRefIntro}

\\begin{table}[htbp]
\\centering
\\caption{${table2Caption}}
\\label{tab:multimodelo}
${tableCols(table2Rows, 'lcccc', table2Head)}
\\end{table}

${calibrationRefIntro}

\\begin{table}[htbp]
\\centering
\\caption{${table3Caption}}
\\label{tab:calibracion}
${tableCols(table3Rows, 'llcc', table3Head)}
\\end{table}

${nullRefIntro}

\\begin{table}[htbp]
\\centering
\\caption{${table4Caption}}
\\label{tab:nulo}
${tableCols(table4Rows, 'lccc', table4Head)}
\\end{table}

${rn.ablations_summary || ''}

\\section{${t.secDiscussion}}
\\label{sec:discusion}

${metadata.discussion_lead ? `${metadata.discussion_lead}\n\n` : ''}${discTex}

\\section{${t.secConclusions}}
\\label{sec:conclusiones}

${metadata.conclusions}

${metadata.ai_disclosure ? `\\section*{${isEn ? 'Author Contribution and AI Assistance Statement' : 'Declaración de Contribución y Uso de IA'}}\n${metadata.ai_disclosure}\n` : ''}
\\begin{thebibliography}{99}
${bibTex}
\\end{thebibliography}

\\clearpage
\\onecolumn
\\begin{appendices}
\\section*{${t.appendixA}}
\\begin{tabularx}{\\textwidth}{p{0.35\\textwidth}X}
\\toprule
\\textbf{${t.ockhamCol1}} & \\textbf{${t.ockhamCol2}} \\\\
\\midrule
${ockhamRows}
\\bottomrule
\\end{tabularx}

\\vspace{1.5em}
\\section*{${t.appendixB}}
${glossaryTex}

${metadata.appendix_c ? `\\vspace{1.5em}\n${metadata.appendix_c}` : ''}
\\end{appendices}

\\end{document}`;
    }

    function setTexFormat(fmt, btnEl) {
      latTexFormat = fmt;
      document.querySelectorAll('#lat-tex-format .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      refreshLatexPreview();
    }

    function setTexViewMode(mode, btnEl, skipHash) {
      latTexViewMode = mode;
      document.querySelectorAll('#lat-tex-mode .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      document.getElementById('lat-paper-rendered').style.display = mode === 'rendered' ? 'block' : 'none';
      document.getElementById('lat-tex-preview').style.display = mode === 'source' ? 'block' : 'none';
      if (!skipHash && typeof setHashSlug === 'function') {
        setHashSlug('dinamica-latente/ensamblador-tex' + (mode === 'source' ? '/codigo' : ''));
      }
      if (mode === 'rendered') renderAssembledPaper();
    }

    function copyCurrentSlugLink(btnEl) {
      navigator.clipboard.writeText(window.location.href);
      const orig = btnEl.textContent;
      btnEl.textContent = '✓ Enlace copiado';
      setTimeout(() => btnEl.textContent = orig, 1500);
    }

    function renderAssembledPaper() {
      const el = document.getElementById('lat-paper-rendered');
      if (!el) return;
      el.classList.toggle('issra-mode', latTexFormat === 'issra');
      el.classList.toggle('preprint-mode', latTexFormat !== 'issra');

      const research = getLatentResearch();
      const isEn = latLang === 'en';
      const ui = isEn ? {
        abstractLabel: 'Abstract — ',
        keywordsLabel: 'Keywords:',
        secIntro: '1. Introduction',
        ockhamTitle: "Coarse-Grained Principle (Ockham's Filter):",
        secResults: '4. Results',
        secDiscussion: '5. Discussion',
        secConclusions: '6. Conclusions',
        secRefs: 'References',
        appendixA: "Appendix A: Parsimony Audit (Ockham's Pruning Log)",
        appendixB: 'Appendix B: Conceptual and Didactic Glossary of Informational Physics',
        glossaryHint: 'Click any card to inspect its formula and jump to its mathematical derivation.',
        glossarySummary: 'Intuitive summary:',
        glossaryDetail: 'Detailed explanation:',
        tableTitle: 'Table 1.',
        tableCaption: (m, n) => `Non-parametric contrasts between anchored ($\\Pi_{\\text{obs}} > 0$) and open-loop ($\\Pi_{\\text{obs}} \\to 0$) regimes (${m}, $N=${n}$).`,
        colMetric: 'Metric / Contrast',
        colVal: 'Value',
        figLabel: n => `Figure ${n}.`,
        eqHint: n => `🔍 Click equation (${n}) for step-by-step derivation`,
        introEqHint: '🔍 Click to contrast autoregressive vs. EBM',
        ockhamCol1: 'Pruned Premature Abstraction',
        ockhamCol2: 'Empirical Substitute Observable & Justification',
        formatBadge: latTexFormat === 'issra'
          ? 'Preprint · 1 column · 12 pt · 1.5 spacing · EN'
          : 'Preprint · 2-column format (.tex) · EN'
      } : {
        abstractLabel: 'Resumen — ',
        keywordsLabel: 'Palabras clave:',
        secIntro: '1. Introducción',
        ockhamTitle: 'Principio de Grano Grueso (Filtro de Ockham):',
        secResults: '4. Resultados',
        secDiscussion: '5. Discusión',
        secConclusions: '6. Conclusiones',
        secRefs: 'Referencias',
        appendixA: 'Anexo A: Auditoría de Parsimonia (Registro de Podas de Ockham)',
        appendixB: 'Anexo B: Glosario Conceptual y Didáctico de Física Informacional',
        glossaryHint: 'Haz clic en cualquier ficha para abrir su fórmula y navegar a su deducción matemática.',
        glossarySummary: 'Resumen intuitivo:',
        glossaryDetail: 'Explicación detallada:',
        tableTitle: 'Tabla 1.',
        tableCaption: (m, n) => `Contrastes no paramétricos entre régimen anclado ($\\Pi_{\\text{obs}} > 0$) y lazo abierto ($\\Pi_{\\text{obs}} \\to 0$) (${m}, $N=${n}$).`,
        colMetric: 'Métrica / Contraste',
        colVal: 'Valor',
        figLabel: n => `Figura ${n}.`,
        eqHint: n => `🔍 Clic en la ecuación (${n}) para ver deducción paso a paso`,
        introEqHint: '🔍 Clic para contrastar autorregresivo vs. EBM',
        ockhamCol1: 'Abstracción Prematura Podada',
        ockhamCol2: 'Observable Empírico Sustituto y Justificación',
        formatBadge: latTexFormat === 'issra'
          ? 'Preprint · 1 columna · 12 pt · interlineado 1.5 · ES'
          : 'Preprint · formato 2 columnas (.tex) · ES'
      };

      const { metadata, modules, ockham_pruning_log, experiment_schema, glossary, references } = research;
      const results = latExperimentData || getDefaultExperimentData();
      const refIdx = {};
      (references || []).forEach((r, i) => { refIdx[r.key] = i + 1; });

      const fmtCites = keys => {
        const list = (keys || []).map(k => refIdx[k] || k).join(', ');
        return list ? ` <span style="color:var(--accent-text); font-weight:600;">[${list}]</span>` : '';
      };

      let eqCounter = 1;
      const renderEqBox = (eq, subId) => {
        if (!eq) return '';
        eqCounter += 1;
        const n = eqCounter;
        return `
          <div class="lat-eq-clickable" onclick="openDerivationModal('${subId}')" title="${ui.eqHint(n)}">
            <div class="lat-eq-row">
              <div class="lat-eq-math">$$${escapeHtml(eq)}$$</div>
              <span class="lat-paper-eq-num">(${n})</span>
            </div>
            <span class="lat-eq-badge">${ui.eqHint(n)}</span>
          </div>
        `;
      };

      const renderSubHtml = (sub, numLabel, tag) => {
        const bridgeHtml = sub.bridge ? `<p style="margin:4px 0 6px;">${linkGlossaryTerms(cleanLatexInline(sub.bridge))}</p>` : '';
        const childrenHtml = (sub.subsubsections || []).map((c, ci) => renderSubHtml(c, `${numLabel}.${ci + 1}`, 'h4')).join('');
        return `
          <${tag} style="${tag === 'h4' ? 'font-size:0.95rem; margin:14px 0 4px; color:var(--text-primary); font-family:sans-serif;' : ''}">${numLabel} ${cleanLatexInline(sub.title)}</${tag}>
          ${bridgeHtml}
          <p style="margin:4px 0 8px;">${linkGlossaryTerms(cleanLatexInline(sub.formal_definition))}${fmtCites(sub.cite_keys)}</p>
          ${renderEqBox(sub.equation, sub.id)}
          ${childrenHtml}
        `;
      };

      const modsHtml = (modules || []).map((mod, mIdx) => {
        const secNum = mIdx + 2;
        const leadHtml = mod.lead ? `<p style="margin:6px 0 10px;">${linkGlossaryTerms(cleanLatexInline(mod.lead))}</p>` : '';
        const subsHtml = (mod.subsections || []).map((sub, sIdx) => renderSubHtml(sub, `${secNum}.${sIdx + 1}`, 'h3')).join('');
        return `<h2>${secNum}. ${escapeHtml(mod.title)}</h2>${leadHtml}${subsHtml}`;
      }).join('');

      const discHtml = (metadata.discussion_sections || []).map((sec, dIdx) => `
        <h3>5.${dIdx + 1} ${cleanLatexInline(sec.title)}</h3>
        <p style="margin:4px 0 8px;">${linkGlossaryTerms(cleanLatexInline(sec.body))}${fmtCites(sec.cite_keys)}</p>
        ${renderEqBox(sec.equation, sec.id)}
      `).join('');

      const stats = results.estadisticos || {};
      const statRows = experiment_schema.statistical_table_keys.map(item => {
        const raw = stats[item.key];
        let valStr = '--';
        if (raw !== undefined && raw !== null) {
          const num = Number(raw);
          valStr = item.format === 'p_value' ? (num < 0.0001 ? '< 0.0001' : num.toFixed(4)) : (item.format === 'float6' ? num.toFixed(6) : num.toFixed(4));
        }
        return `<tr><td>${cleanLatexInline(item.label)}</td><td style="text-align:right;"><b>${valStr}</b></td></tr>`;
      }).join('');

      const rn = metadata.results_narrative || {};
      const fP = p => { const x = Number(p); if (Number.isNaN(x)) return '--'; if (x < 1e-6) return '&lt;10<sup>-6</sup>'; if (x < 1e-3) return x.toExponential(1); return x.toFixed(3); };
      const fCI = (v, ci) => (ci && ci.length === 2 ? `${v.toFixed(3)} [${ci[0].toFixed(3)}, ${ci[1].toFixed(3)}]` : v.toFixed(3));
      const mName = m => String(m).split('/').pop();
      const nP = results.num_pares_evaluados || 60;
      const tableBlock = (title, cap, head, rows) => rows ? `
          <div style="margin:14px 0 18px; overflow-x:auto;">
            <div style="font-size:0.86rem; color:var(--text-secondary); margin-bottom:6px;"><b>${title}</b> ${cleanLatexInline(cap)}</div>
            <table class="lat-table" style="font-size:0.83rem; margin:0;">
              <thead><tr>${head.map(h => `<th>${h}</th>`).join('')}</tr></thead>
              <tbody>${rows}</tbody>
            </table>
          </div>` : '';
      const ex = (typeof LATENT_EXTRAS !== 'undefined' && LATENT_EXTRAS) ? LATENT_EXTRAS : {};
      const cap2 = isEn
        ? `Multi-model comparison ($N=${nP}$ pairs, $\\sigma=0.5$). Effect sizes with 95% bootstrap CIs; $p$ values are Benjamini--Hochberg adjusted.`
        : `Comparativa multi-modelo ($N=${nP}$ pares, $\\sigma=0.5$). Tamaños de efecto con IC bootstrap al 95%; valores $p$ ajustados por Benjamini--Hochberg.`;
      const head2 = isEn
        ? ['Model', 'Layers ($l^*$)', 'Paired drift $p_{\\text{FDR}}$', '$r_{\\text{rb}}$ [95% CI]', '$\\Delta R_{\\text{ang}}$ [95% CI]']
        : ['Modelo', 'Capas ($l^*$)', 'Deriva pareada $p_{\\text{FDR}}$', '$r_{\\text{rb}}$ [IC 95%]', '$\\Delta R_{\\text{ang}}$ [IC 95%]'];
      const rows2 = (ex.multimodel || []).map(r => `<tr><td><code>${mName(r.modelo)}</code></td><td>${r.num_capas} (${r.l_star})</td><td>${fP(r.wilcoxon_pares_deriva_p_fdr)}</td><td>${fCI(r.rank_biserial_pares_deriva, r.rank_biserial_ci95)}</td><td>${fCI(r.ganancia_refocalizacion_neta, r.ganancia_refocalizacion_ci95)}</td></tr>`).join('');
      const cap3 = isEn
        ? 'Factual calibration: top-1 probability and exact-match accuracy (mean [95% CI]) per condition.'
        : 'Calibración factual: probabilidad top-1 y exactitud por coincidencia exacta (media [IC 95%]) por condición.';
      const head3 = isEn ? ['Model', 'Condition', 'Top-1 prob.', 'Accuracy'] : ['Modelo', 'Condición', 'Prob. top-1', 'Exactitud'];
      const cLab = isEn ? { anchored: 'Anchored', open_loop: 'Open loop', neutral_filler: 'Neutral filler' } : { anchored: 'Anclado', open_loop: 'Lazo abierto', neutral_filler: 'Relleno neutro' };
      const rows3 = Object.entries(ex.calibration || {}).flatMap(([m, v]) => ['anchored', 'open_loop', 'neutral_filler'].map(c => `<tr><td><code>${mName(m)}</code></td><td>${cLab[c]}</td><td>${fCI(v[c].prob_top1_mean, v[c].prob_top1_ci95)}</td><td>${fCI(v[c].factual_accuracy, v[c].factual_accuracy_ci95)}</td></tr>`)).join('');
      const cap4 = isEn
        ? 'Passive-identity null control at layer $L-1$: observed cosine, null cosine, and their difference (95% bootstrap CI over 120 prompts).'
        : 'Control nulo de identidad pasiva en la capa $L-1$: coseno observado, coseno nulo y su diferencia (IC bootstrap 95% sobre 120 prompts).';
      const head4 = isEn ? ['Model', '$R_{\\text{ang}}$ obs.', '$R_{\\text{null}}$', '$\\Delta_{\\text{null}}$ [95% CI]'] : ['Modelo', '$R_{\\text{ang}}$ obs.', '$R_{\\text{null}}$', '$\\Delta_{\\text{null}}$ [IC 95%]'];
      const rows4 = (ex.nullControl || []).map(r => `<tr><td><code>${mName(r.modelo)}</code></td><td>${r.cos_observado_medio.toFixed(4)}</td><td>${r.cos_nulo_pasivo_medio.toFixed(4)}</td><td>${fCI(r.brecha_observado_menos_nulo, r.brecha_ci95)}</td></tr>`).join('');

      const figBases = ['fig1_regla_de_tres', 'fig2_perturbacion_angular', 'fig3_certeza_y_exactitud'];
      const getFigBlock = (idx, defaultCap, plotId) => {
        const src = `paper_figures/${figBases[idx - 1]}_${latLang}.png`;
        return `
          <figure style="margin:14px 0 18px; padding:14px; border:1px solid var(--border-card); border-radius:8px; background:var(--bg-subtle);">
            <img src="${src}" style="width:100%; border-radius:6px; margin-bottom:8px;" onerror="this.style.display='none'; var d=document.getElementById('${plotId}'); if(d){d.style.display='block'; if(window.Plotly){Plotly.Plots.resize(d);}}">
            <div id="${plotId}" style="width:100%; height:290px; display:none;"></div>
            <figcaption style="font-size:0.86rem; color:var(--text-secondary); margin-top:8px;"><b>${ui.figLabel(idx)}</b> ${cleanLatexInline(defaultCap)}</figcaption>
          </figure>
        `;
      };

      const ockhamHtml = ockham_pruning_log.map(o => `
        <tr><td><b>${cleanLatexInline(o.premature_abstraction)}</b></td><td>${cleanLatexInline(o.empirical_observable)} ${cleanLatexInline(o.justification)}</td></tr>
      `).join('');

      const glossaryHtml = (glossary || []).map((g, i) => `
        <div onclick="openGlossaryModal('${g.id}')" style="margin-bottom:10px; padding:10px 14px; border-radius:8px; border:1px solid var(--border-card); background:var(--bg-subtle); cursor:pointer;">
          <div style="font-weight:700; color:var(--accent-text); margin-bottom:4px;">${i + 1}. ${escapeHtml(g.term)} ($${escapeHtml(g.symbol)}$)</div>
          <div style="font-size:0.88rem; margin-bottom:3px;"><b>${ui.glossarySummary}</b> ${cleanLatexInline(g.summary)}</div>
          <div style="font-size:0.86rem; color:var(--text-secondary);"><b>${ui.glossaryDetail}</b> ${cleanLatexInline(g.detailed || g.summary)}</div>
        </div>
      `).join('');

      const bibHtml = (references || []).map((r, i) => `
        <li style="margin-bottom:5px; font-size:0.86rem;">[${i + 1}] ${cleanLatexInline(r.citation)}</li>
      `).join('');

      el.innerHTML = `
        <div style="text-align:center; border-bottom:2px solid var(--border-card); padding-bottom:18px; margin-bottom:20px;">
          <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:0.1em; color:var(--accent); font-family:sans-serif; font-weight:700; margin-bottom:8px;">${ui.formatBadge}</div>
          <h1 style="font-size:1.54rem; line-height:1.28; margin:0 0 10px; font-family:sans-serif;">${escapeHtml(metadata.title)}</h1>
          <div style="font-size:0.98rem; font-weight:700;">${escapeHtml(metadata.author)}</div>
          <div style="font-size:0.86rem; color:var(--text-muted); font-style:italic;">${escapeHtml(metadata.affiliation)}</div>
        </div>
        <div style="background:var(--bg-subtle); border-left:3.5px solid var(--accent); padding:14px 18px; border-radius:8px; margin-bottom:14px; font-size:0.92rem; text-align:justify;">
          <b>${ui.abstractLabel}</b>${cleanLatexInline(metadata.abstract)}
        </div>
        <div style="font-size:0.86rem; color:var(--text-secondary); margin-bottom:20px;">
          <b>${ui.keywordsLabel}</b> ${cleanLatexInline(metadata.keywords || '')}
        </div>
        <div class="lat-paper-cols">
          <h2>${ui.secIntro}</h2>
          <p>${linkGlossaryTerms(cleanLatexInline(metadata.introduction))}</p>
          <div class="lat-eq-clickable" onclick="openDerivationModal('sub_1_4')">
            <div class="lat-eq-row">
              <div class="lat-eq-math">$$${escapeHtml(metadata.intro_equation || '')}$$</div>
              <span class="lat-paper-eq-num">(1)</span>
            </div>
            <span class="lat-eq-badge">${ui.introEqHint}</span>
          </div>
          ${metadata.intro_continuation ? `<p>${linkGlossaryTerms(cleanLatexInline(metadata.intro_continuation))}${fmtCites(metadata.intro_cite_keys || ['chen2018', 'mandt2017'])}</p>` : ''}
          <p style="font-size:0.9rem; background:var(--bg-subtle); padding:10px 14px; border-radius:8px; border-left:3px solid var(--accent);"><b>${ui.ockhamTitle}</b> ${cleanLatexInline(metadata.epistemological_rule)} ${cleanLatexInline(metadata.ockham_filter)}</p>
          ${metadata.intro_roadmap ? `<p>${linkGlossaryTerms(cleanLatexInline(metadata.intro_roadmap))}</p>` : ''}
          ${metadata.related_work ? `<p>${linkGlossaryTerms(cleanLatexInline(metadata.related_work))}</p>` : ''}
          ${modsHtml}
          <h2>${ui.secResults}</h2>
          <p>${linkGlossaryTerms(cleanLatexInline(rn.intro || ''))}</p>
          <div style="margin:14px 0 18px;">
            <div style="font-size:0.86rem; color:var(--text-secondary); margin-bottom:6px;"><b>${ui.tableTitle}</b> ${cleanLatexInline(ui.tableCaption(escapeHtml(results.modelo), results.num_pares_evaluados || 60))}</div>
            <table class="lat-table" style="font-size:0.84rem; margin:0;">
              <thead><tr><th>${ui.colMetric}</th><th style="text-align:right;">${ui.colVal}</th></tr></thead>
              <tbody>${statRows}</tbody>
            </table>
          </div>
          <p>${linkGlossaryTerms(cleanLatexInline(rn.fig1_intro || ''))}</p>
          ${getFigBlock(1, rn.fig1_caption || '', 'lat-paper-fig-1')}
          <p>${linkGlossaryTerms(cleanLatexInline(rn.fig2_intro || ''))}</p>
          ${getFigBlock(2, rn.fig2_caption || '', 'lat-paper-fig-2')}
          <p>${linkGlossaryTerms(cleanLatexInline(rn.fig3_intro || ''))}</p>
          ${getFigBlock(3, rn.fig3_caption || '', 'lat-paper-fig-3')}
          ${rn.multimodel_intro ? `<p>${linkGlossaryTerms(cleanLatexInline(rn.multimodel_intro))}</p>` : ''}
          ${tableBlock(isEn ? 'Table 2.' : 'Tabla 2.', cap2, head2, rows2)}
          ${rn.calibration_intro ? `<p>${linkGlossaryTerms(cleanLatexInline(rn.calibration_intro))}</p>` : ''}
          ${tableBlock(isEn ? 'Table 3.' : 'Tabla 3.', cap3, head3, rows3)}
          ${rn.null_intro ? `<p>${linkGlossaryTerms(cleanLatexInline(rn.null_intro))}</p>` : ''}
          ${tableBlock(isEn ? 'Table 4.' : 'Tabla 4.', cap4, head4, rows4)}
          ${rn.ablations_summary ? `<p>${linkGlossaryTerms(cleanLatexInline(rn.ablations_summary))}</p>` : ''}
          <h2>${ui.secDiscussion}</h2>
          ${metadata.discussion_lead ? `<p>${linkGlossaryTerms(cleanLatexInline(metadata.discussion_lead))}</p>` : ''}
          ${discHtml}
          <h2>${ui.secConclusions}</h2>
          <p>${linkGlossaryTerms(cleanLatexInline(metadata.conclusions))}</p>
          ${metadata.ai_disclosure ? `<h2>${isEn ? 'Author Contribution and AI Assistance Statement' : 'Declaración de Contribución y Uso de IA'}</h2><p style="font-size:0.9rem; background:var(--bg-subtle); padding:10px 14px; border-radius:8px; border-left:3px solid var(--accent);">${cleanLatexInline(metadata.ai_disclosure)}</p>` : ''}
          <h2>${ui.secRefs}</h2>
          <ul style="list-style:none; padding-left:0;">${bibHtml}</ul>
        </div>
        <div style="border-top:2px solid var(--border-card); margin-top:28px; padding-top:18px;">
          <h2>${ui.appendixA}</h2>
          <table class="lat-table" style="font-size:0.86rem;">
            <thead><tr><th>${ui.ockhamCol1}</th><th>${ui.ockhamCol2}</th></tr></thead>
            <tbody>${ockhamHtml}</tbody>
          </table>
          <h2>${ui.appendixB}</h2>
          <p class="lat-print-hide" style="font-size:0.84rem; color:var(--text-muted); margin-top:0;">${ui.glossaryHint}</p>
          ${glossaryHtml}
          ${metadata.appendix_c ? `<h2>${isEn ? 'Appendix C: Formal Verification in Lean 4 & Reproducibility' : 'Anexo C: Verificación Formal en Lean 4 y Reproducibilidad'}</h2><p style="font-size:0.88rem; line-height:1.6;">${cleanLatexInline(metadata.appendix_c.replace(/\\section\*\{[^}]+\}(\\label\{[^}]+\})?\s*/g, '').replace(/\\url\{([^}]+)\}/g, '$1'))}</p>` : ''}
        </div>
      `;
      renderLatexIn(el);
      {
        const anc = results.regimen_anclado;
        const abi = results.regimen_lazo_abierto;
        const layers = anc.deriva_langevin_media.map((_, i) => i + 1);
        const recLayers = results.capas_curva_recuperacion || anc.recuperacion_coseno_ruido.map((_, i) => i + (results.capa_inyeccion_ruido_l_star || 6));
        const lblAnc = isEn ? 'Anchored' : 'Anclado';
        const lblAbi = isEn ? 'Open-Loop' : 'Lazo Abierto';
        if (document.getElementById('lat-paper-fig-1')) {
          Plotly.react('lat-paper-fig-1', [
            { x: layers, y: anc.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: lblAnc, line: { color: '#0284C7', width: 2.2 } },
            { x: layers, y: abi.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: lblAbi, line: { color: '#E11D48', width: 2.2, dash: 'dash' } }
          ], Object.assign(getPlotlyLayout(isEn ? 'Layer l' : 'Capa l', isEn ? 'RMS Drift' : 'Deriva RMS'), { margin: { t: 14, r: 12, b: 36, l: 46 } }), { responsive: true, displayModeBar: false });
        }
        if (document.getElementById('lat-paper-fig-2')) {
          Plotly.react('lat-paper-fig-2', [
            { x: recLayers, y: anc.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: `${lblAnc} R_ang`, line: { color: '#0284C7', width: 2.2 } },
            { x: recLayers, y: abi.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: `${lblAbi} R_ang`, line: { color: '#E11D48', width: 2.2, dash: 'dash' } }
          ], Object.assign(getPlotlyLayout(isEn ? 'Layer l ≥ l*' : 'Capa l ≥ l*', 'R_ang(l)'), { margin: { t: 14, r: 12, b: 36, l: 46 } }), { responsive: true, displayModeBar: false });
        }
        if (document.getElementById('lat-paper-fig-3')) {
          Plotly.react('lat-paper-fig-3', [
            { x: [`${lblAnc} (Π_obs>0)`, `${lblAbi} (Π_obs→0)`], y: [anc.prob_top1_salida_media || 0.41, abi.prob_top1_salida_media || 0.57], type: 'bar', name: isEn ? 'Top-1 Prob.' : 'Prob. Top-1', marker: { color: ['#0284C7', '#E11D48'] } },
            { x: [`${lblAnc} (Π_obs>0)`, `${lblAbi} (Π_obs→0)`], y: [anc.entropia_logits_salida_media || 2.84, abi.entropia_logits_salida_media || 2.12], type: 'bar', name: isEn ? 'Logit Entropy' : 'Entropía Logits', marker: { color: ['#0F766E', '#D97706'] } }
          ], Object.assign(getPlotlyLayout(isEn ? 'Regime' : 'Régimen', isEn ? 'Magnitude' : 'Magnitud'), { barmode: 'group', margin: { t: 14, r: 12, b: 36, l: 46 } }), { responsive: true, displayModeBar: false });
        }
      }
    }

    function printAssembledPaper() {
      renderAssembledPaper();
      const content = document.getElementById('lat-paper-rendered').innerHTML;
      const win = window.open('', '_blank');
      win.document.write(`<!DOCTYPE html><html><head><meta charset="utf-8"><title>${escapeHtml(getLatentResearch().metadata.title)}</title><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css"><style>body{font-family:Georgia,'Times New Roman',serif;max-width:820px;margin:28px auto;padding:0 24px;line-height:1.68;color:#111;font-size:11.5pt;} h1{font-size:16pt;font-family:sans-serif;} h2{font-size:12pt;font-family:sans-serif;border-bottom:1px solid #ccc;padding-bottom:3px;margin-top:20px;} h3{font-size:10.5pt;font-family:sans-serif;color:#0369a1;} .lat-eq-badge,.lat-print-hide{display:none;} .lat-eq-clickable{border:1px solid #ddd;border-left:3px solid #0284c7;padding:10px 14px;margin:10px 0;background:#f8fafc;} .lat-eq-row{display:flex;justify-content:space-between;align-items:center;} .lat-eq-math{flex:1;text-align:center;} table{width:100%;border-collapse:collapse;font-size:9pt;} th,td{border-bottom:1px solid #ddd;padding:6px;text-align:left;}</style></head><body>${content}</body></html>`);
      win.document.close();
      setTimeout(() => win.print(), 450);
    }

    function refreshLatexPreview() {
      const tex = buildFullLatexManuscript(getLatentResearch(), latExperimentData || getDefaultExperimentData(), latManifestFigures, latTexFormat, latLang, LATENT_EXTRAS);
      document.getElementById('lat-tex-preview').value = tex;
      if (latTexViewMode === 'rendered') renderAssembledPaper();
    }

    function downloadLatexTex() {
      refreshLatexPreview();
      const tex = document.getElementById('lat-tex-preview').value;
      const blob = new Blob([tex], { type: 'application/x-tex;charset=utf-8' });
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      const prefix = latLang === 'en' ? 'manuscript_latent_dynamics' : 'manuscrito_dinamica_latente';
      const fmtTag = latTexFormat === 'issra' ? 'ISSRA' : '2col';
      a.download = `${prefix}_${fmtTag}_${latLang}.tex`;
      a.click();
    }

    function initLatentDashboard() {
      selectGraphNode('manifold');
      renderOckhamTable();
      renderGlossaryChips();
      renderTheoryModules();
      renderExperimentCharts();
      renderFiguresGallery();
      tryAutoLoadManifest();
      renderIdeCode();
      refreshLatexPreview();
      renderLatent3DVisualizer();
      requestAnimationFrame(stepLangevinSim);
    }
    """

    scripts_js = (
        scripts_js.replace("__RESEARCH_JSON__", research_js)
        .replace("__RESEARCH_EN_JSON__", research_en_js)
        .replace("__REAL_RESULTS_JSON__", real_results_js)
        .replace("__MULTIMODEL_JSON__", multimodel_js)
        .replace("__CALIBRATION_JSON__", calibration_js)
        .replace("__NULLCONTROL_JSON__", nullcontrol_js)
        .replace("__EXPERIMENT_PY_JSON__", experiment_js)
        .replace("__FIGURES_PY_JSON__", figures_py_js)
        .replace("__LATEX_TS_JSON__", latex_ts_js)
        .replace("__RESEARCH_PRETTY_JSON__", research_pretty_js)
        .replace("__SNIPPETS_JSON__", snippets_js)
    )
    return section_html, scripts_js
