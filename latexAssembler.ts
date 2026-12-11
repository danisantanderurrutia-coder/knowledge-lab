export type ManuscriptFormat = "issra" | "twocolumn";
export type ManuscriptLang = "es" | "en";

export interface DerivationData {
  what_is_it: string;
  variables: Array<{ symbol: string; meaning: string }>;
  how_obtained: Array<{ step: string; math: string }>;
  historical_origin: string;
  empirical_counterpart: string;
  pytorch_sub_id?: string;
}

export interface SubSectionItem {
  id: string;
  title: string;
  bridge?: string;
  intuition: string;
  formal_definition: string;
  equation?: string;
  cite_keys?: string[];
  derivation?: DerivationData;
  subsubsections?: SubSectionItem[];
}

export interface DiscussionSection {
  id: string;
  title: string;
  body: string;
  equation?: string;
  cite_keys?: string[];
  derivation?: DerivationData;
}

export interface ResearchData {
  metadata: {
    lang?: ManuscriptLang;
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
    intro_continuation?: string;
    intro_roadmap?: string;
    results_narrative?: {
      intro: string;
      fig1_intro: string;
      fig2_intro: string;
      fig3_intro: string;
      multimodel_intro?: string;
      ablations_summary?: string;
      fig1_caption: string;
      fig2_caption: string;
      fig3_caption: string;
    };
    discussion_sections?: DiscussionSection[];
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
    lead?: string;
    subsections: SubSectionItem[];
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

const I18N = {
  es: {
    babel: "\\usepackage[spanish,es-nodecimaldot]{babel}",
    keywordsLabel: "Palabras clave:",
    secIntro: "Introducción",
    ockhamTitle: "Principio de Grano Grueso (Filtro de Ockham):",
    secResults: "Resultados",
    secDiscussion: "Discusión",
    secConclusions: "Conclusiones",
    tableCaption: (modelLabel: string) =>
      `Contrastes no paramétricos entre régimen anclado ($\\Pi_{\\text{obs}} > 0$) y lazo abierto ($\\Pi_{\\text{obs}} \\to 0$) (${modelLabel}).`,
    tableMetricCol: "Métrica / Contraste Estadístico",
    tableValCol: "Valor Empírico",
    defaultModelLabel: "$N=15$ Pares Sintéticos",
    figPending: (n: number, file: string) =>
      `\\textbf{Figura ${n} pendiente:} Ejecutar \\texttt{generate\\_paper\\_figures.py} para insertar \\texttt{${file}}`,
    appendixA: "Anexo A: Auditoría de Parsimonia (Registro de Podas de Ockham)",
    ockhamCol1: "Abstracción Prematura Podada",
    ockhamCol2: "Observable Empírico Sustituto y Justificación",
    appendixB: "Anexo B: Glosario Conceptual y Didáctico de Física Informacional",
    glossarySummary: "Resumen intuitivo:",
    glossaryDetail: "Explicación detallada:",
  },
  en: {
    babel: "\\usepackage[english]{babel}",
    keywordsLabel: "Keywords:",
    secIntro: "Introduction",
    ockhamTitle: "Coarse-Grained Principle (Ockham's Filter):",
    secResults: "Results",
    secDiscussion: "Discussion",
    secConclusions: "Conclusions",
    tableCaption: (modelLabel: string) =>
      `Non-parametric statistical contrasts between anchored ($\\Pi_{\\text{obs}} > 0$) and open-loop ($\\Pi_{\\text{obs}} \\to 0$) regimes (${modelLabel}).`,
    tableMetricCol: "Metric / Statistical Contrast",
    tableValCol: "Empirical Value",
    defaultModelLabel: "$N=15$ Synthetic Pairs",
    figPending: (n: number, file: string) =>
      `\\textbf{Figure ${n} pending:} Run \\texttt{generate\\_paper\\_figures.py} to insert \\texttt{${file}}`,
    appendixA: "Appendix A: Parsimony Audit (Ockham's Pruning Log)",
    ockhamCol1: "Pruned Premature Abstraction",
    ockhamCol2: "Empirical Substitute Observable and Justification",
    appendixB: "Appendix B: Conceptual and Didactic Glossary of Informational Physics",
    glossarySummary: "Intuitive summary:",
    glossaryDetail: "Detailed explanation:",
  },
} as const;

export function buildFullLatexManuscript(
  research: ResearchData,
  results?: Record<string, any> | null,
  figures?: Array<{ filename: string; caption: string }> | null,
  format: ManuscriptFormat = "issra",
  lang?: ManuscriptLang
): string {
  const effectiveLang: ManuscriptLang = lang || research.metadata.lang || "es";
  const t = I18N[effectiveLang];
  const { metadata, modules, ockham_pruning_log, experiment_schema, glossary, references } = research;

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
    : t.defaultModelLabel;

  const statRows = experiment_schema.statistical_table_keys
    .map((item) => {
      const val = hasResults
        ? formatStatValue(results!.estadisticos[item.key], item.format)
        : "\\texttt{--}";
      return `${item.label} & ${val} \\\\`;
    })
    .join("\n");

  const rn = metadata.results_narrative;
  const fig1Caption =
    figures?.find((f) => f.filename.includes("fig1"))?.caption || rn?.fig1_caption || "";
  const fig2Caption =
    figures?.find((f) => f.filename.includes("fig2"))?.caption || rn?.fig2_caption || "";
  const fig3Caption =
    figures?.find((f) => f.filename.includes("fig3"))?.caption || rn?.fig3_caption || "";

  const renderCite = (keys?: string[]) =>
    keys && keys.length ? ` \\cite{${keys.join(",")}}` : "";

  const renderEquation = (eq?: string, labelId?: string) => {
    if (!eq) return "";
    const labelLine = labelId ? `\n\\label{eq:${labelId}}` : "";
    return `\n\\begin{equation}\n${eq}${labelLine}\n\\end{equation}`;
  };

  const renderSub = (sub: SubSectionItem, level: "subsection" | "subsubsection"): string => {
    const cmd = level === "subsection" ? "\\subsection" : "\\subsubsection";
    const bridge = sub.bridge ? `${sub.bridge}\n\n` : "";
    const body = `${sub.formal_definition}${renderCite(sub.cite_keys)}`;
    const eqBlock = renderEquation(sub.equation, sub.id);
    const children = (sub.subsubsections || [])
      .map((child) => renderSub(child, "subsubsection"))
      .join("\n\n");
    return `${cmd}{${sub.title}}\n\\label{sec:${sub.id}}\n${bridge}${body}${eqBlock}${children ? `\n\n${children}` : ""}`;
  };

  const modulesTex = (modules || [])
    .map((mod) => {
      const lead = mod.lead ? `${mod.lead}\n\n` : "";
      const subs = (mod.subsections || [])
        .map((sub) => renderSub(sub, "subsection"))
        .join("\n\n");
      return `\\section{${mod.title}}\n\\label{sec:${mod.id}}\n\n${lead}${subs}`;
    })
    .join("\n\n");

  const discussionTex = (metadata.discussion_sections || [])
    .map(
      (sec) =>
        `\\subsection{${sec.title}}\n\\label{sec:${sec.id}}\n${sec.body}${renderCite(sec.cite_keys)}${renderEquation(sec.equation, sec.id)}`
    )
    .join("\n\n");

  const ockhamRows = ockham_pruning_log
    .map(
      (item) =>
        `${item.premature_abstraction} & ${item.empirical_observable} ${item.justification} \\\\`
    )
    .join("\n\\addlinespace[0.45em]\n");

  const glossaryTex = glossary
    .map((g, idx) => {
      const detailBlock = g.detailed
        ? `\n    \\item \\textbf{${t.glossaryDetail}} ${g.detailed}`
        : "";
      return `\\subsection*{${idx + 1}. ${g.term} ($${g.symbol}$)}
\\begin{itemize}
    \\item \\textbf{${t.glossarySummary}} ${g.summary}${detailBlock}
\\end{itemize}`;
    })
    .join("\n\n");

  const bibTex = references.map((r) => `\\bibitem{${r.key}} ${r.citation}`).join("\n");

  const isIssra = format === "issra";
  const preamble = isIssra
    ? `\\documentclass[12pt,a4paper]{article}
\\usepackage[utf8]{inputenc}
\\usepackage[T1]{fontenc}
${t.babel}
\\usepackage{mathptmx}
\\usepackage{setspace}
\\onehalfspacing
\\usepackage{amsmath,amssymb,amsfonts,bm}
\\usepackage{geometry}
\\geometry{top=2.54cm,bottom=2.54cm,left=2.54cm,right=2.54cm}`
    : `\\documentclass[10pt,twocolumn,a4paper]{article}
\\usepackage[utf8]{inputenc}
\\usepackage[T1]{fontenc}
${t.babel}
\\usepackage{amsmath,amssymb,amsfonts,bm}
\\usepackage{geometry}
\\geometry{top=2.0cm,bottom=2.0cm,left=1.8cm,right=1.8cm,columnsep=0.65cm}`;

  const titleBlock = isIssra
    ? `\\maketitle
\\begin{abstract}
\\noindent ${metadata.abstract}
\\end{abstract}
\\vspace{0.8em}
\\noindent\\textbf{${t.keywordsLabel}} ${metadata.keywords || ""}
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

  const tableRefIntro = (rn?.intro || "")
    .replace(/Tabla 1/g, "Tabla~\\ref{tab:resultados}")
    .replace(/Table 1/g, "Table~\\ref{tab:resultados}");
  const fig1RefIntro = (rn?.fig1_intro || "")
    .replace(/Tabla 1/g, "Tabla~\\ref{tab:resultados}")
    .replace(/Table 1/g, "Table~\\ref{tab:resultados}")
    .replace(/Figura 1/g, "Figura~\\ref{fig:regla_tres}")
    .replace(/Figure 1/g, "Figure~\\ref{fig:regla_tres}");
  const fig2RefIntro = (rn?.fig2_intro || "")
    .replace(/Figura 2/g, "Figura~\\ref{fig:soliton}")
    .replace(/Figure 2/g, "Figure~\\ref{fig:soliton}");
  const fig3RefIntro = (rn?.fig3_intro || "")
    .replace(/Figura 3/g, "Figura~\\ref{fig:certeza}")
    .replace(/Figure 3/g, "Figure~\\ref{fig:certeza}");
  const multimodelRefIntro = (rn?.multimodel_intro || "")
    .replace(/Tabla 2/g, "Tabla~\\ref{tab:multimodelo}")
    .replace(/Table 2/g, "Table~\\ref{tab:multimodelo}");
  const table2Caption =
    effectiveLang === "en"
      ? "Multi-model empirical comparison across three Transformer families ($N=15$ synthetic pairs, $\\sigma=0.5$)."
      : "Comparativa empírica multi-modelo en tres familias Transformer ($N=15$ pares sintéticos, $\\sigma=0.5$).";
  const table2Head =
    effectiveLang === "en"
      ? "\\textbf{Model} & \\textbf{Layers ($l^*$)} & \\textbf{Paired Drift $p_{\\text{FDR}}$ ($r_{\\text{rb}}$)} & \\textbf{$\\Delta R_{\\text{sol}}$ ($p_{\\text{FDR}}$)} & \\textbf{Top-1 (Anc / Open)} \\\\"
      : "\\textbf{Modelo} & \\textbf{Capas ($l^*$)} & \\textbf{Deriva $p_{\\text{FDR}}$ ($r_{\\text{rb}}$)} & \\textbf{$\\Delta R_{\\text{sol}}$ ($p_{\\text{FDR}}$)} & \\textbf{Top-1 (Anc / Abi)} \\\\";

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

\\section{${t.secIntro}}
\\label{sec:intro}

${metadata.introduction}
\\begin{equation}
${metadata.intro_equation || "\\mathcal{P}(w_1, w_2, \\dots, w_T) = \\prod_{t=1}^{T} \\mathcal{P}(w_t \\mid w_1, w_2, \\dots, w_{t-1})"}.
\\label{eq:autoregressive}
\\end{equation}

${metadata.intro_continuation || ""} \\cite{chen2018,mandt2017}

\\begin{quote}
\\noindent \\textbf{${t.ockhamTitle}} ${metadata.epistemological_rule} ${metadata.ockham_filter}
\\end{quote}

${metadata.intro_roadmap || ""}

${modulesTex}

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
\\IfFileExists{paper_figures/fig1_regla_de_tres.png}{%
  \\includegraphics[width=0.92\\textwidth]{paper_figures/fig1_regla_de_tres.png}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.8em}${t.figPending(1, "fig1\\_regla\\_de\\_tres.png")}\\vspace{1.8em}}}%
}
\\caption{${fig1Caption}}
\\label{fig:regla_tres}
\\end{${figEnv}}

${fig2RefIntro}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{paper_figures/fig2_perturbacion_solitonica.png}{%
  \\includegraphics[width=0.84\\textwidth]{paper_figures/fig2_perturbacion_solitonica.png}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.8em}${t.figPending(2, "fig2\\_perturbacion\\_solitonica.png")}\\vspace{1.8em}}}%
}
\\caption{${fig2Caption}}
\\label{fig:soliton}
\\end{${figEnv}}

${fig3RefIntro}

\\begin{${figEnv}}[htbp]
\\centering
\\IfFileExists{paper_figures/fig3_certeza_lazo_abierto.png}{%
  \\includegraphics[width=0.88\\textwidth]{paper_figures/fig3_certeza_lazo_abierto.png}%
}{%
  \\fbox{\\parbox{0.88\\textwidth}{\\centering\\vspace{1.8em}${t.figPending(3, "fig3\\_certeza\\_lazo\\_abierto.png")}\\vspace{1.8em}}}%
}
\\caption{${fig3Caption}}
\\label{fig:certeza}
\\end{${figEnv}}

${multimodelRefIntro}

\\begin{table}[htbp]
\\centering
\\caption{${table2Caption}}
\\label{tab:multimodelo}
\\begin{tabular}{lcccc}
\\toprule
${table2Head}
\\midrule
\\texttt{gpt2} & 12 (6) & $0.0002$ ($1.00$) & $+0.1056$ ($<0.0001$) & $0.141$ / $0.137$ \\\\
\\texttt{pythia-410m} & 24 (12) & $0.0958$ ($-0.58$) & $+0.0753$ ($<0.0001$) & $0.301$ / $0.194$ \\\\
\\texttt{Qwen2.5-0.5B} & 24 (12) & $0.0161$ ($0.78$) & $+0.0948$ ($<0.0001$) & $0.630$ / $0.437$ \\\\
\\bottomrule
\\end{tabular}
\\end{table}

${rn?.ablations_summary || ""}

\\section{${t.secDiscussion}}
\\label{sec:discusion}

${discussionTex}

\\section{${t.secConclusions}}
\\label{sec:conclusiones}

${metadata.conclusions}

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

\\end{appendices}

\\end{document}`;
}
