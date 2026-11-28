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

  let resultsTableTex = "";
  if (results && results.estadisticos) {
    const rows = experiment_schema.statistical_table_keys
      .map((item) => {
        const formatted = formatStatValue(results.estadisticos[item.key], item.format);
        return `${item.label} & ${formatted} \\\\`;
      })
      .join("\n");

    resultsTableTex = `\\subsection{Resultados Estadísticos Empíricos (${results.modelo}, $N=${results.num_pares_evaluados}$)}
\\begin{table}[htbp]
\\centering
\\caption{Contrastes no paramétricos entre régimen anclado ($\\Pi_{\\text{obs}} > 0$) y lazo abierto ($\\Pi_{\\text{obs}} \\to 0$).}
\\begin{tabular}{lc}
\\toprule
\\textbf{Métrica / Contraste Estadístico} & \\textbf{Valor Empírico} \\\\
\\midrule
${rows}
\\bottomrule
\\end{tabular}
\\end{table}`;
  }

  let figuresTex = "";
  if (figures && figures.length > 0) {
    figuresTex = figures
      .map(
        (fig) => `\\begin{figure*}[htbp]
\\centering
\\includegraphics[width=0.92\\textwidth]{paper_figures/${fig.filename}}
\\caption{${fig.caption}}
\\end{figure*}`
      )
      .join("\n\n");
  }

  const ockhamRows = ockham_pruning_log
    .map(
      (item) =>
        `${item.premature_abstraction} & ${item.empirical_observable} \\\\`
    )
    .join("\n");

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
\\usepackage[spanish,es-nodecimaldot]{babel}
\\usepackage{amsmath,amssymb,amsfonts}
\\usepackage{geometry}
\\geometry{top=2.0cm,bottom=2.0cm,left=1.8cm,right=1.8cm}
\\usepackage{graphicx}
\\usepackage{booktabs}
\\usepackage{hyperref}
\\usepackage{appendix}

\\title{\\textbf{${metadata.title}}}
\\author{\\textbf{${metadata.author}}\\\\[0.4em]\\small ${metadata.affiliation}}
\\date{}

\\begin{document}

\\twocolumn[
  \\begin{maketitle}
    \\begin{abstract}
    ${metadata.abstract}
    \\vspace{1em}
    \\end{abstract}
  \\end{maketitle}
]

\\section{Introducción y Marco Epistemológico}
${metadata.introduction}

\\textbf{Principio de Grano Grueso (Filtro de Ockham):} ${metadata.epistemological_rule}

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
\\section*{Anexo A: Auditoría de Parsimonia (Podas de Ockham)}
\\begin{tabular}{p{0.38\\textwidth}p{0.56\\textwidth}}
\\toprule
\\textbf{Abstracción Prematura Podada} & \\textbf{Observable Empírico Sustituto} \\\\
\\midrule
${ockhamRows}
\\bottomrule
\\end{tabular}

\\section*{Anexo B: Glosario Técnico de Física Informacional}
\\begin{itemize}
${glossaryTex}
\\end{itemize}
\\end{appendices}

\\end{document}`;
}
