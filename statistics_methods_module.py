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
          <b>Propósito del Módulo:</b> Reunir en un solo lugar las <b>8 familias de figuras estadísticas en R</b> (inspiradas en <i>The R Graph Gallery</i> y <i>From Data to Viz</i>, con enlaces directos a sus repositorios en GitHub), simuladores interactivos para entender <b>errores e incertidumbre</b> sin engañarse con promedios, laboratorio de <b>búsqueda, muestreo e imputación (gap-filling)</b>, y una introducción visual a las <b>variedades multidimensionales</b> (<i>manifold learning</i>).
        </div>
      </div>

      <!-- Navegación interna de 4 sub-secciones (usa .sub-view como el resto del Knowledge Lab) -->
      <div class="segmented-group" id="estadistica-nav" style="margin-bottom: 18px; flex-wrap: wrap;">
        <button class="seg-btn active" onclick="switchSub('est', 0, this)">1. Atlas en R &amp; GitHub (8 Familias)</button>
        <button class="seg-btn" onclick="switchSub('est', 1, this)">2. Errores e Incertidumbre</button>
        <button class="seg-btn" onclick="switchSub('est', 2, this)">3. Muestreo &amp; Gap-Filling</button>
        <button class="seg-btn" onclick="switchSub('est', 3, this)">4. Variedades Multidimensionales</button>
      </div>

      <!-- =================================================================
           SUB 0: ATLAS VISUAL DE ESTADÍSTICA EN R & REPOSITORIOS GITHUB
           ================================================================= -->
      <div id="est-sub-0" class="sub-view active">
        <div class="paper-prose-card">
          <div class="paper-pretitle">DIRECTORIO CURADO · PÁGINAS WEB &amp; REPOSITORIOS EN GITHUB PARA R</div>
          <h3>Bibliotecas Vivas de Figuras en R (con código y datos reproducibles)</h3>
          <p>
            Estos repositorios contienen cientos de gráficos completos en <b>R</b>. En lugar de duplicar sus cientos de páginas aquí, este módulo organiza su <b>taxonomía completa en 8 familias</b> y enlaza directamente a las fuentes originales:
          </p>
          <div class="grid-2" style="gap: 14px; margin-top: 12px;">
            <div class="paper-note" style="margin:0;">
              <b>1. The R Graph Gallery</b> (<a href="https://r-graph-gallery.com/" target="_blank" rel="noopener">web</a> · <a href="https://github.com/holtzy/R-graph-gallery" target="_blank" rel="noopener">GitHub: holtzy/R-graph-gallery</a>)<br>
              Catálogo maestro con cientos de figuras clasificadas por familia y su script en <code>ggplot2</code>.
            </div>
            <div class="paper-note" style="margin:0;">
              <b>2. From Data to Viz</b> (<a href="https://www.data-to-viz.com/" target="_blank" rel="noopener">web</a> · <a href="https://github.com/holtzy/data-to-viz" target="_blank" rel="noopener">GitHub: holtzy/data-to-viz</a>)<br>
              Árbol de decisión visual: partes del tipo de dato que tienes y te advierte qué trampas evitar.
            </div>
            <div class="paper-note" style="margin:0;">
              <b>3. ggplot2 Extensions Gallery</b> (<a href="https://exts.ggplot2.tidyverse.org/gallery/" target="_blank" rel="noopener">web oficial</a>)<br>
              Más de 100 paquetes que extienden <code>ggplot2</code>: <code>ggdist</code>, <code>ggridges</code>, <code>ggalluvial</code>, <code>patchwork</code>.
            </div>
            <div class="paper-note" style="margin:0;">
              <b>4. Awesome ggplot2 &amp; #TidyTuesday</b> (<a href="https://github.com/erikgahner/awesome-ggplot2" target="_blank" rel="noopener">awesome-ggplot2</a> · <a href="https://github.com/rfordatascience/tidytuesday" target="_blank" rel="noopener">tidytuesday</a>)<br>
              Lista curada de temas/paletas científicas y visualizaciones semanales con datasets reales.
            </div>
          </div>
        </div>

        <div class="paper-prose-card">
          <div class="paper-pretitle">TAXONOMÍA COMPLETA (8 FAMILIAS DE DATA-TO-VIZ &amp; R GRAPH GALLERY)</div>
          <h3>¿Qué quieres evaluar o descubrir en tus datos?</h3>
          <div class="segmented-group" id="r-atlas-filter" style="flex-wrap:wrap; margin: 12px 0 18px 0;">
            <button class="seg-btn active" onclick="selectRChart('distribution', this)">1. Distribución</button>
            <button class="seg-btn" onclick="selectRChart('correlation', this)">2. Correlación</button>
            <button class="seg-btn" onclick="selectRChart('ranking', this)">3. Ranking</button>
            <button class="seg-btn" onclick="selectRChart('part', this)">4. Parte de un Todo</button>
            <button class="seg-btn" onclick="selectRChart('evolution', this)">5. Evolución</button>
            <button class="seg-btn" onclick="selectRChart('flow', this)">6. Flujos &amp; Redes</button>
            <button class="seg-btn" onclick="selectRChart('spatial', this)">7. Espacial / Mapas</button>
            <button class="seg-btn" onclick="selectRChart('missing', this)">8. NAs &amp; Diagnóstico</button>
          </div>

          <div class="grid-2" style="align-items: start;">
            <div>
              <div id="plot-est-atlas" style="width:100%; height:360px;"></div>
              <div id="r-atlas-explain" class="paper-quote" style="margin-top:12px; font-style:normal; font-size:13.5px;"></div>
              <div id="r-atlas-pitfall" class="paper-note" style="margin-top:10px; font-size:13px;"></div>
            </div>
            <div>
              <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <span style="font-size:12px; font-weight:700; color:var(--text-muted); text-transform:uppercase;">Receta en R (<code>ggplot2</code> + extensiones)</span>
                <button class="seg-btn" style="font-size:11px; padding:4px 10px; border:1px solid var(--border-card);" onclick="copyRCode()">Copiar código R</button>
              </div>
              <pre style="margin:0; padding:14px; border-radius:10px; background:var(--bg-track); border:1px solid var(--border-card); overflow-x:auto; font-size:12.5px; line-height:1.5; color:var(--text-primary);"><code id="r-atlas-code"></code></pre>
              <div id="r-atlas-links" class="paper-note" style="margin-top:12px; font-size:13px;"></div>
            </div>
          </div>
        </div>
      </div>

      <!-- =================================================================
           SUB 1: LABORATORIO DE ERRORES E INCERTIDUMBRE
           ================================================================= -->
      <div id="est-sub-1" class="sub-view">
        <div class="grid-2">
          <!-- Simulador 1: Sesgo vs Varianza -->
          <div class="paper-prose-card">
            <div class="paper-pretitle">SIMULADOR 1 · ERROR SISTEMÁTICO VS. ALEATORIO</div>
            <h3>Sesgo (Bias) vs. Varianza: La Diana</h3>
            <p>
              El error total se descompone en \(\text{MSE} = \text{Sesgo}^2 + \text{Varianza} + \sigma_\epsilon^2\). Un instrumento muy preciso (baja varianza) puede estar sistemáticamente equivocado (alto sesgo).
            </p>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:12px 0;">
              <div>
                <label style="font-size:12px; font-weight:600;">Sesgo (\(\text{Bias}\)): <span id="val-bias">0.60</span></label>
                <input type="range" id="sl-bias" min="0" max="2.2" step="0.1" value="0.6" oninput="updateBiasVarPlot()" style="width:100%;">
              </div>
              <div>
                <label style="font-size:12px; font-weight:600;">Dispersión (\(\sigma\)): <span id="val-var">0.45</span></label>
                <input type="range" id="sl-var" min="0.1" max="1.6" step="0.05" value="0.45" oninput="updateBiasVarPlot()" style="width:100%;">
              </div>
            </div>
            <div id="plot-est-biasvar" style="width:100%; height:310px;"></div>
            <div id="biasvar-metrics" class="paper-note" style="margin-top:10px; font-size:13px;"></div>
          </div>

          <!-- Simulador 2: Por qué las barras de error engañan -->
          <div class="paper-prose-card">
            <div class="paper-pretitle">SIMULADOR 2 · TRAMPA VISUAL EN PUBLICACIONES</div>
            <h3>Por qué las Barras de Error Engañan</h3>
            <p>
              Tres muestras con <b>exactamente la misma media y desviación estándar</b> pueden tener formas opuestas (normal, bimodal o con <i>outliers</i>). En R, usa <code>ggdist::stat_halfeye()</code>.
            </p>
            <div style="margin: 12px 0;">
              <button class="seg-btn" style="border:1px solid var(--border-card); font-size:12px;" onclick="toggleErrorBarMode()">Alternar: Ver solo Barras de Error vs. Distribución Real</button>
            </div>
            <div id="plot-est-errtrap" style="width:100%; height:310px;"></div>
            <div class="paper-quote" style="margin-top:10px; font-style:normal; font-size:13px;">
              <b>Regla práctica:</b> Nunca publiques solo <i>media ± error estándar</i> si puedes mostrar los puntos crudos + densidad (<i>raincloud plot</i>).
            </div>
          </div>
        </div>

        <!-- Simulador 3: Error Tipo I vs Tipo II -->
        <div class="paper-prose-card">
          <div class="paper-pretitle">SIMULADOR 3 · TEORÍA DE DECISIÓN ESTADÍSTICA</div>
          <h3>Error Tipo I (\(\alpha\), Falso Positivo) vs. Error Tipo II (\(\beta\), Falso Negativo)</h3>
          <div class="grid-2" style="align-items:center;">
            <div>
              <p>
                Al fijar un umbral de detección \(x_c\) entre ruido (\(H_0\)) y señal real (\(H_1\)), reducir falsos positivos (\(\alpha\)) aumenta los falsos negativos (\(\beta\)), salvo que aumentes la separación \(\Delta\mu\) (mejor sensor o mayor \(N\)).
              </p>
              <div style="margin:12px 0;">
                <label style="font-size:12.5px; font-weight:600;">Umbral de decisión \(x_c\): <span id="val-xc">1.65</span></label>
                <input type="range" id="sl-xc" min="-0.5" max="4.0" step="0.05" value="1.65" oninput="updateTypeErrorsPlot()" style="width:100%;">
              </div>
              <div style="margin:12px 0;">
                <label style="font-size:12.5px; font-weight:600;">Separación Señal-Ruido (\(\Delta\mu\)): <span id="val-dmu">2.40</span></label>
                <input type="range" id="sl-dmu" min="0.8" max="4.5" step="0.1" value="2.4" oninput="updateTypeErrorsPlot()" style="width:100%;">
              </div>
              <div id="type-err-summary" class="paper-note" style="font-size:13px;"></div>
            </div>
            <div id="plot-est-typeerr" style="width:100%; height:310px;"></div>
          </div>
        </div>
      </div>

      <!-- =================================================================
           SUB 2: BÚSQUEDA, MUESTREO Y GAP-FILLING (IMPUTACIÓN DE DATOS)
           ================================================================= -->
      <div id="est-sub-2" class="sub-view">
        <div class="grid-2">
          <!-- Muestreo 2D -->
          <div class="paper-prose-card">
            <div class="paper-pretitle">BÚSQUEDA &amp; MUESTREO ESPACIAL</div>
            <h3>Cómo Muestreas Determina lo que Crees que Existe</h3>
            <p>
              Compara 4 estrategias para estimar el promedio de un campo oculto con \(N=36\) muestras. El <b>muestreo sesgado</b> (medir solo donde es fácil o ya hubo señal) distorsiona la estimación.
            </p>
            <div class="segmented-group" id="sampling-mode-group" style="margin:12px 0; flex-wrap:wrap;">
              <button class="seg-btn active" onclick="setSamplingMode('random', this)">Aleatorio Simple</button>
              <button class="seg-btn" onclick="setSamplingMode('grid', this)">Sistemático (Grilla)</button>
              <button class="seg-btn" onclick="setSamplingMode('lhs', this)">Latin Hypercube</button>
              <button class="seg-btn" onclick="setSamplingMode('biased', this)">Sesgado (Supervivencia)</button>
            </div>
            <div id="plot-est-sampling" style="width:100%; height:320px;"></div>
            <div id="sampling-stats" class="paper-note" style="margin-top:10px; font-size:13px;"></div>
          </div>

          <!-- Gap-filling / Imputación -->
          <div class="paper-prose-card">
            <div class="paper-pretitle">GAP-FILLING &amp; IMPUTACIÓN DE DATOS</div>
            <h3>Rellenar Huecos sin Inventar Certeza</h3>
            <p>
              Rellenar un hueco con una línea recta oculta nuestra ignorancia. Con <b>Kriging / Procesos Gaussianos</b> o <b>MICE</b>, la banda de incertidumbre crece dentro del hueco.
            </p>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:10px; margin:12px 0;">
              <div>
                <label style="font-size:12px; font-weight:600;">Tamaño del hueco (Gap): <span id="val-gap">26</span> pts</label>
                <input type="range" id="sl-gap" min="8" max="45" step="2" value="26" oninput="updateGapFillPlot()" style="width:100%;">
              </div>
              <div>
                <label style="font-size:12px; font-weight:600;">Método:</label>
                <select id="sel-gap-method" onchange="updateGapFillPlot()" style="width:100%; padding:5px; border-radius:6px; border:1px solid var(--border-card); background:var(--bg-card); color:var(--text-primary);">
                  <option value="gp">Proceso Gaussiano / Kriging (banda 95%)</option>
                  <option value="linear">Interpolación Lineal (oculta error)</option>
                  <option value="mean">Imputación por Media (sesga varianza)</option>
                </select>
              </div>
            </div>
            <div id="plot-est-gapfill" style="width:100%; height:320px;"></div>
            <div class="paper-quote" style="margin-top:10px; font-style:normal; font-size:13px;">
              <b>En R:</b> Audita si la pérdida es <b>MCAR</b>, <b>MAR</b> o <b>MNAR</b> con <code>naniar::vis_miss()</code>; luego imputa con <code>mice</code>, <code>missForest</code> o <code>DiceKriging</code>.
            </div>
          </div>
        </div>
      </div>

      <!-- =================================================================
           SUB 3: VARIEDADES MULTIDIMENSIONALES & MANIFOLD LEARNING
           ================================================================= -->
      <div id="est-sub-3" class="sub-view">
        <div class="paper-prose-card">
          <div class="paper-pretitle">PUENTE CONCEPTUAL · MATEMÁTICAS ↔ ESTADÍSTICA ↔ FÍSICA</div>
          <h3>¿Dónde corresponde hablar de Variedad Multidimensional (Manifold)?</h3>
          <div class="grid-3" style="margin-top: 12px;">
            <div class="paper-note" style="margin:0;">
              <b>1. En Matemáticas (Geometría)</b><br>
              Espacio topológico \(\mathcal{M}\) que localmente parece plano (\(\mathbb{R}^d\)), aunque globalmente tenga curvatura o topología compleja (esfera, toro).
            </div>
            <div class="paper-note" style="margin:0;">
              <b>2. En Estadística (Manifold Learning)</b><br>
              <b>Hipótesis de la Variedad:</b> datos en 1000 variables suelen vivir sobre una superficie de baja dimensión doblada. <b>UMAP / t-SNE / Isomap</b> la desdoblan.
            </div>
            <div class="paper-note" style="margin:0;">
              <b>3. En Física (Dinámica Latente)</b><br>
              Espacio-tiempo curvo, espacios de fases y la variedad latente \(\mathcal{Z} \subset \mathbb{R}^d\) explorada en la <b>División 5 (Dinámica Latente)</b>.
            </div>
          </div>
        </div>

        <div class="paper-prose-card">
          <div class="paper-pretitle">SIMULADOR 3D → 2D · EL ROLLO SUIZO (SWISS ROLL)</div>
          <h3>Proyección Lineal (PCA) vs. Desdoblamiento Geodésico</h3>
          <p>
            Si proyectas una variedad curvada con <b>PCA</b> (lineal), aplastas capas distintas unas sobre otras. Si mides distancias <i>caminando sobre la superficie</i> (geodésica, como <b>Isomap / UMAP</b>), recuperas la estructura plana intacta.
          </p>
          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:12px 0;">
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
                  <button class="seg-btn active" style="font-size:11px; padding:3px 8px;" onclick="setManifoldMode('pca', this)">PCA (Aplasta capas)</button>
                  <button class="seg-btn" style="font-size:11px; padding:3px 8px;" onclick="setManifoldMode('unroll', this)">Geodésica (Desdobla)</button>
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
    let currentRChart = 'distribution';
    let showErrorBarsOnly = false;
    let currentSamplingMode = 'random';
    let currentManifoldMode = 'pca';

    const R_RECIPES = {
      distribution: {
        explain: '<b>Familia 1 · Distribución (Histograma, Densidad, Ridgeline, Violin / Raincloud):</b> Muestra dónde se concentran los datos, sus colas, asimetría y si hay múltiples picos (bimodalidad).',
        pitfall: '<b>Trampa común:</b> Usar un simple boxplot o barras con media±DE oculta distribuciones bimodales. Combina violín + puntos crudos (<i>raincloud</i>).',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/ridgeline-plot.html" target="_blank" rel="noopener">R Graph Gallery (Ridgeline &amp; Violin)</a> · <a href="https://www.data-to-viz.com/caveat/boxplot.html" target="_blank" rel="noopener">Data-to-Viz (Trampa del Boxplot)</a>',
        code: `library(ggplot2)
library(ggridges)
# También: ggdist::stat_halfeye() para raincloud plots

ggplot(datos, aes(x = valor, y = grupo, fill = after_stat(x))) +
  geom_density_ridges_gradient(scale = 2.2, rel_min_height = 0.01) +
  scale_fill_viridis_c(option = "C") +
  theme_minimal() +
  labs(title = "Distribuciones comparadas (Ridgeline)")`
      },
      correlation: {
        explain: '<b>Familia 2 · Correlación (Scatter, Hexbin, Contornos 2D, Correlograma):</b> Evalúa relación lineal o no lineal entre variables numéricas.',
        pitfall: '<b>Trampa común:</b> Con >2,000 puntos, un scatter normal se satura (<i>overplotting</i>) y oculta dónde está la verdadera densidad. Usa <code>geom_hex()</code> o contornos 2D.',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/2d-density-plot-with-ggplot2.html" target="_blank" rel="noopener">R Graph Gallery (2D Density / Hexbin)</a> · <a href="https://r-graph-gallery.com/correlogram.html" target="_blank" rel="noopener">Correlogramas</a>',
        code: `library(ggplot2)
# Para matrices de pares: GGally::ggpairs(df)

ggplot(datos, aes(x = var_x, y = var_y)) +
  geom_hex(bins = 28) +
  geom_density_2d(color = "white", alpha = 0.65) +
  scale_fill_viridis_c(trans = "log10") +
  theme_minimal()`
      },
      ranking: {
        explain: '<b>Familia 3 · Ranking &amp; Comparación (Lollipop, Dumbbell, Barras ordenadas):</b> Compara magnitudes entre categorías con mucho menos ruido visual que las barras gruesas.',
        pitfall: '<b>Trampa común:</b> Dejar las categorías en orden alfabético o no empezar el eje de barras en cero. Ordena siempre por valor y usa <i>Lollipop</i> o <i>Dumbbell</i> (antes vs. después).',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/lollipop-plot.html" target="_blank" rel="noopener">R Graph Gallery (Lollipop)</a> · <a href="https://www.data-to-viz.com/graph/lollipop.html" target="_blank" rel="noopener">Data-to-Viz (Ranking)</a>',
        code: `library(ggplot2)
library(forcats)

ggplot(datos, aes(x = fct_reorder(categoria, valor), y = valor)) +
  geom_segment(aes(xend = categoria, y = 0, yend = valor), color = "grey60") +
  geom_point(size = 4, color = "#0284C7") +
  coord_flip() +
  theme_minimal()`
      },
      part: {
        explain: '<b>Familia 4 · Parte de un Todo (Treemap, Waffle, Barras 100%):</b> Muestra proporciones jerárquicas o composición de un total.',
        pitfall: '<b>Trampa común:</b> Los gráficos de pastel (<i>pie charts</i>) dificultan comparar ángulos parecidos. Un <b>Treemap</b> o barras apiladas ordenadas se leen mucho más rápido.',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/treemap.html" target="_blank" rel="noopener">R Graph Gallery (Treemap)</a> · <a href="https://www.data-to-viz.com/caveat/pie.html" target="_blank" rel="noopener">Por qué evitar Pie Charts</a>',
        code: `library(ggplot2)
library(treemapify)

ggplot(datos, aes(area = valor, fill = grupo, label = categoria)) +
  geom_treemap() +
  geom_treemap_text(colour = "white", place = "centre") +
  theme(legend.position = "none")`
      },
      evolution: {
        explain: '<b>Familia 5 · Evolución &amp; Bandas de Incertidumbre (Fan Plot / Lineribbon):</b> Muestra cambio temporal junto con intervalos de predicción (50%, 80%, 95%).',
        pitfall: '<b>Trampa común:</b> Dibujar solo la línea media de un pronóstico o simulación hace que el lector confunda proyección con certeza.',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/line-plot.html" target="_blank" rel="noopener">R Graph Gallery (Line &amp; Area)</a> · <a href="https://mjskay.github.io/ggdist/" target="_blank" rel="noopener">ggdist (Lineribbon)</a>',
        code: `library(ggplot2)
library(ggdist)

ggplot(trayectorias, aes(x = tiempo, y = valor)) +
  stat_lineribbon(.width = c(0.50, 0.80, 0.95), alpha = 0.7) +
  scale_fill_brewer(palette = "Blues") +
  theme_minimal()`
      },
      flow: {
        explain: '<b>Familia 6 · Flujos, Transiciones &amp; Redes (Sankey / Alluvial, Chord, Grafos):</b> Visualiza cómo se redistribuye una cantidad entre estados o cómo se conectan nodos.',
        pitfall: '<b>Trampa común:</b> Incluir demasiados nodos/enlaces crea un "spaghetti plot" ilegible. Agrupa categorías menores en "Otros".',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/sankey-diagram.html" target="_blank" rel="noopener">R Graph Gallery (Sankey &amp; Alluvial)</a> · <a href="https://r-graph-gallery.com/network.html" target="_blank" rel="noopener">Redes (ggraph)</a>',
        code: `library(ggplot2)
library(ggalluvial)

ggplot(flujos, aes(axis1 = origen, axis2 = destino, y = peso)) +
  geom_alluvium(aes(fill = origen), width = 1/12) +
  geom_stratum(width = 1/12, fill = "grey20", color = "white") +
  geom_text(stat = "stratum", aes(label = after_stat(stratum))) +
  theme_minimal()`
      },
      spatial: {
        explain: '<b>Familia 7 · Espacial &amp; Mapas (Coroplético, Hexbin espacial, Campos 2D):</b> Representa variación geográfica o sobre un dominio físico 2D.',
        pitfall: '<b>Trampa común:</b> Los mapas coropléticos sin normalizar por población solo muestran dónde vive más gente. Usa tasas/densidades o hexágonos de igual área.',
        links: '<b>Ver familia completa:</b> <a href="https://r-graph-gallery.com/choropleth-map.html" target="_blank" rel="noopener">R Graph Gallery (Mapas sf)</a> · <a href="https://www.data-to-viz.com/graph/choropleth.html" target="_blank" rel="noopener">Data-to-Viz (Mapas)</a>',
        code: `library(ggplot2)
library(sf)

ggplot(mapa_sf) +
  geom_sf(aes(fill = tasa_normalizada), color = "white", size = 0.2) +
  scale_fill_viridis_c(option = "plasma") +
  theme_void()`
      },
      missing: {
        explain: '<b>Familia 8 · Auditoría de Datos Faltantes &amp; Diagnóstico (vis_miss, Heatmaps de NA):</b> Antes de modelar o imputar, visualiza dónde faltan datos y si los huecos son aleatorios o sistemáticos.',
        pitfall: '<b>Trampa común:</b> Aplicar <code>na.omit()</code> a ciegas elimina filas valiosas e introduce sesgo si la ausencia es MNAR (no aleatoria).',
        links: '<b>Ver familia completa:</b> <a href="https://naniar.njtierney.com/" target="_blank" rel="noopener">Paquete naniar (R)</a> · <a href="https://r-graph-gallery.com/heatmap.html" target="_blank" rel="noopener">R Graph Gallery (Heatmaps)</a>',
        code: `library(naniar)
library(ggplot2)

vis_miss(dataset) +
  labs(title = "Mapa de valores faltantes (MCAR vs MAR/MNAR)")
# También: gg_miss_upset(dataset) para ver combinaciones de NAs`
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
      document.getElementById('r-atlas-pitfall').innerHTML = spec.pitfall;
      document.getElementById('r-atlas-links').innerHTML = spec.links;

      const isLight = (typeof currentTheme !== 'undefined' ? currentTheme : 'light') === 'light';
      const accent = isLight ? '#0284C7' : '#38BDF8';

      if (currentRChart === 'distribution') {
        const groups = ['Sensor A', 'Sensor B (Bimodal)', 'Sensor C', 'Control'];
        const colors = ['#0284C7', '#0D9488', '#7C3AED', '#E11D48'];
        const traces = groups.map((g, gi) => {
          const vals = [];
          for (let i = 0; i < 120; i++) {
            const u = (Math.random() + Math.random() + Math.random() - 1.5) * 1.1;
            const bimodal = (gi === 1 && i % 2 === 0) ? 2.2 : 0;
            vals.push(gi * 0.9 + u + bimodal);
          }
          return { y: vals, type: 'violin', name: g, box: { visible: true }, meanline: { visible: true }, line: { color: colors[gi] } };
        });
        Plotly.react(el, traces, getPlotlyLayout('Grupo / Condición', 'Valor Medido'), { responsive: true });
      } else if (currentRChart === 'correlation') {
        const x = [], y = [];
        for (let i = 0; i < 650; i++) {
          const t = (Math.random() - 0.5) * 5;
          x.push(t);
          y.push(0.45 * t * t - 1.2 + (Math.random() + Math.random() - 1) * 1.4);
        }
        Plotly.react(el, [
          { x, y, type: 'histogram2dcontour', colorscale: isLight ? 'Blues' : 'YlGnBu', showscale: false },
          { x: x.slice(0, 160), y: y.slice(0, 160), mode: 'markers', type: 'scatter', marker: { size: 4, opacity: 0.45, color: accent }, name: 'Muestra' }
        ], getPlotlyLayout('Variable X', 'Variable Y'), { responsive: true });
      } else if (currentRChart === 'ranking') {
        const cats = ['Método E', 'Método D', 'Método C', 'Método B', 'Método A'];
        const vals = [42, 58, 71, 84, 93];
        const shapes = cats.map((c, idx) => ({
          type: 'line', x0: 0, x1: vals[idx], y0: c, y1: c, line: { color: '#94A3B8', width: 2 }
        }));
        const layout = getPlotlyLayout('Puntuación (%)', 'Categoría');
        layout.shapes = shapes;
        Plotly.react(el, [{
          x: vals, y: cats, mode: 'markers', type: 'scatter',
          marker: { size: 13, color: accent }, name: 'Lollipop'
        }], layout, { responsive: true });
      } else if (currentRChart === 'part') {
        Plotly.react(el, [{
          type: 'treemap',
          labels: ['Total', 'Física', 'Estadística', 'Datos', 'Cuántica', 'Relatividad', 'Errores', 'Muestreo', 'Imputación'],
          parents: ['', 'Total', 'Total', 'Total', 'Física', 'Física', 'Estadística', 'Datos', 'Datos'],
          values: [100, 38, 32, 30, 22, 16, 32, 16, 14],
          textinfo: 'label+value+percent parent'
        }], { margin: { t: 10, b: 10, l: 10, r: 10 }, paper_bgcolor: 'rgba(0,0,0,0)' }, { responsive: true });
      } else if (currentRChart === 'evolution') {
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
      } else if (currentRChart === 'flow') {
        Plotly.react(el, [{
          type: 'sankey',
          node: { label: ['Datos Crudos', 'Limpios', 'Con Huecos (NA)', 'Modelo Directo', 'MICE / Kriging', 'Análisis Final'], color: ['#0284C7', '#0D9488', '#F59E0B', '#64748B', '#7C3AED', '#10B981'] },
          link: { source: [0, 0, 1, 2, 3, 4], target: [1, 2, 3, 4, 5, 5], value: [68, 32, 68, 32, 68, 32] }
        }], { margin: { t: 16, b: 16, l: 16, r: 16 }, paper_bgcolor: 'rgba(0,0,0,0)', font: { color: isLight ? '#0F172A' : '#F8FAFC' } }, { responsive: true });
      } else if (currentRChart === 'spatial') {
        const gx = [], gy = [], gz = [];
        for (let i = 0; i <= 24; i++) { gx.push(i); gy.push(i); }
        for (let j = 0; j <= 24; j++) {
          const row = [];
          for (let i = 0; i <= 24; i++) row.push(Math.sin(i * 0.25) * Math.cos(j * 0.25) + 1.8 * Math.exp(-((i - 16) ** 2 + (j - 14) ** 2) / 28));
          gz.push(row);
        }
        Plotly.react(el, [{ x: gx, y: gy, z: gz, type: 'contour', colorscale: 'Viridis' }], getPlotlyLayout('Longitud / X', 'Latitud / Y'), { responsive: true });
      } else {
        const vars = ['Temp', 'Presión', 'Flujo', 'Sensor_Z', 'Etiqueta'];
        const rows = Array.from({ length: 24 }, (_, i) => `Obs_${i + 1}`);
        const z = rows.map((_, r) => vars.map((__, c) => ((c === 3 && r > 14) || (c === 1 && r % 7 === 0)) ? 1 : 0));
        Plotly.react(el, [{
          x: vars, y: rows, z, type: 'heatmap', showscale: false,
          colorscale: [[0, isLight ? '#E2E8F0' : '#1E293B'], [1, '#E11D48']]
        }], getPlotlyLayout('Variable (Rojo = Dato Faltante NA)', 'Observación'), { responsive: true });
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
      const x = [], y = [], z = [], tArr = [];
      for (let i = 0; i < N; i++) {
        const t = 1.5 * Math.PI * (0.3 + turns * (i / N));
        const w = (Math.sin(i * 12.9898) * 43758.5453 % 1) * 10;
        const eps = ((i * 7 % 11) / 11 - 0.5) * noise;
        tArr.push(t);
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
