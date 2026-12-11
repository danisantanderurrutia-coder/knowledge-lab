export type ManuscriptFormat = "issra" | "twocolumn";

export interface ResearchData {
  metadata: {
    version?: string;
    title: string;
    author: string;
    affiliation: string;
    keywords?: string;
    epistemological_rule: string;
    ockham_filter: string;
    abstract: string;
    introduction: string;
    intro_equation?: string;
    pre_ln_discussion?: string;
    conclusions: string;
  };
  ockham_pruning_log: Array<{
    id: string;
    premature_abstraction: string;
    empirical_observable: string;
    justification: string;
  }>;
  modules: Array<{
    id: string;
    title: string;
    subsections: Array<{
      id: string;
      title: string;
      intuition: string;
      formal_definition: string;
      equation: string;
      cite_keys?: string[];
      derivation?: {
        what_is_it: string;
        variables: Array<{ symbol: string; meaning: string }>;
        how_obtained: Array<{ step: string; math: string }>;
        historical_origin: string;
        empirical_counterpart: string;
        pytorch_sub_id?: string;
      };
    }>;
  }>;
  experiment_schema: {
    statistical_table_keys: Array<{
      key: string;
      label: string;
      format: string;
    }>;
  };
  glossary: Array<{
    id?: string;
    term: string;
    symbol: string;
    summary: string;
    detailed?: string;
    related_sub_id?: string;
  }>;
  references: Array<{
    key: string;
    citation: string;
  }>;
}

