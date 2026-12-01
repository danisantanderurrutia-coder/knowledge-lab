# statistics_methods_module.py
# Módulo autocontenido para integrar la División 6:
# "Estadística & Métodos: Atlas Visual en R, Errores, Muestreo/Gap-Filling y Variedades Multidimensionales"
# dentro de build_static_pages.py -> index.html (Knowledge Lab).


def get_statistics_methods_assets() -> tuple[str, str]:
    """Retorna (section_html, scripts_js) listos para inyectar en build_static_pages.py."""

    section_html = r"""
    <!-- =====================================================================
         DIVISIÓN 6: ESTADÍSTICA & MÉTODOS (KNOWLEDGE LAB)
         ===================================================================== -->
    <section id="view-estadistica" class="view-section">
      <div class="paper-masthead">
        <div class="paper-pretitle">DIVISIÓN 6 · ESTADÍSTICA VISUAL, TEORÍA DEL ERROR, MUESTREO &amp; GEOMETRÍA DE DATOS</div>
        <h1 class="paper-headline">Estadística &amp; Métodos: Atlas Visual en R, Incertidumbre, Gap-Filling y Variedades Multidimensionales</h1>
        <div class="paper-byline">
          <b>Enfoque:</b> Aprendizaje Visual e Intuitivo &nbsp;|&nbsp;
          <b>Ecosistema R &amp; GitHub:</b> <code>ggplot2</code>, <code>ggdist</code>, <code>naniar</code>, <code>mice</code> &nbsp;|&nbsp;
          <b>Puente:</b> Conecta con <i>Física Fundamental</i> y <i>Dinámica Latente</i>
        </div>
        <div class="paper-abstract">
          <b>Propósito del Módulo:</b> Reunir en un solo lugar figuras estadísticas reproducibles en <b>R</b> (con enlaces directos a repositorios y galerías en GitHub), simuladores interactivos para entender <b>errores e incertidumbre</b> sin engañarse con promedios, laboratorio de <b>búsqueda, muestreo e imputación (gap-filling)</b>, y una introducción visual a las <b>variedades multidimensionales</b> (<i>manifold learning</i>) como puente entre geometría, estadística y espacios latentes.
        </div>
      </div>

      <!-- Navegación interna de 4 sub-secciones -->
      <div class="segmented-group" id="estadistica-nav" style="margin-bottom: 18px; flex-wrap: wrap;">
        <button class="seg-btn active" onclick="switchSub('est', 0, this)">1. Atlas en R &amp; GitHub</button>
        <button class="seg-btn" onclick="switchSub('est', 1, this)">2. Errores e Incertidumbre</button>
        <button class="seg-btn" onclick="switchSub('est', 2, this)">3. Muestreo &amp; Gap-Filling</button>
        <button class="seg-btn" onclick="switchSub('est', 3, this)">4. Variedades Multidimensionales</button>
      </div>

      <!-- =================================================================
           SUB 0: ATLAS VISUAL DE ESTADÍSTICA EN R & REPOSITORIOS GITHUB
           ================================================================= -->
      <div id="est-sub-0" class="sub-panel active">
        <div class="lab-card" style="margin-bottom: 16px;">
          <div class="lab-badge">DIRECTORIO CURADO · PÁGINAS WEB &amp; REPOSITORIOS EN GITHUB PARA R</div>
          <h3 class="lab-title">Bibliotecas Vivas de Figuras en R (con código y datos dentro)</h3>
          <p style="font-size: 13.5px; color: var(--text-secondary); margin-bottom: 12px;">
            Estos repositorios y páginas web funcionan como catálogos visuales completos: ves la figura primero, entiendes qué pregunta responde y copias el script en <code>ggplot2</code> o R base.
          </p>
          <div class="grid-2" style="gap: 12px;">
            <div class="note-box" style="margin:0;">
              <b>1. The R Graph Gallery</b> (<a href="https://r-graph-gallery.com/" target="_blank" rel="noopener">web</a> · <a href="https://github.com/holtzy/R-graph-gallery" target="_blank" rel="noopener">GitHub: holtzy/R-graph-gallery</a>)<br>
              <span style="font-size:12.5px; color:var(--text-secondary);">Cientos de gráficos clasificados por familia (distribución, correlación, ranking, evolución, mapas, redes) con código reproducible en <code>ggplot2</code>.</span>
            </div>
            <div class="note-box" style="margin:0;">
              <b>2. From Data to Viz</b> (<a href="https://www.data-to-viz.com/" target="_blank" rel="noopener">web</a> · <a href="https://github.com/holtzy/data-to-viz" target="_blank" rel="noopener">GitHub: holtzy/data-to-viz</a>)<br>
              <span style="font-size:12.5px; color:var(--text-secondary);">Árbol de decisión visual: partes del tipo de dato que tienes y te guía al gráfico correcto (y te advierte de trampas comunes).</span>
            </div>
            <div class="note-box" style="margin:0;">
              <b>3. ggplot2 Extensions Gallery</b> (<a href="https://exts.ggplot2.tidyverse.org/gallery/" target="_blank" rel="noopener">web oficial</a>)<br>
              <span style="font-size:12.5px; color:var(--text-secondary);">Más de 100 paquetes que extienden <code>ggplot2</code>: <code>ggdist</code> (incertidumbre), <code>ggridges</code> (densidades apiladas), <code>ggrepel</code>, <code>patchwork</code>.</span>
            </div>
            <div class="note-box" style="margin:0;">
              <b>4. Awesome ggplot2 &amp; #TidyTuesday</b> (<a href="https://github.com/erikgahner/awesome-ggplot2" target="_blank" rel="noopener">awesome-ggplot2</a> · <a href="https://github.com/rfordatascience/tidytuesday" target="_blank" rel="noopener">tidytuesday</a>)<br>
              <span style="font-size:12.5px; color:var(--text-secondary);">Lista curada de temas/paletas científicas y retos semanales con datasets reales y visualizaciones editoriales de código abierto.</span>
            </div>
          </div>
        </div>

        <div class="lab-card">
          <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin-bottom:14px;">
            <div>
              <div class="lab-badge">EXPLORADOR INTERACTIVO POR INTENCIÓN VISUAL</div>
              <h3 class="lab-title" style="margin-bottom:0;">¿Qué quieres evaluar en tus datos?</h3>
            </div>
            <div class="segmented-group" id="r-atlas-filter">
              <button class="seg-btn active" onclick="selectRChart('ridgeline', this)">Distribución (Ridgeline / Raincloud)</button>
              <button class="seg-btn" onclick="selectRChart('hexbin', this)">Relación Densa (2D / Contornos)</button>
              <button class="seg-btn" onclick="selectRChart('fan', this)">Evolución + Incertidumbre (Fan Plot)</button>
              <button class="seg-btn" onclick="selectRChart('heatmap', this)">Matrices &amp; Correlación</button>
            </div>
          </div>

          <div class="grid-2" style="align-items: start;">
            <div>
              <div id="plot-est-atlas" style="width:100%; height:360px;"></div>
              <div id="r-atlas-explain" class="quote-box" style="margin-top:10px; font-size:13px;"></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px;">
                <span style="font-size:12px; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Receta equivalente en R (<code>ggplot2</code>)</span>
                <button class="seg-btn" style="font-size:11px; padding:3px 10px; border:1px solid var(--border-card);" onclick="copyRCode()">Copiar código R</button>
              </div>
              <pre style="margin:0; padding:14px; border-radius:10px; background:var(--bg-track); border:1px solid var(--border-card); overflow-x:auto; font-size:12.5px; line-height:1.45; color:var(--text-primary);"><code id="r-atlas-code"></code></pre>
              <div id="r-atlas-when" class="note-box" style="margin-top:10px; font-size:12.5px;"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- =================================================================
           SUB 1: LABORATORIO DE ERRORES E INCERTIDUMBRE
           ================================================================= -->
      <div id="est-sub-1" class="sub-panel">
        <div class="grid-2" style="margin-bottom: 16px;">
          <!-- Simulador 1: Sesgo vs Varianza -->
          <div class="lab-card">
            <div class="lab-badge">SIMULADOR 1 · ERROR SISTEMÁTICO VS. ALEATORIO</div>
            <h3 class="lab-title">Sesgo (Bias) vs. Varianza: La Intuición de la Diana</h3>
            <p style="font-size:13px; color:var(--text-secondary);">
              El error total de una medición o modelo se descompone en \(\text{MSE} = \text{Sesgo}^2 + \text{Varianza} + \sigma_\epsilon^2\). Un instrumento muy preciso (baja varianza) puede estar sistemáticamente equivocado (alto sesgo).
            </p>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:10px 0;">
              <div>
                <label style="font-size:12px; font-weight:600;">Sesgo sistemático (\(\text{Bias}\)): <span id="val-bias">0.60</span></label>
                <input type="range" id="sl-bias" min="0" max="2.2" step="0.1" value="0.6" oninput="updateBiasVarPlot()" style="width:100%;">
              </div>
              <div>
                <label style="font-size:12px; font-weight:600;">Dispersión / Varianza (\(\sigma\)): <span id="val-var">0.45</span></label>
                <input type="range" id="sl-var" min="0.1" max="1.6" step="0.05" value="0.45" oninput="updateBiasVarPlot()" style="width:100%;">
              </div>
            </div>
            <div id="plot-est-biasvar" style="width:100%; height:310px;"></div>
            <div id="biasvar-metrics" class="note-box" style="margin-top:8px; font-size:12.5px;"></div>
          </div>

          <!-- Simulador 2: Por qué las barras de error engañan -->
          <div class="lab-card">
            <div class="lab-badge">SIMULADOR 2 · TRAMPA VISUAL EN PUBLICACIONES</div>
            <h3 class="lab-title">Por qué las Barras de Error Engañan (vs. Violin / Raincloud)</h3>
            <p style="font-size:13px; color:var(--text-secondary);">
              Tres conjuntos de datos con <b>exactamente la misma media y la misma desviación estándar</b> pueden tener estructuras opuestas (normal, bimodal o asimétrica con valores atípicos). En R, usa <code>ggdist::stat_halfeye()</code>.
            </p>
            <div style="margin: 10px 0;">
              <button class="seg-btn" style="border:1px solid var(--border-card); font-size:12px;" onclick="toggleErrorBarMode()">Alternar: Ver solo Barras de Error vs. Distribución Real</button>
            </div>
            <div id="plot-est-errtrap" style="width:100%; height:310px;"></div>
            <div class="quote-box" style="margin-top:8px; font-size:12.5px;">
              <b>Regla práctica:</b> Nunca publiques solo <i>media ± error estándar</i> si puedes mostrar los puntos crudos + densidad (<i>raincloud plot</i>).
            </div>
          </div>
        </div>

        <!-- Simulador 3: Error Tipo I vs Tipo II -->
        <div class="lab-card">
          <div class="lab-badge">SIMULADOR 3 · TEORÍA DE DECISIÓN ESTADÍSTICA</div>
          <h3 class="lab-title">Error Tipo I (\(\alpha\), Falso Positivo) vs. Error Tipo II (\(\beta\), Falso Negativo)</h3>
          <div class="grid-2" style="align-items:center;">
            <div>
              <p style="font-size:13px; color:var(--text-secondary);">
                Cuando decides un umbral de detección \(x_c\) entre ruido (\(H_0\)) y señal real (\(H_1\)), reducir falsos positivos (\(\alpha\)) inevitablemente aumenta los falsos negativos (\(\beta\)), salvo que separes más las distribuciones (mayor tamaño de muestra o mejor sensor).
              </p>
              <div style="margin:12px 0;">
                <label style="font-size:12.5px; font-weight:600;">Umbral de decisión \(x_c\): <span id="val-xc">1.65</span></label>
                <input type="range" id="sl-xc" min="-0.5" max="4.0" step="0.05" value="1.65" oninput="updateTypeErrorsPlot()" style="width:100%;">
              </div>
              <div style="margin:12px 0;">
                <label style="font-size:12.5px; font-weight:600;">Separación Señal-Ruido (\(\Delta\mu\)): <span id="val-dmu">2.40</span></label>
                <input type="range" id="sl-dmu" min="0.8" max="4.5" step="0.1" value="2.4" oninput="updateTypeErrorsPlot()" style="width:100%;">
              </div>
              <div id="type-err-summary" class="note-box" style="font-size:12.5px;"></div>
            </div>
            <div id="plot-est-typeerr" style="width:100%; height:310px;"></div>
          </div>
        </div>
      </div>

      <!-- =================================================================
           SUB 2: BÚSQUEDA, MUESTREO Y GAP-FILLING (IMPUTACIÓN DE DATOS)
           ================================================================= -->
      <div id="est-sub-2" class="sub-panel">
        <div class="grid-2" style="margin-bottom: 16px;">
          <!-- Muestreo 2D -->
          <div class="lab-card">
            <div class="lab-badge">BÚSQUEDA &amp; MUESTREO ESPACIAL</div>
            <h3 class="lab-title">Cómo Muestreas Determina lo que Crees que Existe</h3>
            <p style="font-size:13px; color:var(--text-secondary);">
              Compara 4 estrategias para estimar el promedio de un campo espacial oculto con \(N=36\) muestras. Observa cómo el <b>muestreo sesgado</b> (solo medir donde es fácil o donde ya hubo señal) destruye la estimación.
            </p>
            <div class="segmented-group" id="sampling-mode-group" style="margin:10px 0; flex-wrap:wrap;">
              <button class="seg-btn active" onclick="setSamplingMode('random', this)">Aleatorio Simple</button>
              <button class="seg-btn" onclick="setSamplingMode('grid', this)">Sistemático (Grilla)</button>
              <button class="seg-btn" onclick="setSamplingMode('lhs', this)">Latin Hypercube</button>
              <button class="seg-btn" onclick="setSamplingMode('biased', this)">Sesgado (Supervivencia)</button>
            </div>
            <div id="plot-est-sampling" style="width:100%; height:320px;"></div>
            <div id="sampling-stats" class="note-box" style="margin-top:8px; font-size:12.5px;"></div>
          </div>

          <!-- Gap-filling / Imputación -->
          <div class="lab-card">
            <div class="lab-badge">GAP-FILLING &amp; IMPUTACIÓN DE DATOS</div>
            <h3 class="lab-title">Rellenar Huecos sin Inventar Certeza (Incertidumbre en el Gap)</h3>
            <p style="font-size:13px; color:var(--text-secondary);">
              Un error grave al hacer <i>gap-filling</i> es rellenar un hueco con una línea recta y tratarla como dato observado. Métodos como <b>Kriging / Procesos Gaussianos</b> o <b>MICE</b> (imputación múltiple) hacen crecer la banda de incertidumbre dentro del hueco.
            </p>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:10px 0;">
              <div>
                <label style="font-size:12px; font-weight:600;">Tamaño del hueco (Gap): <span id="val-gap">26</span> pts</label>
                <input type="range" id="sl-gap" min="8" max="45" step="2" value="26" oninput="updateGapFillPlot()" style="width:100%;">
              </div>
              <div>
                <label style="font-size:12px; font-weight:600;">Método:</label>
                <select id="sel-gap-method" onchange="updateGapFillPlot()" style="width:100%; padding:5px; border-radius:6px; border:1px solid var(--border-card); background:var(--bg-card); color:var(--text-primary);">
                  <option value="gp">Proceso Gaussiano / Kriging (con banda 95%)</option>
                  <option value="linear">Interpolación Lineal (oculta incertidumbre)</option>
                  <option value="mean">Imputación por Media (sesga varianza)</option>
                </select>
              </div>
            </div>
            <div id="plot-est-gapfill" style="width:100%; height:320px;"></div>
            <div class="quote-box" style="margin-top:8px; font-size:12.5px;">
              <b>En R:</b> Diagnostica primero si la pérdida es <b>MCAR</b>, <b>MAR</b> o <b>MNAR</b> con <code>naniar::vis_miss()</code>, luego imputa con <code>mice</code> (múltiple), <code>missForest</code> o <code>DiceKriging</code>.
            </div>
          </div>
        </div>
      </div>

      <!-- =================================================================
           SUB 3: VARIEDADES MULTIDIMENSIONALES & MANIFOLD LEARNING
           ================================================================= -->
      <div id="est-sub-3" class="sub-panel">
        <div class="lab-card" style="margin-bottom: 16px;">
          <div class="lab-badge">PUENTE CONCEPTUAL · MATEMÁTICAS ↔ ESTADÍSTICA ↔ FÍSICA</div>
          <h3 class="lab-title">¿Dónde encaja la Variedad Multidimensional (Manifold)?</h3>
          <div class="grid-3" style="gap: 12px; margin-top: 10px;">
            <div class="note-box" style="margin:0;">
              <b>1. En Matemáticas (Geometría)</b><br>
              <span style="font-size:12.5px; color:var(--text-secondary);">Un espacio topológico \(\mathcal{M}\) que localmente parece plano (\(\mathbb{R}^d\)), aunque globalmente tenga curvatura o topología compleja (ej. esfera, toro).</span>
            </div>
            <div class="note-box" style="margin:0;">
              <b>2. En Estadística (Manifold Learning)</b><br>
              <span style="font-size:12.5px; color:var(--text-secondary);"><b>Hipótesis de la Variedad:</b> datos en 1000 dimensiones suelen vivir sobre una superficie de baja dimensión doblada. <b>UMAP / t-SNE / Isomap</b> buscan desdoblarla sin romper vecindades.</span>
            </div>
            <div class="note-box" style="margin:0;">
              <b>3. En Física (Dinámica Latente)</b><br>
              <span style="font-size:12.5px; color:var(--text-secondary);">Espacio-tiempo curvo, espacios de fase y la variedad latente \(\mathcal{Z} \subset \mathbb{R}^d\) que ya analizas en la <b>División 5 (Dinámica Latente)</b>.</span>
            </div>
          </div>
        </div>

        <div class="lab-card">
          <div class="lab-badge">SIMULADOR 3D → 2D · EL ROLLO SUIZO (SWISS ROLL)</div>
          <h3 class="lab-title">Proyección Lineal (PCA) vs. Desdoblamiento Geodésico de la Variedad</h3>
          <p style="font-size:13px; color:var(--text-secondary);">
            Imagina una hoja 2D enrollada en 3D. Si usas <b>PCA</b> (proyección lineal rígida), aplastas las capas unas encima de otras y mezclas colores lejanos. Si mides distancias <i>caminando sobre la variedad</i> (distancia geodésica, como en <b>Isomap / UMAP</b>), recuperas la hoja plana intacta.
          </p>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:10px 0;">
            <div>
              <label style="font-size:12.5px; font-weight:600;">Vueltas de la variedad: <span id="val-turns">1.5</span></label>
              <input type="range" id="sl-turns" min="0.8" max="2.5" step="0.1" value="1.5" oninput="updateManifoldPlots()" style="width:100%;">
            </div>
            <div>
              <label style="font-size:12.5px; font-weight:600;">Ruido transversal (\(\sigma\)): <span id="val-mnoise">0.25</span></label>
              <input type="range" id="sl-mnoise" min="0.0" max="1.2" step="0.05" value="0.25" oninput="updateManifoldPlots()" style="width:100%;">
            </div>
          </div>
          <div class="grid-2">
            <div>
              <div style="font-size:12px; font-weight:700; color:var(--text-muted); text-align:center; margin-bottom:4px;">Variedad 3D Original (Swiss Roll)</div>
              <div id="plot-est-manifold3d" style="width:100%; height:340px;"></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
                <span style="font-size:12px; font-weight:700; color:var(--text-muted);">Representación 2D:</span>
                <div class="segmented-group" id="manifold-proj-group">
                  <button class="seg-btn active" style="font-size:11px; padding:3px 8px;" onclick="setManifoldMode('pca', this)">PCA (Lineal: aplasta capas)</button>
                  <button class="seg-btn" style="font-size:11px; padding:3px 8px;" onclick="setManifoldMode('unroll', this)">Geodésica (Desdobla variedad)</button>
                </div>
              </div>
              <div id="plot-est-manifold2d" style="width:100%; height:340px;"></div>
            </div>
          </div>
        </div>
      </div>
    </section>
    """

    scripts_js = r"""
    /* =========================================================================
       DIVISIÓN 6: ESTADÍSTICA & MÉTODOS (ATLAS R, ERRORES, MUESTREO, MANIFOLDS)
       ========================================================================= */
    let currentRChart = 'ridgeline';
    let showErrorBarsOnly = false;
    let currentSamplingMode = 'random';
    let currentManifoldMode = 'pca';

    const R_RECIPES = {
      ridgeline: {
        title: 'Distribución por grupos (Ridgeline / Raincloud)',
        explain: '<b>Por qué importa:</b> Muestra la forma completa de cada distribución (colas, bimodalidad, asimetría) sin esconderla tras un promedio.',
        when: '<b>Cuándo usarla:</b> Al comparar mediciones entre condiciones, sensores o épocas. Paquetes clave en R: <code>ggridges</code> y <code>ggdist</code>.',
        code: `library(ggplot2)
library(ggridges)

ggplot(datos, aes(x = valor, y = grupo, fill = stat(x))) +
  geom_density_ridges_gradient(scale = 2.2, rel_min_height = 0.01) +
  scale_fill_viridis_c(option = "C") +
  theme_minimal() +
  labs(title = "Distribuciones comparadas (Ridgeline)")`
      },
      hexbin: {
        title: 'Relación densa en 2D (Hexbin + Contornos de densidad)',
        explain: '<b>Por qué importa:</b> Cuando tienes miles de puntos, un scatter normal se satura (<i>overplotting</i>). Los hexágonos y contornos revelan dónde vive realmente la densidad.',
        when: '<b>Cuándo usarla:</b> Datasets grandes (&gt; 2,000 observaciones), correlaciones no lineales o residuos masivos. Paquete: <code>ggplot2::geom_hex()</code>.',
        code: `library(ggplot2)

ggplot(datos, aes(x = var_x, y = var_y)) +
  geom_hex(bins = 30) +
  geom_density_2d(color = "white", alpha = 0.6) +
  scale_fill_viridis_c(trans = "log10") +
  theme_minimal()`
      },
      fan: {
        title: 'Evolución temporal con bandas de cuantiles (Fan Plot)',
        explain: '<b>Por qué importa:</b> Comunica trayectoria central e intervalos de predicción (50%, 80%, 95%) de un vistazo, evitando que el lector confunda proyección con certeza.',
        when: '<b>Cuándo usarla:</b> Series temporales, pronósticos, simulaciones Monte Carlo o curvas de calibración. Paquete: <code>ggdist::stat_lineribbon()</code>.',
        code: `library(ggplot2)
library(ggdist)

ggplot(trayectorias, aes(x = tiempo, y = valor)) +
  stat_lineribbon(.width = c(0.50, 0.80, 0.95), alpha = 0.7) +
  scale_fill_brewer(palette = "Blues") +
  theme_minimal()`
      },
      heatmap: {
        title: 'Matriz de correlación / valores faltantes',
        explain: '<b>Por qué importa:</b> Convierte tablas numéricas imposibles de leer en patrones espaciales inmediatos (bloques, simetrías, huecos sistemáticos).',
        when: '<b>Cuándo usarla:</b> Matrices de correlación, flujos de entropía o auditoría de datos faltantes (<code>naniar::vis_miss()</code>).',
        code: `library(ggplot2)
library(reshape2)

ggplot(melt(cor(matriz)), aes(Var1, Var2, fill = value)) +
  geom_tile(color = "white") +
  scale_fill_gradient2(low = "#E11D48", mid = "white", high = "#0284C7") +
  theme_minimal()`
      }
    };

    function selectRChart(type, btn) {
      currentRChart = type;
      if (btn) {
        document.querySelectorAll('#r-atlas-filter .seg-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      renderRAtlasChart();
    }

    function copyRCode() {
      const code = document.getElementById('r-atlas-code')?.textContent || '';
      if (navigator.clipboard && code) navigator.clipboard.writeText(code);
    }

    function renderRAtlasChart() {
      const el = document.getElementById('plot-est-atlas');
      if (!el) return;
      const spec = R_RECIPES[currentRChart];
      document.getElementById('r-atlas-code').textContent = spec.code;
      document.getElementById('r-atlas-explain').innerHTML = spec.explain;
      document.getElementById('r-atlas-when').innerHTML = spec.when;

      const isLight = (typeof currentTheme !== 'undefined' ? currentTheme : 'light') === 'light';
      const accent = isLight ? '#0284C7' : '#38BDF8';

      if (currentRChart === 'ridgeline') {
        const groups = ['Sensor A', 'Sensor B', 'Sensor C', 'Control'];
        const colors = ['#0284C7', '#0D9488', '#7C3AED', '#E11D48'];
        const traces = groups.map((g, gi) => {
          const vals = [];
          for (let i = 0; i < 120; i++) {
            const u = (Math.random() + Math.random() + Math.random() - 1.5) * 1.1;
            const bimodal = (gi === 1 && i % 2 === 0) ? 2.2 : 0;
            vals.push(gi * 1.1 + u + bimodal);
          }
          return { y: vals, type: 'violin', name: g, box: { visible: true }, meanline: { visible: true }, line: { color: colors[gi] }, orientation: 'v' };
        });
        Plotly.react(el, traces, getPlotlyLayout('Grupo / Condición', 'Valor Medido'), { responsive: true });
      } else if (currentRChart === 'hexbin') {
        const x = [], y = [];
        for (let i = 0; i < 650; i++) {
          const t = (Math.random() - 0.5) * 5;
          x.push(t);
          y.push(0.45 * t * t - 1.2 + (Math.random() + Math.random() - 1) * 1.4);
        }
        Plotly.react(el, [
          { x, y, type: 'histogram2dcontour', colorscale: isLight ? 'Blues' : 'YlGnBu', showscale: false },
          { x: x.slice(0, 180), y: y.slice(0, 180), mode: 'markers', type: 'scatter', marker: { size: 4, opacity: 0.45, color: accent }, name: 'Muestra' }
        ], getPlotlyLayout('Variable X', 'Variable Y'), { responsive: true });
      } else if (currentRChart === 'fan') {
        const t = [], med = [], hi95 = [], lo95 = [], hi50 = [], lo50 = [];
        for (let i = 0; i <= 40; i++) {
          t.push(i);
          const m = 10 + 0.35 * i + Math.sin(i * 0.25) * 1.5;
          const s = 0.5 + 0.14 * i;
          med.push(m); hi95.push(m + 1.96 * s); lo95.push(m - 1.96 * s); hi50.push(m + 0.67 * s); lo50.push(m - 0.67 * s);
        }
        Plotly.react(el, [
          { x: t.concat([...t].reverse()), y: hi95.concat([...lo95].reverse()), fill: 'toself', fillcolor: 'rgba(2,132,199,0.14)', line: { color: 'transparent' }, name: 'IC 95%' },
          { x: t.concat([...t].reverse()), y: hi50.concat([...lo50].reverse()), fill: 'toself', fillcolor: 'rgba(2,132,199,0.32)', line: { color: 'transparent' }, name: 'IC 50%' },
          { x: t, y: med, mode: 'lines', line: { color: accent, width: 3 }, name: 'Mediana' }
        ], getPlotlyLayout('Tiempo (t)', 'Trayectoria'), { responsive: true });
      } else {
        const vars = ['X1', 'X2', 'X3', 'X4', 'X5'];
        const z = [
          [1.0, 0.85, 0.42, -0.20, -0.71],
          [0.85, 1.0, 0.51, -0.15, -0.64],
          [0.42, 0.51, 1.0, 0.68, -0.10],
          [-0.20, -0.15, 0.68, 1.0, 0.35],
          [-0.71, -0.64, -0.10, 0.35, 1.0]
        ];
        Plotly.react(el, [{ z, x: vars, y: vars, type: 'heatmap', colorscale: 'RdBu', zmin: -1, zmax: 1 }], getPlotlyLayout('Variable', 'Variable'), { responsive: true });
      }
    }

    function updateBiasVarPlot() {
      const el = document.getElementById('plot-est-biasvar');
      if (!el) return;
      const bias = parseFloat(document.getElementById('sl-bias').value);
      const sd = parseFloat(document.getElementById('sl-var').value);
      document.getElementById('val-bias').textContent = bias.toFixed(2);
      document.getElementById('val-var').textContent = sd.toFixed(2);

      const px = [], py = [];
      for (let i = 0; i < 65; i++) {
        const u1 = Math.max(1e-6, Math.random()), u2 = Math.random();
        const z1 = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
        const z2 = Math.sqrt(-2 * Math.log(u1)) * Math.sin(2 * Math.PI * u2);
        px.push(bias * 0.707 + sd * z1);
        py.push(bias * 0.707 + sd * z2);
      }
      const shapes = [1, 2, 3].map(r => ({
        type: 'circle', xref: 'x', yref: 'y', x0: -r, y0: -r, x1: r, y1: r,
        line: { color: 'rgba(148,163,184,0.45)', width: 1, dash: 'dot' }
      }));
      const layout = getPlotlyLayout('Error en X', 'Error en Y');
      layout.shapes = shapes;
      layout.xaxis.range = [-3.5, 3.5];
      layout.yaxis.range = [-3.5, 3.5];

      Plotly.react(el, [
        { x: [0], y: [0], mode: 'markers', marker: { size: 12, color: '#E11D48', symbol: 'x' }, name: 'Valor Real (0,0)' },
        { x: px, y: py, mode: 'markers', marker: { size: 7, color: '#0284C7', opacity: 0.75 }, name: 'Mediciones' }
      ], layout, { responsive: true });

      const mse = bias * bias + sd * sd;
      document.getElementById('biasvar-metrics').innerHTML =
        `<b>Diagnóstico:</b> Sesgo² = <b>${(bias*bias).toFixed(2)}</b> · Varianza = <b>${(sd*sd).toFixed(2)}</b> · Error Cuadrático Medio (MSE) = <b>${mse.toFixed(2)}</b>`;
    }

    function toggleErrorBarMode() {
      showErrorBarsOnly = !showErrorBarsOnly;
      renderErrorTrapPlot();
    }

    function renderErrorTrapPlot() {
      const el = document.getElementById('plot-est-errtrap');
      if (!el) return;
      const g1 = [], g2 = [], g3 = [];
      for (let i = 0; i < 80; i++) {
        const u = (Math.random() + Math.random() + Math.random() - 1.5) * 1.15;
        g1.push(5 + u);
        g2.push(i < 40 ? 3.8 + u * 0.35 : 6.2 + u * 0.35);
        g3.push(i < 74 ? 4.6 + u * 0.35 : 9.8 + u * 0.25);
      }
      const mean = arr => arr.reduce((a, b) => a + b, 0) / arr.length;
      const std = arr => { const m = mean(arr); return Math.sqrt(arr.reduce((a, b) => a + (b - m) ** 2, 0) / arr.length); };

      if (showErrorBarsOnly) {
        const labels = ['Normal', 'Bimodal', 'Asimétrica + Outliers'];
        const means = [mean(g1), mean(g2), mean(g3)];
        const sds = [std(g1), std(g2), std(g3)];
        Plotly.react(el, [{
          x: labels, y: means, type: 'bar',
          error_y: { type: 'data', array: sds, visible: true },
          marker: { color: ['#0284C7', '#0D9488', '#7C3AED'] }
        }], getPlotlyLayout('Distribución', 'Media ± DE'), { responsive: true });
      } else {
        Plotly.react(el, [
          { y: g1, type: 'violin', name: 'Normal', points: 'all', jitter: 0.35, pointpos: -1.4, line: { color: '#0284C7' } },
          { y: g2, type: 'violin', name: 'Bimodal', points: 'all', jitter: 0.35, pointpos: -1.4, line: { color: '#0D9488' } },
          { y: g3, type: 'violin', name: 'Outliers', points: 'all', jitter: 0.35, pointpos: -1.4, line: { color: '#7C3AED' } }
        ], getPlotlyLayout('Distribución', 'Valores Reales'), { responsive: true });
      }
    }

    function updateTypeErrorsPlot() {
      const el = document.getElementById('plot-est-typeerr');
      if (!el) return;
      const xc = parseFloat(document.getElementById('sl-xc').value);
      const dmu = parseFloat(document.getElementById('sl-dmu').value);
      document.getElementById('val-xc').textContent = xc.toFixed(2);
      document.getElementById('val-dmu').textContent = dmu.toFixed(2);

      const normPdf = (x, mu) => Math.exp(-0.5 * ((x - mu) ** 2)) / Math.sqrt(2 * Math.PI);
      const erf = z => {
        const t = 1 / (1 + 0.3275911 * Math.abs(z));
        const p = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-z * z);
        return z >= 0 ? p : -p;
      };
      const cdf = (x, mu) => 0.5 * (1 + erf((x - mu) / Math.SQRT2));

      const xs = [], y0 = [], y1 = [], xAlpha = [], yAlpha = [], xBeta = [], yBeta = [];
      for (let x = -3.5; x <= 7.0; x += 0.06) {
        xs.push(x);
        const p0 = normPdf(x, 0), p1 = normPdf(x, dmu);
        y0.push(p0); y1.push(p1);
        if (x >= xc) { xAlpha.push(x); yAlpha.push(p0); }
        if (x <= xc) { xBeta.push(x); yBeta.push(p1); }
      }
      const alpha = 1 - cdf(xc, 0);
      const beta = cdf(xc, dmu);

      const layout = getPlotlyLayout('Estadístico de Prueba (x)', 'Densidad');
      layout.shapes = [{ type: 'line', x0: xc, x1: xc, y0: 0, y1: 0.43, line: { color: '#F59E0B', width: 2.5, dash: 'dash' } }];

      Plotly.react(el, [
        { x: xs, y: y0, mode: 'lines', line: { color: '#64748B', width: 2 }, name: 'H0 (Solo Ruido)' },
        { x: xs, y: y1, mode: 'lines', line: { color: '#0284C7', width: 2.5 }, name: 'H1 (Señal Real)' },
        { x: xAlpha, y: yAlpha, fill: 'tozeroy', fillcolor: 'rgba(225,29,72,0.28)', line: { color: 'transparent' }, name: 'α (Falso Positivo)' },
        { x: xBeta, y: yBeta, fill: 'tozeroy', fillcolor: 'rgba(245,158,11,0.28)', line: { color: 'transparent' }, name: 'β (Falso Negativo)' }
      ], layout, { responsive: true });

      document.getElementById('type-err-summary').innerHTML =
        `<b>α (Tipo I):</b> ${(alpha*100).toFixed(1)}% &nbsp;|&nbsp; <b>β (Tipo II):</b> ${(beta*100).toFixed(1)}% &nbsp;|&nbsp; <b>Potencia (1 − β):</b> ${((1-beta)*100).toFixed(1)}%`;
    }

    function setSamplingMode(mode, btn) {
      currentSamplingMode = mode;
      if (btn) {
        document.querySelectorAll('#sampling-mode-group .seg-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      renderSamplingPlot();
    }

    function renderSamplingPlot() {
      const el = document.getElementById('plot-est-sampling');
      if (!el) return;
      const field = (x, y) => 2.5 * Math.exp(-((x - 0.72) ** 2 + (y - 0.72) ** 2) / 0.08) + 0.6 * Math.sin(3 * x) * Math.cos(3 * y) + 1.0;

      const gx = [], gy = [], gz = [];
      let trueSum = 0, cnt = 0;
      for (let i = 0; i <= 25; i++) { gx.push(i / 25); gy.push(i / 25); }
      for (let j = 0; j <= 25; j++) {
        const row = [];
        for (let i = 0; i <= 25; i++) {
          const val = field(gx[i], gy[j]);
          row.push(val); trueSum += val; cnt++;
        }
        gz.push(row);
      }
      const trueMean = trueSum / cnt;

      const sx = [], sy = [];
      const n = 36;
      if (currentSamplingMode === 'random') {
        for (let i = 0; i < n; i++) { sx.push(Math.random()); sy.push(Math.random()); }
      } else if (currentSamplingMode === 'grid') {
        for (let i = 0; i < 6; i++) for (let j = 0; j < 6; j++) { sx.push((i + 0.5) / 6); sy.push((j + 0.5) / 6); }
      } else if (currentSamplingMode === 'lhs') {
        const perm = Array.from({ length: n }, (_, i) => i).sort(() => Math.random() - 0.5);
        for (let i = 0; i < n; i++) { sx.push((i + Math.random()) / n); sy.push((perm[i] + Math.random()) / n); }
      } else {
        for (let i = 0; i < n; i++) { sx.push(0.55 + 0.42 * Math.random()); sy.push(0.55 + 0.42 * Math.random()); }
      }
      const estMean = sx.reduce((acc, x, idx) => acc + field(x, sy[idx]), 0) / n;

      Plotly.react(el, [
        { x: gx, y: gy, z: gz, type: 'contour', colorscale: 'Viridis', showscale: false, opacity: 0.72 },
        { x: sx, y: sy, mode: 'markers', type: 'scatter', marker: { size: 8, color: '#FFFFFF', line: { color: '#0F172A', width: 1.5 } }, name: 'Muestras (N=36)' }
      ], getPlotlyLayout('Coordenada X', 'Coordenada Y'), { responsive: true });

      const errPct = Math.abs((estMean - trueMean) / trueMean) * 100;
      document.getElementById('sampling-stats').innerHTML =
        `<b>Media Real del Campo:</b> ${trueMean.toFixed(3)} &nbsp;|&nbsp; <b>Estimación muestral:</b> ${estMean.toFixed(3)} &nbsp;|&nbsp; <b>Error de muestreo:</b> ${errPct.toFixed(1)}%`;
    }

    function updateGapFillPlot() {
      const el = document.getElementById('plot-est-gapfill');
      if (!el) return;
      const gapLen = parseInt(document.getElementById('sl-gap').value, 10);
      const method = document.getElementById('sel-gap-method').value;
      document.getElementById('val-gap').textContent = gapLen;

      const N = 80;
      const gStart = Math.floor((N - gapLen) / 2);
      const gEnd = gStart + gapLen;
      const tObs = [], yObs = [], tGap = [], yTrue = [];
      const fTrue = i => 10 + 2.5 * Math.sin(i * 0.16) + 0.04 * i;

      for (let i = 0; i < N; i++) {
        const y = fTrue(i);
        if (i < gStart || i > gEnd) {
          tObs.push(i);
          yObs.push(y + Math.sin(i * 1.7) * 0.35);
        } else {
          tGap.push(i);
          yTrue.push(y);
        }
      }

      const yLeft = fTrue(gStart - 1), yRight = fTrue(gEnd + 1);
      const meanAll = yObs.reduce((a, b) => a + b, 0) / yObs.length;
      const yPred = [], yHi = [], yLo = [];

      tGap.forEach(i => {
        const u = (i - (gStart - 1)) / (gapLen + 2);
        if (method === 'linear') {
          const v = yLeft + u * (yRight - yLeft);
          yPred.push(v); yHi.push(v); yLo.push(v);
        } else if (method === 'mean') {
          yPred.push(meanAll); yHi.push(meanAll); yLo.push(meanAll);
        } else {
          const v = yLeft + u * (yRight - yLeft) + 1.1 * Math.sin(u * Math.PI) * Math.cos(i * 0.15);
          const unc = 2.6 * Math.sin(u * Math.PI);
          yPred.push(v); yHi.push(v + unc); yLo.push(v - unc);
        }
      });

      const traces = [
        { x: tObs, y: yObs, mode: 'markers+lines', line: { color: '#0284C7', width: 2 }, marker: { size: 5 }, name: 'Datos Observados' },
        { x: tGap, y: yTrue, mode: 'lines', line: { color: '#64748B', width: 1.5, dash: 'dot' }, name: 'Señal Real Oculta' },
        { x: tGap, y: yPred, mode: 'lines', line: { color: '#E11D48', width: 2.5 }, name: 'Imputación (Gap-fill)' }
      ];
      if (method === 'gp') {
        traces.push({
          x: tGap.concat([...tGap].reverse()),
          y: yHi.concat([...yLo].reverse()),
          fill: 'toself', fillcolor: 'rgba(225,29,72,0.18)', line: { color: 'transparent' }, name: 'Incertidumbre 95%'
        });
      }
      Plotly.react(el, traces, getPlotlyLayout('Índice Temporal (t)', 'Valor Medido'), { responsive: true });
    }

    function setManifoldMode(mode, btn) {
      currentManifoldMode = mode;
      if (btn) {
        document.querySelectorAll('#manifold-proj-group .seg-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      updateManifoldPlots();
    }

    function updateManifoldPlots() {
      const el3d = document.getElementById('plot-est-manifold3d');
      const el2d = document.getElementById('plot-est-manifold2d');
      if (!el3d || !el2d) return;

      const turns = parseFloat(document.getElementById('sl-turns').value);
      const noise = parseFloat(document.getElementById('sl-mnoise').value);
      document.getElementById('val-turns').textContent = turns.toFixed(1);
      document.getElementById('val-mnoise').textContent = noise.toFixed(2);

      const N = 320;
      const x = [], y = [], z = [], tArr = [], wArr = [];
      for (let i = 0; i < N; i++) {
        const t = 1.5 * Math.PI * (0.3 + turns * (i / N));
        const w = (Math.sin(i * 12.9898) * 43758.5453 % 1) * 10;
        const eps = ((i * 7 % 11) / 11 - 0.5) * noise;
        tArr.push(t); wArr.push(w);
        x.push(t * Math.cos(t) + eps);
        y.push(w);
        z.push(t * Math.sin(t) + eps);
      }

      const isLight = (typeof currentTheme !== 'undefined' ? currentTheme : 'light') === 'light';
      const fontCol = isLight ? '#334155' : '#CBD5E1';

      Plotly.react(el3d, [{
        x, y, z, mode: 'markers', type: 'scatter3d',
        marker: { size: 3.5, color: tArr, colorscale: 'Turbo', opacity: 0.9 }
      }], {
        margin: { t: 10, b: 10, l: 10, r: 10 },
        paper_bgcolor: 'rgba(0,0,0,0)',
        scene: {
          xaxis: { title: 'X', color: fontCol },
          yaxis: { title: 'Y (ancho)', color: fontCol },
          zaxis: { title: 'Z', color: fontCol }
        }
      }, { responsive: true });

      const px = currentManifoldMode === 'pca' ? x : tArr;
      const py = y;
      const xTitle = currentManifoldMode === 'pca' ? 'Componente Lineal (aplasta espiral)' : 'Coordenada Geodésica (desdobla variedad)';
      Plotly.react(el2d, [{
        x: px, y: py, mode: 'markers', type: 'scatter',
        marker: { size: 6, color: tArr, colorscale: 'Turbo', opacity: 0.88 }
      }], getPlotlyLayout(xTitle, 'Eje Transversal (Y)'), { responsive: true });
    }

    function renderStatsCharts() {
      renderRAtlasChart();
      updateBiasVarPlot();
      renderErrorTrapPlot();
      updateTypeErrorsPlot();
      renderSamplingPlot();
      updateGapFillPlot();
      updateManifoldPlots();
    }
    """

    return section_html, scripts_js
