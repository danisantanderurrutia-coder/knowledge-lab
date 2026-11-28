export interface ResearchData {
  metadata: {
    title: string;
    author: string;
    affiliation: string;
    epistemological_rule: string;
    ockham_filter: string;
    abstract: string;
    introduction: string;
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
    term: string;
    symbol: string;
    summary: string;
  }>;
  references: Array<{
    key: string;
    citation: string;
  }>;
}

const DEFAULT_PAPER_FIGURES = [
  {
    filename: "fig1_regla_de_tres.png",
    caption:
      "Evolución capa por capa de la Regla de Tres en el espacio latente ($N=15$ pares sintéticos). (A) Desplazamiento RMS de deriva de Langevin $\\|\\Delta \\mathbf{z}_l\\|_2 / \\sqrt{d}$. (B) Entropía de atención normalizada $\\tilde{H}_l = H_l / \\ln(T)$ invariante a la longitud del prompt. (C) Expansión de la norma radial RMS en bloques \\textit{Pre-LN} y proyección terminal sobre la frontera esférica $\\mathbb{S}^{d-1}$.",
  },
  {
    filename: "fig2_perturbacion_solitonica.png",
    caption:
      "Curva de re-focalización solitónica $R_{\\text{sol}}(l)$ tras la inyección de ruido gaussiano pareado $\\boldsymbol{\\eta} \\sim \\mathcal{N}(0, \\sigma^2 \\mathbf{I})$ en la capa intermedia $l^*$. La contracción angular neta $\\Delta R_{\\text{sol}} = R_{\\text{sol}}(L) - R_{\\text{sol}}(l^*)$ cuantifica la curvatura restauradora del atractor frente a la conexión residual identidad.",
  },
  {
    filename: "fig3_certeza_lazo_abierto.png",
    caption:
      "Paradoja de certeza en régimen de lazo abierto ($\\Pi_{\\text{obs}} \\to 0$). Comparación de la probabilidad máxima emitida $\\max_w P(w_{T+1} \\mid \\mathbf{z}_L)$ y la entropía final del vocabulario entre consultas ancladas y consultas sin contexto observacional.",
  },
];