export function buildFullLatexManuscript(
  research: ResearchData,
  results?: Record<string, any> | null,
  figures?: Array<{ filename: string; caption: string }> | null,
  format: ManuscriptFormat = "issra"
): string {
  const { metadata, ockham_pruning_log, experiment_schema, glossary, references } = research;

  const formatStatValue = (val: any, fmt: string): string => {
    if (val === undefined || val === null) return "\\texttt{--}";
    const num = Number(val);
    if (Number.isNaN(num)) return String(val);
    if (fmt === "p_value") return num < 0.0001 ? "$< 0.0001$" : `$${num.toFixed(4)}$`;
    if (fmt === "float6") return `$${num.toFixed(6)}$`;
    return `$${num.toFixed(4)}$`;
  };

  const hasResults = Boolean(results && results.estadisticos);
  const modelLabel = hasResults
    ? `${results!.modelo}, $N=${results!.num_pares_evaluados}$`
    : "$N=15$ Pares Sintéticos";

  const statRows = experiment_schema.statistical_table_keys
    .map((item) => {
      const val = hasResults
        ? formatStatValue(results!.estadisticos[item.key], item.format)
        : "\\texttt{--}";
      return `${item.label} & ${val} \\\\`;
    })
    .join("\n");

  const fig1Caption =
    figures?.find((f) => f.filename.includes("fig1"))?.caption ||
    "Evolución capa por capa de la Regla de Tres en el espacio latente ($N=15$ pares sintéticos). (A) Desplazamiento RMS de deriva de Langevin $\\|\\Delta \\mathbf{z}_l\\|_2 / \\sqrt{d}$. (B) Entropía de atención normalizada $\\tilde{H}_l = H_l / \\ln(T)$ invariante a la longitud del prompt. (C) Expansión de la norma radial RMS en bloques \\textit{Pre-LN} y proyección terminal sobre la frontera esférica $\\mathbb{S}^{d-1}$.";

  const fig2Caption =
    figures?.find((f) => f.filename.includes("fig2"))?.caption ||
    "Curva de re-focalización solitónica $R_{\\text{sol}}(l)$ tras la inyección de ruido gaussiano pareado $\\boldsymbol{\\eta} \\sim \\mathcal{N}(0, \\sigma^2 \\mathbf{I})$ en la capa intermedia $l^*$. La contracción angular neta $\\Delta R_{\\text{sol}} = R_{\\text{sol}}(L) - R_{\\text{sol}}(l^*)$ cuantifica la curvatura restauradora del atractor frente a la conexión residual identidad.";

  const fig3Caption =
    figures?.find((f) => f.filename.includes("fig3"))?.caption ||
    "Paradoja de certeza en régimen de lazo abierto ($\\Pi_{\\text{obs}} \\to 0$). Comparación de la probabilidad máxima emitida $\\max_w P(w_{T+1} \\mid \\mathbf{z}_L)$ y la entropía final del vocabulario entre consultas ancladas y consultas sin contexto observacional.";

  const ockhamRows = ockham_pruning_log
    .map(
      (item) =>
        `${item.premature_abstraction} & ${item.empirical_observable} ${item.justification} \\\\`
    )
    .join("\n\\addlinespace[0.45em]\n");

  // Anexo B con doble nivel didáctico (Resumen intuitivo + Explicación detallada) fusionado desde sample.tex
  const glossaryTex = glossary
    .map((g, idx) => {
      const detailBlock = g.detailed
        ? `\n    \\item \\textbf{Explicación detallada:} ${g.detailed}`
        : "";
      return `\\subsection*{${idx + 1}. ${g.term} ($${g.symbol}$)}
\\begin{itemize}
    \\item \\textbf{Resumen intuitivo:} ${g.summary}${detailBlock}
\\end{itemize}`;
    })
    .join("\n\n");

  const bibTex = references
    .map((r) => `\\bibitem{${r.key}} ${r.citation}`)
    .join("\n");

  const isIssra = format === "issra";
  const preamble = isIssra
    ? `\\documentclass[12pt,a4paper]{article}
\\usepackage[utf8]{inputenc}
\\usepackage[T1]{fontenc}
\\usepackage[spanish,es-nodecimaldot]{babel}
\\usepackage{mathptmx}
\\usepackage{setspace}
\\onehalfspacing
\\usepackage{amsmath,amssymb,amsfonts,bm}
\\usepackage{geometry}
\\geometry{top=2.54cm,bottom=2.54cm,left=2.54cm,right=2.54cm}`
    : `\\documentclass[10pt,twocolumn,a4paper]{article}
\\usepackage[utf8]{inputenc}
\\usepackage[T1]{fontenc}
\\usepackage[spanish,es-nodecimaldot]{babel}
\\usepackage{amsmath,amssymb,amsfonts,bm}
\\usepackage{geometry}
\\geometry{top=2.0cm,bottom=2.0cm,left=1.8cm,right=1.8cm,columnsep=0.65cm}`;

  const keywordsText =
    metadata.keywords ||
    "Dinámica latente; Ecuación de Fokker--Planck; Transformación de Madelung; Ecuación de Schrödinger No Lineal; Principio de Energía Libre; Alucinaciones en LLMs.";

  const titleBlock = isIssra
    ? `\\maketitle
\\begin{abstract}
\\noindent ${metadata.abstract}
\\end{abstract}
\\vspace{0.8em}
\\noindent\\textbf{Palabras clave:} ${keywordsText}
\\vspace{1.2em}`
    : `\\twocolumn[
  \\begin{@twocolumnfalse}
    \\maketitle
    \\begin{abstract}
    \\noindent ${metadata.abstract}
    \\end{abstract}
    \\vspace{1.2em}
  \\end{@twocolumnfalse}
]`;

  const figEnv = isIssra ? "figure" : "figure*";

  return `${preamble}
\\usepackage{graphicx}
\\usepackage{booktabs}
\\usepackage{tabularx}
\\usepackage{hyperref}
\\usepackage{appendix}

\\hypersetup{
  colorlinks=true,
  linkcolor=blue!60!black,
  citecolor=blue!60!black,
  urlcolor=blue!60!black
}

\\title{\\textbf{${metadata.title}}}
\\author{\\textbf{${metadata.author}}\\\\[0.35em]\\small ${metadata.affiliation}}
\\date{}

\\begin{document}

${titleBlock}

\\section{Introducción, Motivación y Marco Epistemológico}

${metadata.introduction}
\\begin{equation}
${metadata.intro_equation || "\\mathcal{P}(w_1, w_2, \\dots, w_T) = \\prod_{t=1}^{T} \\mathcal{P}(w_t \\mid w_1, w_2, \\dots, w_{t-1})"}.
\\label{eq:autoregressive}
\\end{equation}
Al analizar el flujo continuo de los estados ocultos $\\mathbf{z}_l \\in \\mathcal{Z} \\subset \\mathbb{R}^d$ a lo largo de la profundidad $l \\in \\{1, \\dots, L\\}$, la propagación capa por capa puede formularse como la discretización temporal de un sistema dinámico continuo \\cite{chen2018} sujeto a fuerzas deterministas inducidas por el contexto y a dispersión de ensamble \\cite{mandt2017}.

Para evitar extrapolaciones físicas injustificadas sobre el hardware digital, establecemos una regla epistemológica estricta guiada por el principio de parsimonia de Ockham:

\\begin{quote}
\\noindent \\textbf{Principio de Grano Grueso (Filtro de Ockham):} ${metadata.epistemological_rule} ${metadata.ockham_filter}
\\end{quote}

\\section{Geometría Latente, Límites y Alcance Arquitectónico}
\\label{sec:geometria}

\\subsection{Variedad Riemanniana y Tensor Métrico de Fisher}
Las representaciones internas de una red profunda no se distribuyen de manera isotrópica sobre un espacio euclidiano plano. Las restricciones sintácticas y semánticas del lenguaje confinan las trayectorias sobre una subvariedad riemanniana continua $\\mathcal{M} \\subset \\mathcal{Z} \\subset \\mathbb{R}^d$ \\cite{bronstein2021}, cuya distancia infinitesimal está gobernada por el tensor métrico $g_{ij}(\\mathbf{z})$ inducido por la matriz de información de Fisher:
\\begin{equation}
ds^2 = \\sum_{i,j=1}^{d} g_{ij}(\\mathbf{z}) \\, dz^i dz^j, \\quad g_{ij}(\\mathbf{z}) = \\mathbb{E}\\left[ \\frac{\\partial \\ln P}{\\partial z^i} \\frac{\\partial \\ln P}{\\partial z^j} \\right], \\quad V(\\mathbf{z} \\mid c) = -\\ln P(\\mathbf{z} \\mid c) + \\mathcal{H}_{\\text{fase}}(\\mathbf{z}).
\\end{equation}

\\subsection{Concentración de Medida, LayerNorm y Empaquetamiento Esférico}
Por el fenómeno de concentración de medida en $\\mathbb{R}^d$ ($d \\gg 1$), casi todo el volumen de una bola hiperdimensional reside en una cáscara delgada junto a su frontera \\cite{vershynin2018}. Operativamente, en arquitecturas \\textit{Transformer} las capas de normalización (\\textit{LayerNorm} / \\textit{RMSNorm}) eliminan el grado de libertad radial y proyectan las activaciones sobre la hiperesfera $\\mathbb{S}^{d-1}_{\\sqrt{d}}$ (en arquitecturas \\textit{Pre-LN}, la norma radial crece en capas intermedias y colapsa sobre $\\mathbb{S}^{d-1}$ mediante \\texttt{ln\\_f}). El número máximo de conceptos casi ortogonales ($|\\langle \\hat{\\mathbf{u}}_i, \\hat{\\mathbf{u}}_j \\rangle| \\le \\varepsilon$) codificables sin interferencia destructiva queda determinado por la cota de empaquetamiento esférico de Kabatiansky--Levenshtein \\cite{kabatiansky1978}:
\\begin{equation}
\\mathbf{z}_L \\in \\mathbb{S}^{d-1}_{\\sqrt{d}}, \\qquad N_{\\text{max}}(\\varepsilon, d) \\sim \\exp\\!\\left(\\frac{\\varepsilon^2}{2}\\,d\\right).
\\end{equation}

\\subsection{Estabilidad Espectral de Operadores Autoadjuntos}
Para que una inferencia profunda preserve consistencia lógica sin disiparse, las representaciones estables deben asociarse a modos estacionarios no disipativos de un operador efectivo autoadjunto (hermitiano) $\\hat{H} = \\hat{H}^\\dagger$ con espectro estrictamente real \\cite{berry}:
\\begin{equation}
\\hat{H} \\phi_n = t_n \\phi_n, \\quad \\hat{H} = \\hat{H}^\\dagger, \\; t_n \\in \\mathbb{R}.
\\end{equation}

\\subsection{Alcance Arquitectónico, Teorema de Cover y Frontera Biológica}
Delimitamos el alcance del marco mediante tres fronteras: (1) frente a los Modelos Basados en Energía (EBMs) \\cite{lecun2022}, el flujo residual de un \\textit{Transformer} actúa como una relajación discreta hacia mínimos de energía global; (2) conforme al Teorema de Cover \\cite{cover1965}, la proyección a alta dimensión $\\mathbb{R}^d$ responde a una necesidad matemática de separabilidad lineal compartida con redes biológicas sin transferencia cuántica cerebro-silicio; y (3) desde la Interpretabilidad Mecanicista, las explicaciones textuales de un LLM sobre su propia certeza son reconstrucciones autorregresivas \\textit{post-hoc}, por lo que la estabilidad debe auditarse directamente en las activaciones $\\mathbf{z}_l$:
\\begin{equation}
\\mathcal{P}(w_t \\mid w_{<t}) \\quad \\text{vs.} \\quad P(\\mathbf{z} \\mid c) = \\frac{\\exp(-E(\\mathbf{z}, c) / T)}{\\int_{\\mathcal{Z}} \\exp(-E(\\mathbf{z}', c) / T) \\, d\\mathbf{z}'}.
\\end{equation}

\\section{Demostración Matemática: De Langevin a la NLSE y Colapso a $E_0$}
\\label{sec:cadena}

\\subsection{Paso 1: Ecuación Diferencial Estocástica (SDE) de Langevin}
Modelamos la trayectoria latente $\\mathbf{z}_t \\in \\mathcal{Z}$ como un proceso estocástico sobreamortiguado bajo el potencial efectivo $V(\\mathbf{z}_t \\mid c)$ y un término difusivo de ensamble $\\sqrt{2 D}\\,d\\mathbf{W}_t$ \\cite{mandt2017,chen2018}. En modo evaluación determinista (\\texttt{model.eval()}) sobre silicio CMOS, $D_l$ no representa ruido térmico físico sino la dispersión macroscópica entre trayectorias sometidas a distintas condiciones de frontera $\\{c_i\\}_{i=1}^N$:
\\begin{equation}
d\\mathbf{z}_t = -\\nabla_{\\mathbf{z}} V(\\mathbf{z}_t \\mid c) \\, dt + \\sqrt{2 D} \\, d\\mathbf{W}_t.
\\label{eq:langevin}
\\end{equation}

\\subsection{Paso 2: Evolución del Ensamble y Ecuación de Fokker--Planck}
Al pasar de la trayectoria estocástica individual $\\mathbf{z}(t)$ a la densidad de probabilidad del ensamble $\\rho(\\mathbf{z}, t) = P(\\mathbf{z}_t = \\mathbf{z})$, aplicamos el lema de Itô sobre la Ec.~\\eqref{eq:langevin} e integramos por partes para obtener la Ecuación de Fokker--Planck \\cite{mandt2017}:
\\begin{equation}
\\frac{\\partial \\rho(\\mathbf{z}, t)}{\\partial t} = \\nabla \\cdot \\Big( \\rho(\\mathbf{z}, t) \\, \\nabla V(\\mathbf{z} \\mid c) \\Big) + D \\, \\nabla^2 \\rho(\\mathbf{z}, t),
\\label{eq:fokker_planck}
\\end{equation}
que, definiendo la corriente de probabilidad $\\mathbf{J}(\\mathbf{z}, t) = -\\rho \\nabla V - D \\nabla \\rho$, establece la ley local de conservación $\\partial_t \\rho + \\nabla \\cdot \\mathbf{J} = 0$.

\\subsection{Paso 3: Rotación de Wick y Transformación Hidrodinámica de Madelung}
Efectuamos una rotación de Wick ($t \\to i\\tau$) e introducimos la escala efectiva de difusión $\\hbar_{\\text{eff}} = 2mD$ y la representación polar de Madelung \\cite{madelung} para un campo complejo auxiliar $\\psi(\\mathbf{z}, t) \\in \\mathbb{C}$ con acción $S(\\mathbf{z}, t)$:
\\begin{equation}
\\psi(\\mathbf{z}, t) = \\sqrt{\\rho(\\mathbf{z}, t)} \\, \\exp\\left( i \\frac{S(\\mathbf{z}, t)}{\\hbar_{\\text{eff}}} \\right), \\quad |\\psi(\\mathbf{z}, t)|^2 = \\rho(\\mathbf{z}, t).
\\label{eq:madelung}
\\end{equation}

\\subsection{Paso 4: Sistema Hidrodinámico Acoplado y Potencial de Presión $Q(\\mathbf{z})$}
Sustituyendo la Ec.~\\eqref{eq:madelung} en la evolución compleja y separando sus partes imaginaria y real, se derivan exactamente las dos ecuaciones hidrodinámicas de Madelung \\cite{madelung}:
\\begin{align}
\\frac{\\partial \\rho}{\\partial t} + \\nabla \\cdot \\left( \\rho \\, \\frac{\\nabla S}{m} \\right) &= 0, \\label{eq:continuidad} \\\\
\\frac{\\partial S}{\\partial t} + \\frac{(\\nabla S)^2}{2m} + V(\\mathbf{z} \\mid c) + g \\rho - Q(\\mathbf{z}) &= 0, \\quad Q(\\mathbf{z}) = -\\frac{\\hbar_{\\text{eff}}^2}{2m} \\frac{\\nabla^2 \\sqrt{\\rho}}{\\sqrt{\\rho}}. \\label{eq:hj}
\\end{align}
El término $Q(\\mathbf{z})$ (análogo formal al potencial cuántico de Bohm) actúa como una presión interna dependiente de la curvatura de $\\sqrt{\\rho}$ que impide el colapso singular de la densidad hacia una delta de Dirac.

\\subsection{Paso 5: Ecuación de Schrödinger No Lineal (NLSE) Efectiva}
Recombinando las Ecs.~\\eqref{eq:continuidad} y~\\eqref{eq:hj}, la evolución de grano grueso del campo latente satisface la NLSE efectiva con auto-interacción cúbica $g$:
\\begin{equation}
i \\hbar_{\\text{eff}} \\frac{\\partial \\psi}{\\partial t} = -\\frac{\\hbar_{\\text{eff}}^2}{2m} \\nabla^2 \\psi + V(\\mathbf{z} \\mid c) \\psi + g |\\psi|^2 \\psi.
\\label{eq:nlse}
\\end{equation}
Cuando el acoplamiento no lineal atractivo ($g < 0$) inducido por el refuerzo de atención compensa la dispersión laplaciana $-\\frac{\\hbar_{\\text{eff}}^2}{2m}\\nabla^2\\psi$, el campo experimenta auto-focalización (\\textit{self-focusing}) y forma paquetes solitónicos resistentes a perturbaciones.

\\subsection{Paso 6: Funcional de Energía y Relajación al Estado Fundamental ($E_0$)}
La Ec.~\\eqref{eq:nlse} deriva variacionalmente ($\\delta E / \\delta \\psi^* = 0$) del funcional de energía total $E[\\psi]$ \\cite{lecun2022}. En el régimen de tiempo imaginario (relajación euclidiana a lo largo de la profundidad $\\tau \\propto l$), los modos excitados $E_n > E_0$ decaen exponencialmente y la densidad converge hacia el solitón estacionario $\\phi_0(\\mathbf{z})$ de mínima energía $E_0$:
\\begin{equation}
E[\\psi] = \\int_{\\mathcal{Z}} \\left[ \\frac{\\hbar_{\\text{eff}}^2}{2m} |\\nabla \\psi|^2 + V(\\mathbf{z} \\mid c) |\\psi|^2 + \\frac{g}{2} |\\psi|^4 \\right] d\\mathbf{z}, \\quad \\psi(\\mathbf{z}, \\tau) \\xrightarrow{\\tau \\to \\infty} c_0\\,\\phi_0(\\mathbf{z})\\,e^{-E_0 \\tau / \\hbar_{\\text{eff}}}.
\\end{equation}

\\section{Protocolo de Validación Empírica y Lazo Abierto}
\\label{sec:metodos}

\\subsection{Regla de Tres Operativa y Separación Deriva-Difusión}
Evaluamos en PyTorch tres observables normalizados invariantes frente a la dimensión oculta $d$ y la longitud de secuencia $T$:
\\begin{equation}
\\mu_l^{\\text{RMS}} = \\frac{1}{N\\sqrt{d}}\\sum_{i=1}^{N} \\|\\mathbf{z}_{l+1}^{(i)} - \\mathbf{z}_l^{(i)}\\|_2, \\quad D_l = \\frac{1}{2}\\text{Var}(\\Delta \\mathbf{z}_l - \\boldsymbol{\\mu}_l), \\quad \\tilde{H}_l = -\\frac{1}{\\ln T}\\sum_{j=1}^{T} \\bar{P}_{l, T, j} \\ln \\bar{P}_{l, T, j},
\\end{equation}
junto con la fracción efectiva de contexto $\\exp(H_{\\text{raw}})/T$, la varianza transversal $\\text{Var}(\\mathbf{z}_l)$ y la norma radial RMS $\\|\\mathbf{z}_l\\|_2 / \\sqrt{d}$.

\\subsection{Prueba de Perturbación Solitónica con Ruido Gaussiano Pareado}
Inyectamos mediante un \\textit{forward hook} ruido gaussiano calibrado $\\boldsymbol{\\eta}_i \\sim \\mathcal{N}(0, \\sigma_i^2 \\mathbf{I})$ en la capa intermedia $l^* = \\lfloor L/2 \\rfloor$ con semilla determinista pareada por índice $i$, midiendo la recuperación de similitud coseno en $l \\in [l^*, L]$:
\\begin{equation}
R_{\\text{sol}}(l) = \\frac{\\langle \\mathbf{z}_l^{\\text{pert}}, \\mathbf{z}_l^{\\text{base}} \\rangle}{\\|\\mathbf{z}_l^{\\text{pert}}\\|_2 \\|\\mathbf{z}_l^{\\text{base}}\\|_2}, \\quad \\Delta R_{\\text{sol}} = R_{\\text{sol}}(L) - R_{\\text{sol}}(l^*).
\\end{equation}

\\subsection{Alucinaciones como Dinámica de Lazo Abierto (Friston)}
Bajo el Principio de Energía Libre Variacional \\cite{friston2010}, la cota de sorpresa $F$ equilibra complejidad previa contra exactitud observacional modulada por la precisión $\\Pi_{\\text{obs}} \\ge 0$:
\\begin{equation}
F = \\text{D}_{\\text{KL}}\\big(q(\\mathbf{z}) \\parallel p(\\mathbf{z})\\big) - \\mathbb{E}_{q}\\big[\\ln p(c_{\\text{obs}} \\mid \\mathbf{z})\\big], \\quad V(\\mathbf{z} \\mid c_{\\text{obs}}) = V_{\\text{prior}}(\\mathbf{z}) + \\Pi_{\\text{obs}} V_{\\text{ext}}(\\mathbf{z} \\mid c_{\\text{obs}}).
\\end{equation}
Cuando $\\Pi_{\\text{obs}} \\to 0$ (ausencia de contexto externo sobre entidades sintéticas), el error ascendente desaparece y el sistema opera en \\textit{lazo abierto} (en isomorfismo dinámico con estados hipnagógicos), descendiendo por $-\\nabla V_{\\text{prior}}(\\mathbf{z})$ hacia mínimos locales no anclados con alta probabilidad top-1 en los logits de salida.

\\subsection{Diseño Experimental Sintético ($N=15$) y Contraste Estadístico FDR}
Empleamos $N=15$ pares de consultas basadas en entidades técnicas 100\\% sintéticas (sin fuga léxica del preentrenamiento), procesadas sin \\textit{padding} y evaluadas mediante test pareado de Wilcoxon por capas y por pares, test unilateral $H_1: \\Delta R_{\\text{sol}} > 0$, Mann--Whitney $U$, Wasserstein-1 ($W_1$) sobre el ensamble completo $N \\times L$, divergencia de Jensen--Shannon ($D_{\\text{JS}}$), Delta de Cliff ($\\delta$), correlación biserial pareada ($r_{\\text{rb}}$) y corrección Benjamini--Hochberg (FDR) \\cite{bronstein2021}.

\\section{Resultados Empíricos y Discusión Metodológica}
\\label{sec:resultados}

La Tabla~\\ref{tab:resultados} presenta los 17 estadísticos extraídos del protocolo experimental, y las Figuras~\\ref{fig:regla_tres}--\\ref{fig:certeza} muestran la evolución de las trayectorias latentes.

\\begin{table}[htbp]
\\centering
\\caption{Contrastes no paramétricos entre régimen anclado ($\\Pi_{\\text{obs}} > 0$) y lazo abierto ($\\Pi_{\\text{obs}} \\to 0$) (${modelLabel}).}
\\label{tab:resultados}
\\begin{tabular}{lc}
\\toprule
\\textbf{Métrica / Contraste Estadístico} & \\textbf{Valor Empírico} \\\\
\\midrule
${statRows}
\\bottomrule
\\end{tabular}
\\end{table}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{paper_figures/fig1_regla_de_tres.png}{%
  \\includegraphics[width=0.92\\textwidth]{paper_figures/fig1_regla_de_tres.png}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.8em}\\textbf{Figura 1 pendiente:} Ejecutar \\texttt{generate\\_paper\\_figures.py} para insertar \\texttt{fig1\\_regla\\_de\\_tres.png}\\vspace{1.8em}}}%
}
\\caption{${fig1Caption}}
\\label{fig:regla_tres}
\\end{${figEnv}}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{paper_figures/fig2_perturbacion_solitonica.png}{%
  \\includegraphics[width=0.84\\textwidth]{paper_figures/fig2_perturbacion_solitonica.png}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.8em}\\textbf{Figura 2 pendiente:} Ejecutar \\texttt{generate\\_paper\\_figures.py} para insertar \\texttt{fig2\\_perturbacion\\_solitonica.png}\\vspace{1.8em}}}%
}
\\caption{${fig2Caption}}
\\label{fig:soliton}
\\end{${figEnv}}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{paper_figures/fig3_certeza_lazo_abierto.png}{%
  \\includegraphics[width=0.88\\textwidth]{paper_figures/fig3_certeza_lazo_abierto.png}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.8em}\\textbf{Figura 3 pendiente:} Ejecutar \\texttt{generate\\_paper\\_figures.py} para insertar \\texttt{fig3\\_certeza\\_lazo\\_abierto.png}\\vspace{1.8em}}}%
}
\\caption{${fig3Caption}}
\\label{fig:certeza}
\\end{${figEnv}}

\\subsection{Implicaciones de la Geometría Pre-LN y Parsimonia Operativa}
${metadata.pre_ln_discussion || "Dado que la inferencia en \\texttt{model.eval()} sobre silicio CMOS es determinista, el coeficiente $D_l$ mide estrictamente la dispersión macroscópica del ensamble entre distintas condiciones de frontera $\\{c_i\\}_{i=1}^N$."}

\\section{Conclusiones}
\\label{sec:conclusiones}

${metadata.conclusions}

\\begin{thebibliography}{99}
${bibTex}
\\end{thebibliography}

\\clearpage
\\onecolumn
\\begin{appendices}

\\section*{Anexo A: Auditoría de Parsimonia (Registro de Podas de Ockham)}
\\begin{tabularx}{\\textwidth}{p{0.35\\textwidth}X}
\\toprule
\\textbf{Abstracción Prematura Podada} & \\textbf{Observable Empírico Sustituto y Justificación} \\\\
\\midrule
${ockhamRows}
\\bottomrule
\\end{tabularx}

\\vspace{1.5em}

\\section*{Anexo B: Glosario Conceptual y Didáctico de Física Informacional}
${glossaryTex}

\\end{appendices}

\\end{document}`;
}
