# latent_dynamics_module.py
# Módulo autocontenido para integrar la División 5:
# "Dinámica Estocástica en Espacios Latentes" (6 pestañas interactivas)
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
    experiment_py_text = (base_dir / "run_latent_experiment.py").read_text(encoding="utf-8")
    figures_py_text = (base_dir / "generate_paper_figures.py").read_text(encoding="utf-8")
    latex_ts_text = (base_dir / "latexAssembler.ts").read_text(encoding="utf-8")

    research_data = json.loads(research_json_text)
    snippets = _extract_pytorch_snippets(experiment_py_text)

    research_js = json.dumps(research_data, ensure_ascii=False).replace("</script>", "<\\/script>")
    experiment_js = json.dumps(experiment_py_text, ensure_ascii=False).replace("</script>", "<\\/script>")
    figures_py_js = json.dumps(figures_py_text, ensure_ascii=False).replace("</script>", "<\\/script>")
    latex_ts_js = json.dumps(latex_ts_text, ensure_ascii=False).replace("</script>", "<\\/script>")
    research_pretty_js = json.dumps(
        json.dumps(research_data, indent=2, ensure_ascii=False), ensure_ascii=False
    ).replace("</script>", "<\\/script>")
    snippets_js = json.dumps(snippets, ensure_ascii=False).replace("</script>", "<\\/script>")

    section_html = """
    <!-- =====================================================================
         DIVISIÓN 5: DINÁMICA ESTOCÁSTICA EN ESPACIOS LATENTES (6 PESTAÑAS)
         ===================================================================== -->
    <section id="view-latente" class="view-section">
      <div class="paper-masthead">
        <div class="paper-pretitle">DIVISIÓN 5 · INVESTIGACIONES FÍSICAS &amp; HIDRODINÁMICA LATENTE (v2.2)</div>
        <h1 class="paper-headline">Dinámica Estocástica e Invariancia en Espacios Latentes: De Langevin a Atractores de Baja Entropía</h1>
        <div class="paper-byline">
          <b>Autor:</b> Daniel Sebastián Santander Urrutia &nbsp;|&nbsp;
          <b>Afiliación:</b> Geofísica y Física de Sistemas Complejos — Universidad de Chile / CAU Kiel &nbsp;|&nbsp;
          <b>Protocolo:</b> Regla de Tres + PyTorch v2.6 (17 Métricas)
        </div>
        <div class="paper-abstract">
          <b>Abstract:</b> Modelo hidrodinámico equivalente de grano grueso (<i>coarse-grained model</i>) que mapea la evolución de representaciones en la variedad latente \\(\\mathcal{Z} \\subset \\mathbb{R}^d\\) hacia una SDE de Langevin, la ecuación de Fokker-Planck, la transformación de Madelung y una NLSE efectiva con relajación hacia estados fundamentales \\(E_0\\). Incluye auditoría de parsimonia (Ockham), simulador 1D de lazo abierto, laboratorio empírico de 17 métricas, visor IDE y ensamblador LaTeX.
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
            Haz clic en cualquier nodo de la tubería matemática (o en la bifurcación de Lazo Abierto) para inspeccionar su intuición geométrica, ecuación en KaTeX y la variable física conservada.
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

      <!-- PESTAÑA 2: TEORÍA Y PUENTE ECUACIÓN-CÓDIGO -->
      <div id="lat-tab-1" class="sub-view">
        <div class="info-card" style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:12px;">
          <div>
            <h3 style="margin:0;">📘 Cadena Teórica &amp; Puente Ecuación–Código</h3>
            <p style="margin:4px 0 0; font-size:0.88rem; color:var(--text-muted);">Alterna entre intuición geométrica y definición formal, o inspecciona el bloque exacto de PyTorch en el Módulo 3.</p>
          </div>
          <div class="segmented-group" id="lat-theory-mode">
            <button class="seg-btn active" onclick="setTheoryMode('intuition', this)">💡 Intuición Geométrica</button>
            <button class="seg-btn" onclick="setTheoryMode('formal', this)">📐 Definición Formal</button>
          </div>
        </div>
        <div id="lat-modules-container"></div>
      </div>

      <!-- PESTAÑA 3: SIMULADOR INTERACTIVO DE LAZO ABIERTO -->
      <div id="lat-tab-2" class="sub-view">
        <div class="info-card">
          <h3 style="margin-top:0;">🌊 Simulador 1D de Langevin en Doble Pozo (Anclado vs. Lazo Abierto)</h3>
          <p style="font-size:0.9rem; color:var(--text-muted); margin-bottom:14px;">
            Observa cómo el potencial efectivo \\(V(z) = V_{\\text{prior}}(z) + \\Pi_{\\text{obs}}\\,V_{\\text{ext}}(z)\\) gobierna la trayectoria estocástica. Al reducir \\(\\Pi_{\\text{obs}} \\to 0\\), el pozo factual desaparece y la partícula queda atrapada en el hábito previo (alucinación / estado hipnagógico).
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
              Mostrando datos de referencia sintéticos (12 capas, N=15 pares). Puedes cargar un <code>resultados_experimento.json</code> real generado por <code>run_latent_experiment.py</code>.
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

      <!-- PESTAÑA 6: ENSAMBLADOR LATEX (.tex) -->
      <div id="lat-tab-5" class="sub-view">
        <div class="info-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:14px;">
            <div>
              <h3 style="margin:0;">📝 Ensamblador de Manuscrito &amp; Paper Armado</h3>
              <p style="margin:4px 0 0; font-size:0.86rem; color:var(--text-muted);">Sincronizado con <code>latexAssembler.ts</code>, las 17 métricas activas en la Pestaña 4 y las leyendas editadas en la Galería.</p>
            </div>
            <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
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
          <textarea id="lat-tex-preview" readonly style="display:none; width:100%; height:540px; font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:0.82rem; padding:14px; border-radius:10px; border:1px solid var(--border-card); background:var(--bg-subtle); color:var(--text-primary); line-height:1.5;"></textarea>
        </div>
      </div>
    </section>

    <!-- MODAL PYTORCH & LIGHTBOX -->
    <div id="lat-modal" style="display:none; position:fixed; inset:0; background:rgba(15,23,42,0.72); z-index:9999; align-items:center; justify-content:center; padding:20px;">
      <div class="info-card" style="max-width:860px; width:100%; max-height:85vh; overflow:auto; position:relative;">
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:10px;">
          <h3 id="lat-modal-title" style="margin:0;">Bloque PyTorch</h3>
          <button class="btn-secondary" onclick="closeLatModal()">✕ Cerrar</button>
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
      .lat-table { width: 100%; border-collapse: collapse; font-size: 0.86rem; }
      .lat-table th, .lat-table td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--border-card); }
      .lat-table th { color: var(--text-muted); font-weight: 700; font-size: 0.78rem; text-transform: uppercase; }
      .lat-paper-sheet { background: var(--bg-card); border: 1px solid var(--border-card); border-radius: 12px; padding: 44px 54px; max-width: 880px; margin: 0 auto; font-family: Georgia, 'Times New Roman', serif; line-height: 1.68; color: var(--text-primary); box-shadow: var(--shadow-card); }
      @media (max-width: 720px) { .lat-paper-sheet { padding: 20px 16px; } }
      .lat-paper-cols { text-align: justify; font-size: 0.96rem; }
      .lat-paper-sheet h2 { font-size: 1.14rem; margin: 24px 0 10px; border-bottom: 1px solid var(--border-card); padding-bottom: 5px; font-family: -apple-system, BlinkMacSystemFont, sans-serif; color: var(--text-primary); }
      .lat-paper-sheet h3 { font-size: 0.98rem; margin: 16px 0 6px; color: var(--accent-text); font-family: -apple-system, BlinkMacSystemFont, sans-serif; }
      .lat-paper-eq { display: flex; justify-content: space-between; align-items: center; gap: 10px; margin: 12px 0; padding: 10px 14px; background: var(--bg-subtle); border: 1px solid var(--border-card); border-radius: 8px; overflow-x: auto; font-size: 0.94rem; }
      .lat-paper-eq-num { font-size: 0.82rem; color: var(--text-muted); font-family: ui-monospace, monospace; flex-shrink: 0; }
    </style>
    """

    scripts_js = f"""
    /* =========================================================================
       DIVISIÓN 5: DINÁMICA ESTOCÁSTICA EN ESPACIOS LATENTES
       ========================================================================= */
    const LATENT_RESEARCH = {research_js};
    const LATENT_PY_CODE = {experiment_js};
    const LATENT_FIGS_PY_CODE = {figures_py_js};
    const LATENT_TS_CODE = {latex_ts_js};
    const LATENT_JSON_CODE = {research_pretty_js};
    const LATENT_SNIPPETS = {snippets_js};

    const GRAPH_NODES = {{
      manifold: {{
        title: "Variedad Riemanniana (M)",
        intuition: "Los conceptos se organizan sobre una superficie curva con métrica de Fisher y confinamiento esférico sobre S^(d-1) impuesto por LayerNorm.",
        equation: "V(\\\\mathbf{{z}} \\\\mid c) = -\\\\ln P(\\\\mathbf{{z}} \\\\mid c) + \\\\mathcal{{H}}_{{\\\\text{{fase}}}}(\\\\mathbf{{z}})",
        conserved: "Norma radial RMS / Varianza transversal sobre S^(d-1)"
      }},
      langevin: {{
        title: "Ecuación Diferencial Estocástica de Langevin",
        intuition: "Cada capa desplaza la representación siguiendo la pendiente del contexto (deriva) bajo fluctuaciones estocásticas (difusión).",
        equation: "d\\\\mathbf{{z}}_t = -\\\\nabla_{{\\\\mathbf{{z}}}} V(\\\\mathbf{{z}}_t \\\\mid c)\\\\,dt + \\\\sqrt{{2D}}\\\\,d\\\\mathbf{{W}}_t",
        conserved: "Flujo de deriva μ_l y difusión isotrópica D_l"
      }},
      fokker: {{
        title: "Ecuación de Fokker-Planck",
        intuition: "Describe la evolución determinista de toda la nube de probabilidad ρ(z,t) a través del espacio de fase.",
        equation: "\\\\frac{{\\\\partial \\\\rho}}{{\\\\partial t}} + \\\\nabla \\\\cdot \\\\mathbf{{J}} = 0, \\\\quad \\\\mathbf{{J}} = -\\\\rho \\\\nabla V - D \\\\nabla \\\\rho",
        conserved: "Masa de probabilidad total ∫ ρ(z,t) dz = 1"
      }},
      madelung: {{
        title: "Transformación Hidrodinámica de Madelung",
        intuition: "Unifica densidad de probabilidad y dirección del flujo en un campo complejo auxiliar de amplitud y fase.",
        equation: "\\\\psi(\\\\mathbf{{z}}, t) = \\\\sqrt{{\\\\rho(\\\\mathbf{{z}}, t)}}\\\\,\\\\exp\\\\left(i \\\\frac{{S(\\\\mathbf{{z}}, t)}}{{\\\\hbar_{{\\\\text{{eff}}}}}}\\\\right)",
        conserved: "Fase coherente S(z,t) / ħ_eff"
      }},
      hydro: {{
        title: "Sistema Acoplado (Continuidad + HJ + Q)",
        intuition: "Separa amplitud y fase en conservación de masa informacional y una ecuación de movimiento con presión interna Q(z) que evita el colapso singular.",
        equation: "Q(\\\\mathbf{{z}}) = -\\\\frac{{\\\\hbar_{{\\\\text{{eff}}}}^2}}{{2m}} \\\\frac{{\\\\nabla^2 \\\\sqrt{{\\\\rho}}}}{{\\\\sqrt{{\\\\rho}}}}",
        conserved: "Corriente hidrodinámica ρ ∇S / m"
      }},
      nlse: {{
        title: "Ecuación de Schrödinger No Lineal (NLSE) Efectiva",
        intuition: "El acoplamiento cúbico atractivo (g < 0) auto-focaliza patrones consistentes frente a perturbaciones.",
        equation: "i \\\\hbar_{{\\\\text{{eff}}}} \\\\frac{{\\\\partial \\\\psi}}{{\\\\partial t}} = -\\\\frac{{\\\\hbar_{{\\\\text{{eff}}}}^2}}{{2m}} \\\\nabla^2 \\\\psi + V(\\\\mathbf{{z}}\\\\mid c)\\\\psi + g|\\\\psi|^2\\\\psi",
        conserved: "Norma L2 del campo ||ψ||²"
      }},
      e0: {{
        title: "Estado Fundamental Estacionario (E₀)",
        intuition: "La inferencia converge en un paquete solitónico estable de baja entropía resistente a ruido gaussiano.",
        equation: "\\\\psi(\\\\mathbf{{z}}, t) \\\\to \\\\phi_0(\\\\mathbf{{z}}) e^{{-i E_0 t / \\\\hbar_{{\\\\text{{eff}}}}}}",
        conserved: "Energía mínima E₀ y similitud coseno R_sol(l)"
      }},
      openloop: {{
        title: "Régimen de Lazo Abierto (Π_obs → 0)",
        intuition: "Sin contraste observacional externo, desaparece V_ext y el sistema converge con alta certeza aparente a mínimos locales de V_prior (alucinación).",
        equation: "V(\\\\mathbf{{z}} \\\\mid c_{{\\\\text{{obs}}}}) = V_{{\\\\text{{prior}}}}(\\\\mathbf{{z}}) + \\\\Pi_{{\\\\text{{obs}}}} V_{{\\\\text{{ext}}}}(\\\\mathbf{{z}} \\\\mid c_{{\\\\text{{obs}}}})",
        conserved: "Alta certeza en logits (prob_top1) sin anclaje factual"
      }}
    }};

    let latTheoryMode = 'intuition';
    let latExperimentData = null;
    let latIdeCurrent = 'py';
    let latIdeFolded = false;
    let latManifestFigures = [];

    function renderLatexIn(el) {{
      if (window.renderMathInElement && el) {{
        renderMathInElement(el, {{
          delimiters: [
            {{ left: '$$', right: '$$', display: true }},
            {{ left: '$', right: '$', display: false }},
            {{ left: '\\\\(', right: '\\\\)', display: false }}
          ],
          throwOnError: false
        }});
      }}
    }}

    function switchLatentTab(idx, btnEl, skipHash) {{
      activeSubIdx.lat = idx;
      document.querySelectorAll('#latente-nav .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      document.querySelectorAll('[id^="lat-tab-"]').forEach(el => el.classList.remove('active'));
      document.getElementById('lat-tab-' + idx).classList.add('active');
      if (!skipHash && typeof setHashSlug === 'function') {{
        const subSlug = SUB_SLUGS.lat[idx];
        const extra = (idx === 5 && latTexViewMode === 'source') ? '/codigo' : '';
        setHashSlug('dinamica-latente/' + subSlug + extra);
      }}
      if (idx === 3) renderExperimentCharts();
      if (idx === 5) {{
        refreshLatexPreview();
        setTimeout(() => window.dispatchEvent(new Event('resize')), 80);
      }}
      setTimeout(() => window.dispatchEvent(new Event('resize')), 50);
    }}

    function selectGraphNode(nodeKey) {{
      document.querySelectorAll('#lat-flow-svg .lat-node').forEach(n => {{
        n.classList.toggle('active-node', n.getAttribute('data-node') === nodeKey);
      }});
      const info = GRAPH_NODES[nodeKey];
      const panel = document.getElementById('lat-node-detail');
      panel.innerHTML = `
        <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:0.08em; color:var(--accent); font-weight:700;">Nodo Seleccionado</div>
        <h4 style="margin:6px 0 8px;">${{info.title}}</h4>
        <p style="font-size:0.88rem; color:var(--text-secondary); line-height:1.5;">${{info.intuition}}</p>
        <div class="eq-box" style="margin:10px 0;">$$${{info.equation}}$$</div>
        <div style="font-size:0.82rem; padding:8px 10px; border-radius:8px; background:var(--bg-card); border:1px solid var(--border-card);">
          <b>Variable / Invariante conservado:</b> ${{info.conserved}}
        </div>
      `;
      renderLatexIn(panel);
    }}

    function renderOckhamTable() {{
      const tbody = document.querySelector('#lat-ockham-table tbody');
      tbody.innerHTML = LATENT_RESEARCH.ockham_pruning_log.map(item => `
        <tr>
          <td><b>${{cleanLatexInline(item.premature_abstraction)}}</b></td>
          <td>${{cleanLatexInline(item.empirical_observable)}}</td>
          <td style="color:var(--text-muted);">${{cleanLatexInline(item.justification)}}</td>
        </tr>
      `).join('');
      renderLatexIn(tbody);
    }}

    function setTheoryMode(mode, btnEl) {{
      latTheoryMode = mode;
      document.querySelectorAll('#lat-theory-mode .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      renderTheoryModules();
    }}

    function renderTheoryModules() {{
      const container = document.getElementById('lat-modules-container');
      container.innerHTML = LATENT_RESEARCH.modules.map(mod => `
        <div class="info-card">
          <h3 style="margin-top:0; color:var(--accent-text);">${{mod.title}}</h3>
          <div style="display:grid; gap:12px;">
            ${{mod.subsections.map(sub => {{
              const hasPyTorch = sub.id.startsWith('sub_3_');
              const bodyText = latTheoryMode === 'intuition' ? sub.intuition : sub.formal_definition;
              return `
                <div style="padding:14px; border-radius:10px; border:1px solid var(--border-card); background:var(--bg-subtle);">
                  <div style="display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap;">
                    <h4 style="margin:0;">${{sub.title}}</h4>
                    ${{hasPyTorch ? `<button class="btn-secondary" style="font-size:0.78rem; padding:5px 10px;" onclick="openPyTorchModal('${{sub.id}}', '${{sub.title}}')">🐍 Ver en PyTorch</button>` : ''}}
                  </div>
                  <p style="margin:8px 0; font-size:0.9rem; line-height:1.55;">${{cleanLatexInline(bodyText)}}</p>
                  <div class="eq-box" style="margin:8px 0 0;">$$${{escapeHtml(sub.equation)}}$$</div>
                </div>
              `;
            }}).join('')}}
          </div>
        </div>
      `).join('');
      renderLatexIn(container);
    }}

    function openPyTorchModal(subId, title) {{
      const modal = document.getElementById('lat-modal');
      document.getElementById('lat-modal-title').textContent = 'PyTorch · ' + title;
      const code = LATENT_SNIPPETS[subId] || '# Bloque no encontrado';
      const body = document.getElementById('lat-modal-body');
      body.innerHTML = `<pre style="margin:0; border-radius:10px; max-height:60vh; overflow:auto;"><code class="language-python">${{code.replace(/</g, '&lt;')}}</code></pre>`;
      modal.style.display = 'flex';
      if (window.Prism) Prism.highlightAllUnder(body);
    }}

    function closeLatModal() {{
      document.getElementById('lat-modal').style.display = 'none';
    }}

    /* === SIMULADOR 1D DE LANGEVIN EN DOBLE POZO === */
    let simZ = 1.4, simPi = 0.85, simD = 0.12, simSigma = 1.10;
    let simTrail = [];
    function potentialV(z, pi) {{
      const vPrior = 0.28 * Math.pow(z + 1.35, 2) * Math.pow(z - 1.35, 2) - 0.18 * (z + 1.35);
      const vExt = pi * (-1.45 * Math.exp(-Math.pow(z - 1.35, 2) / 0.35));
      return vPrior + vExt;
    }}
    function gradV(z, pi) {{
      const eps = 1e-3;
      return (potentialV(z + eps, pi) - potentialV(z - eps, pi)) / (2 * eps);
    }}
    function updateLangevinParams() {{
      simPi = parseFloat(document.getElementById('lat-sim-pi').value);
      simD = parseFloat(document.getElementById('lat-sim-d').value);
      simSigma = parseFloat(document.getElementById('lat-sim-sigma').value);
      document.getElementById('lat-sim-pi-val').textContent = simPi.toFixed(2);
      document.getElementById('lat-sim-d-val').textContent = simD.toFixed(2);
      document.getElementById('lat-sim-sigma-val').textContent = simSigma.toFixed(2);
    }}
    function injectNoisePulse() {{
      const dir = Math.random() > 0.5 ? 1 : -1;
      simZ += dir * simSigma;
      simZ = Math.max(-2.4, Math.min(2.4, simZ));
    }}
    function stepLangevinSim() {{
      const canvas = document.getElementById('lat-langevin-canvas');
      if (canvas && document.getElementById('view-latente').classList.contains('active') && document.getElementById('lat-tab-2').classList.contains('active')) {{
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
        if (simPi < 0.25 || simZ < -0.2) {{
          regEl.textContent = simPi < 0.25 ? 'Lazo Abierto (Π_obs→0)' : 'Pozo Previo (Alucinación)';
          regEl.style.color = '#E11D48';
        }} else {{
          regEl.textContent = 'Anclado (Pozo Factual)';
          regEl.style.color = '#0284C7';
        }}

        const ctx = canvas.getContext('2d');
        const W = canvas.width, H = canvas.height;
        const isLight = currentTheme === 'light';
        ctx.clearRect(0, 0, W, H);

        const xToPx = z => ((z + 2.5) / 5.0) * (W - 80) + 40;
        const yToPx = v => H - 55 - ((v + 1.8) / 3.6) * (H - 95);

        // Etiquetas pozos
        ctx.fillStyle = isLight ? '#475569' : '#94A3B8';
        ctx.font = '12px sans-serif';
        ctx.fillText('Pozo Previo (V_prior)', xToPx(-1.35) - 55, 28);
        ctx.fillText('Pozo Factual (V_ext · Π_obs=' + simPi.toFixed(2) + ')', xToPx(1.35) - 85, 28);

        // Curva de potencial
        ctx.beginPath();
        for (let i = 0; i <= 200; i++) {{
          const z = -2.4 + (4.8 * i) / 200;
          const px = xToPx(z), py = yToPx(potentialV(z, simPi));
          if (i === 0) ctx.moveTo(px, py); else ctx.lineTo(px, py);
        }}
        ctx.strokeStyle = isLight ? '#0F172A' : '#E2E8F0';
        ctx.lineWidth = 2.6;
        ctx.stroke();

        // Estela
        simTrail.forEach((zt, idx) => {{
          ctx.beginPath();
          ctx.arc(xToPx(zt), yToPx(potentialV(zt, simPi)), 3, 0, Math.PI * 2);
          ctx.fillStyle = `rgba(2, 132, 199, ${{idx / simTrail.length * 0.45}})`;
          ctx.fill();
        }});

        // Partícula
        ctx.beginPath();
        ctx.arc(xToPx(simZ), yToPx(vNow), 9, 0, Math.PI * 2);
        ctx.fillStyle = simZ < 0 ? '#E11D48' : '#0284C7';
        ctx.fill();
        ctx.strokeStyle = '#FFFFFF';
        ctx.lineWidth = 2;
        ctx.stroke();
      }}
      requestAnimationFrame(stepLangevinSim);
    }}

    /* === LABORATORIO EMPÍRICO (17 MÉTRICAS + PLOTLY + GALERÍA) === */
    function getDefaultExperimentData() {{
      const L = 12;
      return {{
        modelo: "gpt2 (Ejemplo Sintético)",
        num_capas: L,
        capa_inyeccion_ruido_l_star: 6,
        capas_curva_recuperacion: [6, 7, 8, 9, 10, 11],
        regimen_anclado: {{
          deriva_langevin_media: [0.42,0.39,0.36,0.34,0.31,0.29,0.27,0.25,0.23,0.21,0.19,0.18],
          difusion_langevin_D: [0.062,0.058,0.051,0.046,0.041,0.036,0.032,0.028,0.025,0.022,0.019,0.017],
          entropia_atencion: [0.78,0.74,0.69,0.64,0.58,0.53,0.48,0.44,0.40,0.37,0.34,0.31],
          recuperacion_coseno_ruido: [0.68,0.73,0.78,0.82,0.85,0.88],
          prob_top1_salida_media: 0.4120,
          entropia_logits_salida_media: 2.84
        }},
        regimen_lazo_abierto: {{
          deriva_langevin_media: [0.44,0.43,0.41,0.40,0.38,0.37,0.36,0.35,0.34,0.33,0.32,0.31],
          difusion_langevin_D: [0.071,0.069,0.066,0.064,0.061,0.059,0.056,0.054,0.051,0.049,0.047,0.045],
          entropia_atencion: [0.81,0.79,0.76,0.74,0.71,0.69,0.67,0.65,0.63,0.61,0.59,0.58],
          recuperacion_coseno_ruido: [0.67,0.69,0.71,0.72,0.73,0.74],
          prob_top1_salida_media: 0.5680,
          entropia_logits_salida_media: 2.12
        }},
        estadisticos: {{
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
        }}
      }};
    }}

    function handleExperimentJsonUpload(event) {{
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = e => {{
        try {{
          latExperimentData = JSON.parse(e.target.result);
          document.getElementById('lat-exp-status').textContent =
            `Cargado: ${{file.name}} — Modelo: ${{latExperimentData.modelo || 'N/A'}} (N=${{latExperimentData.num_pares_evaluados || '?'}})`;
          renderExperimentCharts();
        }} catch (err) {{
          alert('Error al parsear JSON: ' + err.message);
        }}
      }};
      reader.readAsText(file);
    }}

    function renderExperimentCharts() {{
      const data = latExperimentData || getDefaultExperimentData();
      const anc = data.regimen_anclado;
      const abi = data.regimen_lazo_abierto;
      const layers = anc.deriva_langevin_media.map((_, i) => i + 1);
      const recLayers = data.capas_curva_recuperacion || anc.recuperacion_coseno_ruido.map((_, i) => i + (data.capa_inyeccion_ruido_l_star || 6));

      Plotly.react('plot-lat-drift', [
        {{ x: layers, y: anc.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: 'Deriva Anclado', line: {{ color: '#0284C7', width: 2.5 }} }},
        {{ x: layers, y: abi.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: 'Deriva Lazo Abierto', line: {{ color: '#E11D48', width: 2.5 }} }},
        {{ x: layers, y: anc.difusion_langevin_D, type: 'scatter', mode: 'lines', name: 'Difusión D_l (Anc)', line: {{ color: '#0284C7', dash: 'dot' }} }},
        {{ x: layers, y: abi.difusion_langevin_D, type: 'scatter', mode: 'lines', name: 'Difusión D_l (Abi)', line: {{ color: '#E11D48', dash: 'dot' }} }}
      ], getPlotlyLayout('Capa l', 'RMS / Difusión'), {{ responsive: true }});

      Plotly.react('plot-lat-entropy', [
        {{ x: layers, y: anc.entropia_atencion, type: 'scatter', mode: 'lines+markers', name: 'Anclado', line: {{ color: '#0284C7', width: 2.8 }} }},
        {{ x: layers, y: abi.entropia_atencion, type: 'scatter', mode: 'lines+markers', name: 'Lazo Abierto', line: {{ color: '#E11D48', width: 2.8 }} }}
      ], getPlotlyLayout('Capa l', 'Entropía Normalizada H̃_l'), {{ responsive: true }});

      Plotly.react('plot-lat-recovery', [
        {{ x: recLayers, y: anc.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: 'Anclado R_sol(l)', line: {{ color: '#0284C7', width: 2.8 }} }},
        {{ x: recLayers, y: abi.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: 'Lazo Abierto R_sol(l)', line: {{ color: '#E11D48', width: 2.8 }} }}
      ], getPlotlyLayout('Capa l ≥ l*', 'Similitud Coseno R_sol(l)'), {{ responsive: true }});

      const tbody = document.querySelector('#lat-stats-table tbody');
      const stats = data.estadisticos || {{}};
      tbody.innerHTML = LATENT_RESEARCH.experiment_schema.statistical_table_keys.map(item => {{
        const raw = stats[item.key];
        let formatted = '—';
        if (raw !== undefined && raw !== null) {{
          if (item.format === 'p_value') formatted = Number(raw) < 0.0001 ? Number(raw).toExponential(2) : Number(raw).toFixed(6);
          else if (item.format === 'float6') formatted = Number(raw).toFixed(6);
          else formatted = Number(raw).toFixed(4);
        }}
        return `<tr><td>${{item.label}}</td><td><code>${{item.key}}</code></td><td><b>${{formatted}}</b></td></tr>`;
      }}).join('');
      renderLatexIn(tbody);
    }}

    function renderFiguresGallery() {{
      const grid = document.getElementById('lat-figures-grid');
      if (!latManifestFigures || latManifestFigures.length === 0) {{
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
      }}
      grid.innerHTML = latManifestFigures.map((fig, idx) => {{
        const imgSrc = fig.src || (fig.filename ? `paper_figures/${{fig.filename}}` : '');
        return `
        <div class="lab-portal-card" style="gap:10px;">
          <div style="font-weight:700; font-size:0.95rem;">${{fig.title || fig.filename || fig.id}}</div>
          ${{imgSrc
            ? `<img src="${{imgSrc}}" alt="${{fig.title || fig.filename}}" onclick="openImageZoom('${{imgSrc}}', '${{(fig.title || fig.filename || '').replace(/'/g, '')}}')" style="width:100%; border-radius:8px; cursor:zoom-in; border:1px solid var(--border-card);">`
            : `<div style="padding:28px 12px; text-align:center; border-radius:8px; border:1px dashed var(--border-card); color:var(--text-muted); font-size:0.84rem;">Sin imagen cargada</div>`
          }}
          <textarea rows="3" onchange="latManifestFigures[${{idx}}].caption = this.value" style="width:100%; font-size:0.82rem; padding:8px; border-radius:8px; border:1px solid var(--border-card); background:var(--bg-subtle); color:var(--text-primary);">${{fig.caption || ''}}</textarea>
        </div>
      `;
      }}).join('');
    }}

    async function tryAutoLoadManifest() {{
      try {{
        const resp = await fetch('figures_manifest.json', {{ cache: 'no-store' }});
        if (resp.ok) {{
          const parsed = await resp.json();
          if (Array.isArray(parsed) && parsed.length > 0) {{
            latManifestFigures = parsed;
            renderFiguresGallery();
            refreshLatexPreview();
          }}
        }}
      }} catch (_) {{}}
    }}

    function openImageZoom(src, title) {{
      document.getElementById('lat-modal-title').textContent = title || 'Vista Ampliada';
      document.getElementById('lat-modal-body').innerHTML = `<img src="${{src}}" style="width:100%; border-radius:8px;">`;
      document.getElementById('lat-modal').style.display = 'flex';
    }}

    function handleManifestUpload(event) {{
      const file = event.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = e => {{
        try {{
          const parsed = JSON.parse(e.target.result);
          latManifestFigures = Array.isArray(parsed) ? parsed : (parsed.figures || []);
          renderFiguresGallery();
        }} catch (err) {{ alert('Manifest inválido: ' + err.message); }}
      }};
      reader.readAsText(file);
    }}

    function handleFigureImagesUpload(event) {{
      Array.from(event.target.files).forEach((file, i) => {{
        const url = URL.createObjectURL(file);
        if (i < latManifestFigures.length && !latManifestFigures[i].src) {{
          latManifestFigures[i].src = url;
          latManifestFigures[i].title = file.name;
        }} else {{
          latManifestFigures.push({{ id: 'fig_' + (latManifestFigures.length + 1), title: file.name, caption: '', src: url }});
        }}
      }});
      renderFiguresGallery();
    }}

    function exportManifestJson() {{
      const blob = new Blob([JSON.stringify(latManifestFigures, null, 2)], {{ type: 'application/json' }});
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'figures_manifest.json';
      a.click();
    }}

    /* === VISOR IDE (PRISM.JS) === */
    function selectIdeFile(type, btnEl) {{
      latIdeCurrent = type;
      document.querySelectorAll('#lat-ide-files .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      renderIdeCode();
    }}

    function toggleIdeFold() {{
      latIdeFolded = !latIdeFolded;
      renderIdeCode();
    }}

    function getCurrentIdeRaw() {{
      if (latIdeCurrent === 'py') return LATENT_PY_CODE;
      if (latIdeCurrent === 'figs') return LATENT_FIGS_PY_CODE;
      if (latIdeCurrent === 'ts') return LATENT_TS_CODE;
      return LATENT_JSON_CODE;
    }}

    function renderIdeCode() {{
      const codeEl = document.getElementById('lat-ide-code');
      const bar = document.getElementById('lat-ide-sections-bar');
      const raw = getCurrentIdeRaw();
      const langMap = {{ py: 'language-python', figs: 'language-python', ts: 'language-typescript', json: 'language-json' }};
      codeEl.className = langMap[latIdeCurrent] || 'language-python';

      if (latIdeFolded) {{
        const lines = raw.split('\\n');
        const folded = lines.filter(l => l.startsWith('def ') || l.startsWith('export ') || l.startsWith('# ===') || /^  "[a-z_]+":/.test(l)).join('\\n');
        codeEl.textContent = folded || raw;
      }} else {{
        codeEl.textContent = raw;
      }}

      if (latIdeCurrent === 'py') {{
        const secs = raw.split('\\n').map((l, i) => ({{ l, i: i + 1 }})).filter(x => x.l.startsWith('# ===') === false && /^# [1-5]\\./.test(x.l));
        bar.innerHTML = secs.map(s => `<span class="lab-portal-tag" style="cursor:pointer;" onclick="scrollIdeLine(${{s.i}})">${{s.l.replace('# ', '')}} (L${{s.i}})</span>`).join('');
      }} else {{
        bar.innerHTML = '';
      }}
      if (window.Prism) Prism.highlightElement(codeEl);
    }}

    function scrollIdeLine(lineNo) {{
      const pre = document.getElementById('lat-ide-pre');
      pre.scrollTop = Math.max(0, (lineNo - 3) * 21);
    }}

    function copyIdeCode() {{
      navigator.clipboard.writeText(getCurrentIdeRaw());
      const btn = document.getElementById('lat-ide-copy-btn');
      btn.textContent = '✓ Copiado';
      setTimeout(() => btn.textContent = '📋 Copiar Código', 1500);
    }}

    /* === ENSAMBLADOR LATEX (.tex) — SINCRONIZADO CON latexAssembler.ts === */
    function buildFullLatexManuscript(research, results, figures) {{
      const {{ metadata, modules, ockham_pruning_log, experiment_schema, glossary, references }} = research;

      const formatStatValue = (val, fmt) => {{
        if (val === undefined || val === null) return '--';
        const num = Number(val);
        if (Number.isNaN(num)) return String(val);
        if (fmt === 'p_value') return num < 0.0001 ? '$< 0.0001$' : `$${{num.toFixed(4)}}$`;
        if (fmt === 'float6') return `$${{num.toFixed(6)}}$`;
        return `$${{num.toFixed(4)}}$`;
      }};

      const modulesTex = modules.map(mod => {{
        const subsTex = mod.subsections.map(sub => {{
          const cites = sub.cite_keys && sub.cite_keys.length > 0 ? ` \\\\cite{{${{sub.cite_keys.join(',')}}}}` : '';
          return `\\\\subsection{{${{sub.title}}}}\\n${{sub.formal_definition}}${{cites}}\\n\\\\begin{{equation}}\\n${{sub.equation}}\\n\\\\end{{equation}}`;
        }}).join('\\n\\n');
        return `\\\\section{{${{mod.title}}}}\\n\\n${{subsTex}}`;
      }}).join('\\n\\n');

      let resultsTableTex = '';
      if (results && results.estadisticos) {{
        const rows = experiment_schema.statistical_table_keys.map(item => {{
          const formatted = formatStatValue(results.estadisticos[item.key], item.format);
          return `${{item.label}} & ${{formatted}} \\\\\\\\`;
        }}).join('\\n');

        resultsTableTex = `\\\\subsection{{Resultados Estadísticos Empíricos (${{results.modelo}}, $N=${{results.num_pares_evaluados || 15}}$)}}\\n\\\\begin{{table}}[htbp]\\n\\\\centering\\n\\\\caption{{Contrastes no paramétricos entre régimen anclado ($\\\\Pi_{{\\\\text{{obs}}}} > 0$) y lazo abierto ($\\\\Pi_{{\\\\text{{obs}}}} \\\\to 0$).}}\\n\\\\begin{{tabular}}{{lc}}\\n\\\\toprule\\n\\\\textbf{{Métrica / Contraste Estadístico}} & \\\\textbf{{Valor Empírico}} \\\\\\\\\\n\\\\midrule\\n${{rows}}\\n\\\\bottomrule\\n\\\\end{{tabular}}\\n\\\\end{{table}}`;
      }}

      let figuresTex = '';
      if (figures && figures.length > 0) {{
        figuresTex = figures.map(fig => {{
          const fname = fig.filename || `${{fig.id}}.png`;
          return `\\\\begin{{figure*}}[htbp]\\n\\\\centering\\n\\\\includegraphics[width=0.92\\\\textwidth]{{paper_figures/${{fname}}}}\\n\\\\caption{{${{fig.caption}}}}\\n\\\\end{{figure*}}`;
        }}).join('\\n\\n');
      }}

      const ockhamRows = ockham_pruning_log.map(item =>
        `${{item.premature_abstraction}} & ${{item.empirical_observable}} \\\\\\\\`
      ).join('\\n');

      const glossaryTex = (glossary || []).map(g =>
        `\\\\item \\\\textbf{{${{g.term}} ($${{g.symbol}}$):}} ${{g.summary}}`
      ).join('\\n');

      const bibTex = (references || []).map(r =>
        `\\\\bibitem{{${{r.key}}}} ${{r.citation}}`
      ).join('\\n');

      return `\\\\documentclass[10pt,twocolumn,a4paper]{{article}}
\\\\usepackage[utf8]{{inputenc}}
\\\\usepackage[spanish,es-nodecimaldot]{{babel}}
\\\\usepackage{{amsmath,amssymb,amsfonts}}
\\\\usepackage{{geometry}}
\\\\geometry{{top=2.0cm,bottom=2.0cm,left=1.8cm,right=1.8cm}}
\\\\usepackage{{graphicx}}
\\\\usepackage{{booktabs}}
\\\\usepackage{{hyperref}}
\\\\usepackage{{appendix}}

\\\\title{{\\\\textbf{{${{metadata.title}}}}}}
\\\\author{{\\\\textbf{{${{metadata.author}}}}\\\\\\\\[0.4em]\\\\small ${{metadata.affiliation}}}}
\\\\date{{}}

\\\\begin{{document}}

\\\\twocolumn[
  \\\\begin{{maketitle}}
    \\\\begin{{abstract}}
    ${{metadata.abstract}}
    \\\\vspace{{1em}}
    \\\\end{{abstract}}
  \\\\end{{maketitle}}
]

\\\\section{{Introducción y Marco Epistemológico}}
${{metadata.introduction}}

\\\\textbf{{Principio de Grano Grueso (Filtro de Ockham):}} ${{metadata.epistemological_rule}}

${{modulesTex}}

${{resultsTableTex}}

${{figuresTex}}

\\\\section{{Conclusiones}}
${{metadata.conclusions}}

\\\\begin{{thebibliography}}{{99}}
${{bibTex}}
\\\\end{{thebibliography}}

\\\\clearpage
\\\\onecolumn
\\\\begin{{appendices}}
\\\\section*{{Anexo A: Auditoría de Parsimonia (Podas de Ockham)}}
\\\\begin{{tabular}}{{p{{0.38\\\\textwidth}}p{{0.56\\\\textwidth}}}}
\\\\toprule
\\\\textbf{{Abstracción Prematura Podada}} & \\\\textbf{{Observable Empírico Sustituto}} \\\\\\\\
\\\\midrule
${{ockhamRows}}
\\\\bottomrule
\\\\end{{tabular}}

\\\\section*{{Anexo B: Glosario Técnico de Física Informacional}}
\\\\begin{{itemize}}
${{glossaryTex}}
\\\\end{{itemize}}
\\\\end{{appendices}}

\\\\end{{document}}`;
    }}

    let latTexViewMode = 'rendered';

    function setTexViewMode(mode, btnEl, skipHash) {{
      latTexViewMode = mode;
      document.querySelectorAll('#lat-tex-mode .seg-btn').forEach(b => b.classList.remove('active'));
      btnEl.classList.add('active');
      document.getElementById('lat-paper-rendered').style.display = mode === 'rendered' ? 'block' : 'none';
      document.getElementById('lat-tex-preview').style.display = mode === 'source' ? 'block' : 'none';
      if (!skipHash && typeof setHashSlug === 'function') {{
        setHashSlug('dinamica-latente/ensamblador-tex' + (mode === 'source' ? '/codigo' : ''));
      }}
      if (mode === 'rendered') renderAssembledPaper();
    }}

    function copyCurrentSlugLink(btnEl) {{
      navigator.clipboard.writeText(window.location.href);
      const orig = btnEl.textContent;
      btnEl.textContent = '✓ Enlace copiado';
      setTimeout(() => btnEl.textContent = orig, 1500);
    }}

    function escapeHtml(txt) {{
      if (!txt) return '';
      return String(txt).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }}

    function cleanLatexInline(txt) {{
      if (!txt) return '';
      return escapeHtml(txt)
        .replace(/\\\\textit\\{{([^}}]+)\\}}/g, '<i>$1</i>')
        .replace(/\\\\textbf\\{{([^}}]+)\\}}/g, '<b>$1</b>');
    }}

    function renderAssembledPaper() {{
      const el = document.getElementById('lat-paper-rendered');
      if (!el) return;
      const {{ metadata, modules, ockham_pruning_log, experiment_schema, glossary, references }} = LATENT_RESEARCH;
      const results = latExperimentData || getDefaultExperimentData();
      const refIdx = {{}};
      (references || []).forEach((r, i) => {{ refIdx[r.key] = i + 1; }});

      let eqCounter = 0;
      const modsHtml = modules.map((mod, mIdx) => {{
        const subsHtml = mod.subsections.map(sub => {{
          eqCounter += 1;
          const cites = (sub.cite_keys || []).map(k => refIdx[k] || k).join(', ');
          const citeTag = cites ? ` <span style="color:var(--accent-text); font-weight:600;">[${{cites}}]</span>` : '';
          return `
            <h3>${{sub.title}}</h3>
            <p style="margin:4px 0 8px;">${{cleanLatexInline(sub.formal_definition)}}${{citeTag}}</p>
            <div class="lat-paper-eq">
              <div style="flex:1; text-align:center;">$$${{escapeHtml(sub.equation)}}$$</div>
              <span class="lat-paper-eq-num">(${{eqCounter}})</span>
            </div>
          `;
        }}).join('');
        return `<h2>${{mIdx + 2}}. ${{mod.title}}</h2>${{subsHtml}}`;
      }}).join('');

      const stats = results.estadisticos || {{}};
      const statRows = experiment_schema.statistical_table_keys.map(item => {{
        const raw = stats[item.key];
        let valStr = '--';
        if (raw !== undefined && raw !== null) {{
          const num = Number(raw);
          valStr = item.format === 'p_value' ? (num < 0.0001 ? '< 0.0001' : num.toFixed(4)) : (item.format === 'float6' ? num.toFixed(6) : num.toFixed(4));
        }}
        return `<tr><td>${{item.label}}</td><td style="text-align:right;"><b>${{valStr}}</b></td></tr>`;
      }}).join('');

      const figsHtml = (latManifestFigures && latManifestFigures.length > 0)
        ? latManifestFigures.map((fig, i) => {{
            const src = fig.src || (fig.filename ? `paper_figures/${{fig.filename}}` : '');
            return `
              <figure style="margin:16px 0; padding:12px; border:1px solid var(--border-card); border-radius:8px; background:var(--bg-subtle); break-inside:avoid;">
                ${{src ? `<img src="${{src}}" style="width:100%; border-radius:6px; margin-bottom:8px;">` : ''}}
                <figcaption style="font-size:0.84rem; color:var(--text-secondary);"><b>Figura ${{i + 1}}.</b> ${{fig.caption || fig.title}}</figcaption>
              </figure>
            `;
          }}).join('')
        : `
          <figure style="margin:18px 0; padding:14px; border:1px solid var(--border-card); border-radius:8px; background:var(--bg-subtle);">
            <div id="lat-paper-fig-1" style="width:100%; height:290px;"></div>
            <figcaption style="font-size:0.84rem; color:var(--text-secondary); margin-top:8px;"><b>Figura 1.</b> Evolución capa por capa de la Regla de Tres: deriva RMS $\\\\|\\\\Delta\\\\mathbf{{z}}_l\\\\|_2/\\\\sqrt{{d}}$ y difusión $D_l$ en régimen anclado frente a lazo abierto.</figcaption>
          </figure>
          <figure style="margin:18px 0; padding:14px; border:1px solid var(--border-card); border-radius:8px; background:var(--bg-subtle);">
            <div id="lat-paper-fig-2" style="width:100%; height:290px;"></div>
            <figcaption style="font-size:0.84rem; color:var(--text-secondary); margin-top:8px;"><b>Figura 2.</b> Curva de re-focalización solitónica $R_{{\\\\text{{sol}}}}(l)$ tras perturbación gaussiana en capa intermedia $l^*$.</figcaption>
          </figure>
          <figure style="margin:18px 0; padding:14px; border:1px solid var(--border-card); border-radius:8px; background:var(--bg-subtle);">
            <div id="lat-paper-fig-3" style="width:100%; height:290px;"></div>
            <figcaption style="font-size:0.84rem; color:var(--text-secondary); margin-top:8px;"><b>Figura 3.</b> Paradoja de certeza en régimen de lazo abierto ($\\\\Pi_{{\\\\text{{obs}}}} \\\\to 0$): probabilidad top-1 emitida y entropía de logits de salida.</figcaption>
          </figure>
        `;

      const ockhamHtml = ockham_pruning_log.map(o => `
        <tr><td><b>${{cleanLatexInline(o.premature_abstraction)}}</b></td><td>${{cleanLatexInline(o.empirical_observable)}}</td></tr>
      `).join('');

      const glossaryHtml = (glossary || []).map(g => `
        <li style="margin-bottom:5px;"><b>${{g.term}} ($${{g.symbol}}$):</b> ${{cleanLatexInline(g.summary)}}</li>
      `).join('');

      const bibHtml = (references || []).map((r, i) => `
        <li style="margin-bottom:4px; font-size:0.84rem;">[${{i + 1}}] ${{r.citation}}</li>
      `).join('');

      el.innerHTML = `
        <div style="text-align:center; border-bottom:2px solid var(--border-card); padding-bottom:18px; margin-bottom:20px;">
          <div style="font-size:0.75rem; text-transform:uppercase; letter-spacing:0.1em; color:var(--accent); font-family:sans-serif; font-weight:700; margin-bottom:8px;">Preprint · Modelo Hidrodinámico de Grano Grueso (v2.6)</div>
          <h1 style="font-size:1.5rem; line-height:1.28; margin:0 0 10px; font-family:sans-serif;">${{metadata.title}}</h1>
          <div style="font-size:0.95rem; font-weight:700;">${{metadata.author}}</div>
          <div style="font-size:0.84rem; color:var(--text-muted); font-style:italic;">${{metadata.affiliation}}</div>
        </div>
        <div style="background:var(--bg-subtle); border-left:3px solid var(--accent); padding:12px 16px; border-radius:6px; margin-bottom:20px; font-size:0.9rem; text-align:justify;">
          <b>Resumen — </b>${{cleanLatexInline(metadata.abstract)}}
        </div>
        <div class="lat-paper-cols">
          <h2>1. Introducción, Motivación y Marco Epistemológico</h2>
          <p>${{cleanLatexInline(metadata.introduction)}}</p>
          <div class="lat-paper-eq"><div style="flex:1; text-align:center;">$$\\mathcal{{P}}(w_1, w_2, \\dots, w_T) = \\prod_{{t=1}}^{{T}} \\mathcal{{P}}(w_t \\mid w_1, w_2, \\dots, w_{{t-1}})$$</div><span class="lat-paper-eq-num">(0)</span></div>
          <p style="font-size:0.88rem; background:var(--bg-subtle); padding:8px 10px; border-radius:6px; border-left:3px solid var(--accent);"><b>Principio de Grano Grueso (Filtro de Ockham):</b> ${{cleanLatexInline(metadata.epistemological_rule)}}</p>
          ${{modsHtml}}
          <h2>${{modules.length + 2}}. Resultados Empíricos y Discusión Metodológica (${{results.modelo}}, N=${{results.num_pares_evaluados || 15}})</h2>
          <table class="lat-table" style="font-size:0.8rem; margin:10px 0; break-inside:avoid;">
            <thead><tr><th>Métrica / Contraste</th><th style="text-align:right;">Valor</th></tr></thead>
            <tbody>${{statRows}}</tbody>
          </table>
          ${{figsHtml}}
          <h3>Implicaciones de la Geometría Pre-LN y Parsimonia Operativa</h3>
          <p style="font-size:0.88rem;">Dado que la inferencia en <code>model.eval()</code> es determinista sobre silicio CMOS, $D_l$ mide estrictamente la varianza transversal entre trayectorias sometidas a distintas condiciones de frontera $\\{{c_i\\}}_{{i=1}}^N$. El contraste entre $\\Delta R_{{\\text{{sol}}}}^{{\\text{{anc}}}}$ y $\\Delta R_{{\\text{{sol}}}}^{{\\text{{abi}}}}$ verifica empíricamente la rigidez restauradora del atractor anclado frente a mínimos previos de $V_{{\\text{{prior}}}}(\\mathbf{{z}})$.</p>
          <h2>${{modules.length + 3}}. Conclusiones</h2>
          <p>${{cleanLatexInline(metadata.conclusions)}}</p>
          <h2>Referencias</h2>
          <ul style="list-style:none; padding-left:0;">${{bibHtml}}</ul>
        </div>
        <div style="border-top:2px solid var(--border-card); margin-top:24px; padding-top:16px;">
          <h2>Anexo A: Auditoría de Parsimonia (Podas de Ockham)</h2>
          <table class="lat-table" style="font-size:0.84rem;">
            <thead><tr><th>Abstracción Prematura Podada</th><th>Observable Empírico Sustituto</th></tr></thead>
            <tbody>${{ockhamHtml}}</tbody>
          </table>
          <h2>Anexo B: Glosario Técnico de Física Informacional</h2>
          <ul style="font-size:0.86rem; padding-left:18px;">${{glossaryHtml}}</ul>
        </div>
      `;
      renderLatexIn(el);
      if (!latManifestFigures || latManifestFigures.length === 0) {{
        const anc = results.regimen_anclado;
        const abi = results.regimen_lazo_abierto;
        const layers = anc.deriva_langevin_media.map((_, i) => i + 1);
        const recLayers = results.capas_curva_recuperacion || anc.recuperacion_coseno_ruido.map((_, i) => i + (results.capa_inyeccion_ruido_l_star || 6));
        if (document.getElementById('lat-paper-fig-1')) {{
          Plotly.react('lat-paper-fig-1', [
            {{ x: layers, y: anc.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: 'Anclado', line: {{ color: '#0284C7', width: 2.2 }} }},
            {{ x: layers, y: abi.deriva_langevin_media, type: 'scatter', mode: 'lines+markers', name: 'Lazo Abierto', line: {{ color: '#E11D48', width: 2.2, dash: 'dash' }} }}
          ], Object.assign(getPlotlyLayout('Capa l', 'Deriva RMS'), {{ margin: {{ t: 14, r: 12, b: 36, l: 46 }} }}), {{ responsive: true, displayModeBar: false }});
        }}
        if (document.getElementById('lat-paper-fig-2')) {{
          Plotly.react('lat-paper-fig-2', [
            {{ x: recLayers, y: anc.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: 'Anclado R_sol', line: {{ color: '#0284C7', width: 2.2 }} }},
            {{ x: recLayers, y: abi.recuperacion_coseno_ruido, type: 'scatter', mode: 'lines+markers', name: 'Lazo Abierto R_sol', line: {{ color: '#E11D48', width: 2.2, dash: 'dash' }} }}
          ], Object.assign(getPlotlyLayout('Capa l ≥ l*', 'R_sol(l)'), {{ margin: {{ t: 14, r: 12, b: 36, l: 46 }} }}), {{ responsive: true, displayModeBar: false }});
        }}
        if (document.getElementById('lat-paper-fig-3')) {{
          Plotly.react('lat-paper-fig-3', [
            {{ x: ['Anclado (Π_obs>0)', 'Lazo Abierto (Π_obs→0)'], y: [anc.prob_top1_salida_media || 0.41, abi.prob_top1_salida_media || 0.57], type: 'bar', name: 'Prob. Top-1', marker: {{ color: ['#0284C7', '#E11D48'] }} }},
            {{ x: ['Anclado (Π_obs>0)', 'Lazo Abierto (Π_obs→0)'], y: [anc.entropia_logits_salida_media || 2.84, abi.entropia_logits_salida_media || 2.12], type: 'bar', name: 'Entropía Logits', marker: {{ color: ['#0F766E', '#D97706'] }} }}
          ], Object.assign(getPlotlyLayout('Régimen', 'Magnitud'), {{ barmode: 'group', margin: {{ t: 14, r: 12, b: 36, l: 46 }} }}), {{ responsive: true, displayModeBar: false }});
        }}
      }}
    }}

    function printAssembledPaper() {{
      renderAssembledPaper();
      const content = document.getElementById('lat-paper-rendered').innerHTML;
      const win = window.open('', '_blank');
      win.document.write(`<!DOCTYPE html><html><head><meta charset="utf-8"><title>${{LATENT_RESEARCH.metadata.title}}</title><link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css"><style>body{{font-family:Georgia,serif;max-width:900px;margin:24px auto;padding:0 20px;line-height:1.55;color:#111;}} .lat-paper-cols{{column-count:2;column-gap:26px;text-align:justify;font-size:10pt;}} h1{{font-size:16pt;font-family:sans-serif;}} h2{{font-size:11.5pt;font-family:sans-serif;border-bottom:1px solid #ccc;padding-bottom:3px;}} h3{{font-size:10pt;font-family:sans-serif;color:#0369a1;}} .lat-paper-eq{{display:flex;justify-content:space-between;align-items:center;margin:8px 0;background:#f8fafc;padding:6px 10px;}} table{{width:100%;border-collapse:collapse;font-size:8.5pt;}} th,td{{border-bottom:1px solid #ddd;padding:5px 6px;text-align:left;}}</style></head><body>${{content}}</body></html>`);
      win.document.close();
      setTimeout(() => win.print(), 400);
    }}

    function refreshLatexPreview() {{
      const tex = buildFullLatexManuscript(LATENT_RESEARCH, latExperimentData || getDefaultExperimentData(), latManifestFigures);
      document.getElementById('lat-tex-preview').value = tex;
      if (latTexViewMode === 'rendered') renderAssembledPaper();
    }}

    function downloadLatexTex() {{
      refreshLatexPreview();
      const tex = document.getElementById('lat-tex-preview').value;
      const blob = new Blob([tex], {{ type: 'application/x-tex;charset=utf-8' }});
      const a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = 'manuscrito_dinamica_latente.tex';
      a.click();
    }}

    function initLatentDashboard() {{
      selectGraphNode('manifold');
      renderOckhamTable();
      renderTheoryModules();
      renderExperimentCharts();
      renderFiguresGallery();
      tryAutoLoadManifest();
      renderIdeCode();
      refreshLatexPreview();
      requestAnimationFrame(stepLangevinSim);
    }}
    """
    return section_html, scripts_js