export function buildFullLatexManuscript(
  research: ResearchData,
  results?: Record<string, any> | null,
  figures?: Array<{ filename: string; caption: string }> | null
): string {
  const { metadata, modules, ockham_pruning_log, experiment_schema, glossary, references } = research;

  const formatStatValue = (val: any, fmt: string): string => {
    if (val === undefined || val === null) return "--";
    const num = Number(val);
    if (Number.isNaN(num)) return String(val);
    if (fmt === "p_value") return num < 0.0001 ? "$< 0.0001$" : `$${num.toFixed(4)}$`;
    if (fmt === "float6") return `$${num.toFixed(6)}$`;
    return `$${num.toFixed(4)}$`;
  };

  const modulesTex = modules
    .map((mod) => {
      const subsTex = mod.subsections
        .map((sub) => {
          const cites =
            sub.cite_keys && sub.cite_keys.length > 0
              ? ` \\cite{${sub.cite_keys.join(",")}}`
              : "";
          return `\\subsection{${sub.title}}
${sub.formal_definition}${cites}
\\begin{equation}
${sub.equation}
\\end{equation}`;
        })
        .join("\n\n");
      return `\\section{${mod.title}}\n\n${subsTex}`;
    })
    .join("\n\n");

  const rows = experiment_schema.statistical_table_keys
    .map((item) => {
      const val = results?.estadisticos?.[item.key];
      const formatted = formatStatValue(val, item.format);
      return `${item.label} & ${formatted} \\\\`;
    })
    .join("\n");

  const modelLabel = results?.modelo || "Pendiente de ejecución";
  const nPairs = results?.num_pares_evaluados || 15;

  const resultsTableTex = `\\section{Resultados Empíricos y Discusión Metodológica}
\\begin{table}[htbp]
\\centering
\\caption{Contrastes no paramétricos entre régimen anclado ($\\Pi_{\\text{obs}} > 0$) y lazo abierto ($\\Pi_{\\text{obs}} \\to 0$) en ${modelLabel} ($N=${nPairs}$).}
\\begin{tabular}{lc}
\\toprule
\\textbf{Métrica / Contraste Estadístico} & \\textbf{Valor Empírico} \\\\
\\midrule
${rows}
\\bottomrule
\\end{tabular}
\\end{table}

\\subsection{Implicaciones de la Geometría Pre-LN y Parsimonia Operativa}
Dado que la inferencia en modo evaluación (\\texttt{model.eval()}) es determinista sobre silicio CMOS, $D_l$ mide estrictamente la varianza transversal entre trayectorias sometidas a distintas condiciones de frontera $\\{c_i\\}_{i=1}^N$. El contraste entre $\\Delta R_{\\text{sol}}^{\\text{anc}}$ y $\\Delta R_{\\text{sol}}^{\\text{abi}}$ verifica empíricamente si un atractor anclado por evidencia externa posee mayor rigidez de restauración que un mínimo previo de $V_{\\text{prior}}(\\mathbf{z})$.`;

  const figsList = figures && figures.length > 0 ? figures : DEFAULT_PAPER_FIGURES;
  const figuresTex = figsList
    .map(
      (fig, idx) => `\\begin{figure*}[htbp]
\\centering
\\IfFileExists{paper_figures/${fig.filename}}{%
  \\includegraphics[width=0.90\\textwidth]{paper_figures/${fig.filename}}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.6em}\\textbf{Figura ${idx + 1} pendiente:} Ejecutar \\texttt{generate\\_paper\\_figures.py} para insertar \\texttt{${fig.filename.replace(/_/g, "\\_")}}\\vspace{1.6em}}}%
}
\\caption{${fig.caption}}
\\end{figure*}`
    )
    .join("\n\n");

  const ockhamRows = ockham_pruning_log
    .map(
      (item) =>
        `${item.premature_abstraction} & ${item.empirical_observable} ${item.justification} \\\\`
    )
    .join("\n\\addlinespace[0.5em]\n");

  const glossaryTex = glossary
    .map(
      (g) =>
        `\\item \\textbf{${g.term} ($${g.symbol}$):} ${g.summary}`
    )
    .join("\n");

  const bibTex = references
    .map((r) => `\\bibitem{${r.key}} ${r.citation}`)
    .join("\n");

  return `\\documentclass[10pt,twocolumn,a4paper]{article}
\\usepackage[utf8]{inputenc}
\\usepackage[T1]{fontenc}
\\usepackage[spanish,es-nodecimaldot]{babel}
\\usepackage{amsmath,amssymb,amsfonts,bm}
\\usepackage{geometry}
\\geometry{top=2.0cm,bottom=2.0cm,left=1.8cm,right=1.8cm,columnsep=0.65cm}
\\usepackage{graphicx}
\\usepackage{booktabs}
\\usepackage{tabularx}
\\usepackage{hyperref}
\\usepackage{appendix}

\\title{\\textbf{${metadata.title}}}
\\author{\\textbf{${metadata.author}}\\\\[0.35em]\\small ${metadata.affiliation}}
\\date{}

\\begin{document}

\\twocolumn[
  \\begin{@twocolumnfalse}
    \\maketitle
    \\begin{abstract}
    \\noindent ${metadata.abstract}
    \\end{abstract}
    \\vspace{1.2em}
  \\end{@twocolumnfalse}
]

\\section{Introducción, Motivación y Marco Epistemológico}
${metadata.introduction}

\\begin{equation}
\\mathcal{P}(w_1, w_2, \\dots, w_T) = \\prod_{t=1}^{T} \\mathcal{P}(w_t \\mid w_1, w_2, \\dots, w_{t-1}).
\\end{equation}

\\begin{quote}
\\noindent \\textbf{Principio de Grano Grueso (Filtro de Ockham):} ${metadata.epistemological_rule}
\\end{quote}

${modulesTex}

${resultsTableTex}

${figuresTex}

\\section{Conclusiones}
${metadata.conclusions}

\\begin{thebibliography}{99}
${bibTex}
\\end{thebibliography}

\\clearpage
\\onecolumn
\\begin{appendices}
\\section*{Anexo A: Auditoría de Parsimonia (Registro de Podas de Ockham)}
\\begin{tabularx}{\\textwidth}{p{0.36\\textwidth}X}
\\toprule
\\textbf{Abstracción Prematura Podada} & \\textbf{Observable Empírico Sustituto y Justificación} \\\\
\\midrule
${ockhamRows}
\\bottomrule
\\end{tabularx}

\\vspace{1.5em}

\\section*{Anexo B: Glosario Técnico de Física Informacional}
\\begin{itemize}
${glossaryTex}
\\end{itemize}
\\end{appendices}

\\end{document}`;
}
