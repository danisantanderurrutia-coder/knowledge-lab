# historical_milestones_data.py
# Base de datos curada de 25 hitos fundamentales de la historia de la física
# organizados en 5 Grandes Eras Paradigmáticas, con bloques documentales,
# crisis previa, experimento crucial, ecuaciones dobles, desglose de términos
# y conexión directa con las divisiones del laboratorio.

HISTORICAL_ERAS = [
    {
        "id": "all",
        "short": "Todas las Eras (25)",
        "title": "Panorama Completo · De Galileo a las Ondas Gravitacionales (1638 – 2015)",
        "span": "1638 – 2015",
        "desc": "Recorrido integral por las cinco grandes revoluciones paradigmáticas: mecánica clásica, física estadística y electromagnetismo, relatividad y cuántica, teoría cuántica de campos y sistemas complejos."
    },
    {
        "id": "era1",
        "short": "I · Revolución Clásica (1638–1831)",
        "title": "Era I · Revolución Clásica, Cálculo Variacional & Principio de Mínima Acción",
        "span": "1638 – 1831",
        "desc": "El nacimiento del método experimental cuantitativo, las leyes dinámicas universales de Newton, la reformulación analítica de Lagrange-Hamilton mediante la acción estacionaria y la génesis del concepto de campo con Faraday."
    },
    {
        "id": "era2",
        "short": "II · Termodinámica & Campos (1850–1898)",
        "title": "Era II · Termodinámica, Unificación Electromagnética & Mecánica Estadística",
        "span": "1850 – 1898",
        "desc": "La flecha del tiempo a través de la entropía de Clausius y Boltzmann, la síntesis de luz, electricidad y magnetismo en las ecuaciones de campo de Maxwell, y la apertura del mundo subatómico con el electrón y la radiactividad."
    },
    {
        "id": "era3",
        "short": "III · Relatividad & Cuántica (1900–1928)",
        "title": "Era III · Relatividad Espaciotemporal, Simetrías de Noether & Revolución Cuántica",
        "span": "1900 – 1928",
        "desc": "El derrumbe del determinismo clásico: el cuanto de acción de Planck, la geometrodinámica relativista de Einstein, el teorema profundo de simetrías de Noether, el álgebra cuántica de Heisenberg-Schrödinger y el espinor relativista de Dirac."
    },
    {
        "id": "era4",
        "short": "IV · Campos Cuánticos & QED (1935–1964)",
        "title": "Era IV · Entrelazamiento, Teoría Cuántica de Campos & Modelo Estándar",
        "span": "1935 – 1964",
        "desc": "De la paradoja de entrelazamiento EPR y la línea de mundo única de Wheeler a los diagramas e integrales de camino de Feynman en QED, las simetrías gauge no abelianas de Yang-Mills, el mecanismo de Higgs y las desigualdades de Bell."
    },
    {
        "id": "era5",
        "short": "V · Gravedad Cuántica & Complejidad (1974–2015)",
        "title": "Era V · Termodinámica de Agujeros Negros, Estructuras Disipativas & Ondas Gravitacionales",
        "span": "1974 – 2015",
        "desc": "La convergencia entre gravitación, termodinámica cuántica y teoría de la información en el horizonte de sucesos de Hawking, la física fuera del equilibrio de los sistemas vivos de Prigogine y la astronomía gravitacional de LIGO."
    }
]

HISTORICAL_MILESTONES = [
    # =========================================================================
    # ERA I: REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN (1638 - 1831)
    # =========================================================================
    {
        "id": "1638",
        "era_id": "era1",
        "era_name": "ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN",
        "short_title": "1638 · Galileo",
        "year": "1638",
        "author": "Galileo Galilei",
        "work": "Discorsi e Dimostrazioni Matematiche intorno a due nuove scienze",
        "category": "CINEMÁTICA EXPERIMENTAL & INVARIANZA INERCIAL",
        "institution": "Arcetri (Florencia) & Universidad de Padua · Italia",
        "collaborators": "Publicación en Leiden (Elzevir) · Interlocutores: Salviati, Sagredo y Simplicio",
        "image_url": "assets/milestones/1638.jpg",
        "image_caption": "Galileo Galilei retratado por Justus Sustermans (1636). Galería Uffizi, Florencia.",
        "primary_url": "https://archive.org/details/discorsiedimostr00gali",
        "primary_label": "Examinar Edición Príncipe de los 'Discorsi' de Galileo (1638, Leiden) ↗",
        "quote": "«La filosofía está escrita en ese grandísimo libro que tenemos abierto ante los ojos —quiero decir, el universo—, pero no se puede entender si antes no se aprende a entender la lengua y los caracteres en que está escrito. Está escrito en lengua matemática.»",
        "crisis_previa": "La física escolástica aristotélica sostenía que los cuerpos más pesados caen con velocidad proporcional a su peso y que todo movimiento horizontal requiere un motor continuo en contacto para no detenerse.",
        "summary": "Fundación de la física matemática experimental moderna. Galileo demuestra que en ausencia de resistencia del medio todos los cuerpos caen con idéntica aceleración constante independientemente de su masa, descubre la ley cuadrática del espacio recorrido ($s \\propto t^2$), descompone el movimiento parabólico en componentes ortogonales independientes y formula el principio de relatividad galileana.",
        "experimento_clave": "Planos inclinados de bronce pulido con campanas acústicas equidistantes y relojes de agua (clepsidras) para diluir la gravedad y medir con precisión de fracciones de pulso que las distancias recorridas en tiempos iguales siguen la progresión de los números impares $1, 3, 5, 7\\dots$",
        "equation": r"s(t) = v_0 t + \frac{1}{2} g t^2, \qquad \mathbf{x}' = \mathbf{x} - \mathbf{V}t, \quad \mathbf{a}' = \mathbf{a}",
        "equation_secondary": r"T_{\text{péndulo}} = 2\pi \sqrt{\frac{L}{g}}, \qquad y(x) = x \tan\theta - \frac{g}{2 v_0^2 \cos^2\theta} x^2",
        "eq_terms": [
            "s(t): Desplazamiento cinemático cuadrático bajo aceleración gravitatoria uniforme g",
            "x' = x - Vt: Transformación de coordenadas del Grupo de Galileo entre sistemas inerciales",
            "a' = a: Invarianza de las leyes dinámicas bajo traslaciones de velocidad uniforme"
        ],
        "eq_notes": "La invarianza inercial de Galileo (el experimento bajo cubierta de un navío en movimiento uniforme) constituye la primera simetría relativista de la historia de la física.",
        "legacy": "Abrió la vía directa a las leyes de Newton, estableció la equivalencia entre masa inercial y gravitatoria que inspiraría a Einstein tres siglos después e inauguró el método científico moderno.",
        "lab_connection": {
            "div": "latente",
            "label": "Ir a División 5 · Dinámica Latente (Péndulo y Conservación) →",
            "reason": "El péndulo físico descubierto por Galileo es precisamente el sistema hamiltoniano no lineal que integramos con redes neuronales simplécticas en la División 5."
        }
    },
    {
        "id": "1687",
        "era_id": "era1",
        "era_name": "ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN",
        "short_title": "1687 · Newton",
        "year": "1687",
        "author": "Sir Isaac Newton",
        "work": "Philosophiae Naturalis Principia Mathematica",
        "category": "MECÁNICA CLÁSICA & GRAVITACIÓN UNIVERSAL",
        "institution": "Trinity College, Universidad de Cambridge · Royal Society, Londres",
        "collaborators": "Impulsado y editado por Edmond Halley · Correspondencia con Robert Hooke y Gottfried Leibniz",
        "image_url": "assets/milestones/1687.jpg",
        "image_caption": "Sir Isaac Newton retratado por Sir Godfrey Kneller (1689). Trinity College, Cambridge.",
        "primary_url": "https://cudl.lib.cam.ac.uk/view/PR-ADV-B-00039-00001/1",
        "primary_label": "Examinar Manuscrito Original con Anotaciones de Newton (Cambridge Digital Library) ↗",
        "quote": "«No sé lo que puedo parecer al mundo, pero para mí mismo parece que sólo he sido como un niño jugando en la orilla del mar... mientras el gran océano de la verdad yacía todo sin descubrir ante mí.»",
        "crisis_previa": "Existía una fractura cosmológica total entre la física sublunar terrestre (caída de graves, rozamiento) y la astronomía celeste (las tres leyes empíricas de Kepler sobre órbitas elípticas planetarias), sin una causa dinámica común.",
        "summary": "Publicación cumbre de la Revolución Científica. Newton establece los tres axiomas del movimiento, inventa el cálculo diferencial e integral (método de las fluxiones) y demuestra geométrica y analíticamente que una fuerza central atractiva inversamente proporcional al cuadrado de la distancia produce necesariamente secciones cónicas keplerianas, unificando la caída de una manzana con la órbita de la Luna.",
        "experimento_clave": "Cálculo comparativo de la aceleración centrípeta lunar ($a_L \\approx 2.72 \\times 10^{-3}\\text{ m/s}^2$) frente a la gravedad terrestre en superficie ($g \\approx 9.81\\text{ m/s}^2$) a una distancia de $60$ radios terrestres: $g / a_L \\approx 3600 = 60^2$, junto al experimento del cubo giratorio de agua y la descomposición espectral de la luz blanca con prismas.",
        "equation": r"\mathbf{F} = \frac{d\mathbf{p}}{dt} = m\frac{d^2\mathbf{r}}{dt^2}, \qquad \mathbf{F}_{\text{grav}} = -G \frac{m_1 m_2}{r^2} \hat{\mathbf{r}}",
        "equation_secondary": r"\nabla^2 \Phi_{\text{grav}} = 4\pi G \rho(\mathbf{r}), \qquad r(\theta) = \frac{L^2 / (G M m^2)}{1 + e \cos\theta}",
        "eq_terms": [
            "p = mv: Cantidad de movimiento (momento lineal) cuya tasa temporal iguala la fuerza neta",
            "G: Constante de gravitación universal (6.674 × 10⁻¹¹ N·m²/kg²)",
            "Φ_grav: Potencial escalar gravitatorio gobernado por la ecuación elíptica de Poisson"
        ],
        "eq_notes": "Unificación exacta de la mecánica terrestre y la mecánica celeste bajo ecuaciones diferenciales ordinarias de segundo orden en tiempo absoluto.",
        "legacy": "Estableció el paradigma mecanicista determinista que gobernó la ciencia durante más de dos siglos y constituye el límite de campo débil y bajas velocidades ($v \\ll c$) de la Relatividad General.",
        "lab_connection": {
            "div": "optica",
            "label": "Ir a División 1 · Ecología y Óptica (Espectroscopía) →",
            "reason": "La descomposición espectral de la luz descubierta por Newton en su 'Opticks' fundamenta toda la espectroscopía de reflectancia foliar PROSPECT-SAIL."
        }
    },
    {
        "id": "1788",
        "era_id": "era1",
        "era_name": "ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN",
        "short_title": "1788 · Lagrange & Hamilton",
        "year": "1788",
        "author": "Joseph-Louis Lagrange & William Rowan Hamilton",
        "work": "Mécanique Analytique (1788) & On a General Method in Dynamics (1834)",
        "category": "CÁLCULO VARIACIONAL, ACCIÓN ESTACIONARIA & GEOMETRÍA SIMPLÉCTICA",
        "institution": "Académie des Sciences, París & Trinity College, Dublín",
        "collaborators": "Leonhard Euler, Pierre-Louis Moreau de Maupertuis, Carl Gustav Jacob Jacobi",
        "image_url": "assets/milestones/1788.jpg",
        "image_caption": "Joseph-Louis Lagrange (1736–1813), arquitecto de la mecánica analítica y el cálculo de variaciones.",
        "primary_url": "https://archive.org/details/mcaniqueanalyt00lagr",
        "primary_label": "Consultar 'Mécanique Analytique' de Lagrange (Edición Original de París, 1788) ↗",
        "quote": "«No se encontrarán figuras en esta obra. Los métodos que expongo no requieren ni construcciones ni razonamientos geométricos o mecánicos, sino únicamente operaciones algebraicas sujetas a una marcha regular y uniforme.»",
        "crisis_previa": "La formulación vectorial newtoniana exigía conocer todas las fuerzas de ligadura geométrica en coordenadas cartesianas, volviéndose intratable en sistemas multicuerpo con restricciones curvas o grados de libertad internos.",
        "summary": "Revolución variacional y geométrica de la física. En lugar de integrar fuerzas vectoriales locales instante a instante, la naturaleza selecciona globalmente aquella trayectoria en el espacio de configuración que hace estacionaria la integral funcional de Acción $\\mathcal{S}[q(t)]$. Hamilton transforma luego este sistema en un flujo de primer orden en el espacio de fases $(q_i, p_i)$ que preserva el volumen simpléctico (Teorema de Liouville).",
        "experimento_clave": "Resolución analítica del problema de la braquistócrona, las perturbaciones seculares planetarias de tres cuerpos y la analogía óptico-mecánica de Hamilton (donde las trayectorias mecánicas son rayos ortogonales a los frentes de onda de igual acción, anticipando directamente la mecánica ondulatoria de Schrödinger).",
        "equation": r"\delta \mathcal{S} = \delta \int_{t_1}^{t_2} L(q_i, \dot{q}_i, t)\,dt = 0 \implies \frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0",
        "equation_secondary": r"\dot{q}_i = \frac{\partial \mathcal{H}}{\partial p_i}, \quad \dot{p}_i = -\frac{\partial \mathcal{H}}{\partial q_i}, \qquad \frac{df}{dt} = \{f, \mathcal{H}\}_{\text{Poisson}} + \frac{\partial f}{\partial t}",
        "eq_terms": [
            "L = T - V: Función lagrangiana (exceso de energía cinética sobre energía potencial)",
            "S[q]: Funcional escalar de Acción con dimensiones de [Energía × Tiempo] (mismas que ħ)",
            "H(q,p) = Σ p_i q̇_i - L: Hamiltoniano generador de la evolución temporal en el espacio de fases"
        ],
        "eq_notes": "El principio de acción estacionaria δS = 0 y los corchetes de Poisson constituyen el puente estructural universal hacia la cuantización canónica y las integrales de camino de Feynman.",
        "legacy": "Toda la física teórica moderna —desde el Modelo Estándar de partículas y la Relatividad General (acción de Einstein-Hilbert) hasta las Redes Neuronales Hamiltonianas (HNN)— se formula mediante lagrangianos y hamiltonianos.",
        "lab_connection": {
            "div": "latente",
            "label": "Ir a División 5 · Dinámica Latente (Flujo Simpléctico) →",
            "reason": "El integrador simpléctico Störmer-Verlet de la División 5 preserva exactamente la estructura hamiltoniana de espacio de fases formulada por Lagrange y Hamilton."
        }
    },
    {
        "id": "1831",
        "era_id": "era1",
        "era_name": "ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN",
        "short_title": "1831 · Faraday",
        "year": "1831",
        "author": "Michael Faraday",
        "work": "Experimental Researches in Electricity",
        "category": "INDUCCIÓN ELECTROMAGNÉTICA & TEORÍA FÍSICA DE CAMPOS",
        "institution": "Royal Institution of Great Britain, Londres · Inglaterra",
        "collaborators": "Humphry Davy, William Whewell, joven James Clerk Maxwell",
        "image_url": "assets/milestones/1831.jpg",
        "image_caption": "Michael Faraday en su laboratorio de la Royal Institution sosteniendo una barra de vidrio pesado para rotación magneto-óptica.",
        "primary_url": "https://royalsocietypublishing.org/doi/10.1098/rstl.1832.0006",
        "primary_label": "Leer 'Experimental Researches in Electricity' en Philosophical Transactions (1832) ↗",
        "quote": "«Nada es demasiado maravilloso para ser verdad, si está de acuerdo con las leyes de la naturaleza; y en cosas como éstas, el experimento es la mejor prueba de tal acuerdo.»",
        "crisis_previa": "Desde el descubrimiento de Ørsted (1820) se sabía que una corriente eléctrica desvía una aguja magnética, pero nadie lograba el efecto recíproco (generar electricidad a partir del magnetismo) y la física seguía dominada por el dogma de la 'acción instantánea a distancia' en el vacío.",
        "summary": "Descubrimiento de la inducción electromagnética, el efecto magneto-óptico (rotación de Faraday de la polarización luminosa) y el diamagnetismo. Más importante aún: Faraday destierra la acción a distancia newtoniana e introduce la noción revolucionaria de **Campo Físico** —líneas de fuerza dotadas de tensión y energía real que llenan el espacio continuo.",
        "experimento_clave": "El anillo de hierro dulce con dos bobinas aisladas (29 de agosto de 1831): Faraday descubre que la corriente inducida no aparece con un campo magnético estático, sino exclusivamente durante la variación temporal transitoria del flujo magnético ($\\partial_t \\Phi_B$), y demuestra con un polarímetro que un campo magnético gira el plano de polarización de un haz de luz.",
        "equation": r"\mathcal{E}_{\text{ind}} = \oint_{\partial \Sigma} \mathbf{E} \cdot d\boldsymbol{\ell} = -\frac{d}{dt} \iint_{\Sigma} \mathbf{B} \cdot d\mathbf{A}",
        "equation_secondary": r"\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}, \qquad \theta_{\text{Faraday}} = \mathcal{V} \, B \, L",
        "eq_terms": [
            "E_ind: Fuerza electromotriz inducida a lo largo de un circuito cerrado ∂Σ",
            "Φ_B = ∫∫ B·dA: Flujo magnético que atraviesa la superficie abierta Σ",
            "∇ × E = -∂B/∂t: Forma diferencial local de la ley de Faraday-Lenz"
        ],
        "eq_notes": "El descubrimiento del efecto Faraday (1845) fue la primera evidencia experimental directa de la historia de que la luz y el electromagnetismo están íntimamente acoplados.",
        "legacy": "Hizo posible los generadores eléctricos, transformadores y motores que electrificaron la civilización, y entregó a Maxwell la intuición geométrica de las líneas de campo.",
        "lab_connection": {
            "div": "bioacustica",
            "label": "Ir a División 2 · Bioacústica (Transducción Piezoeléctrica) →",
            "reason": "La transducción electromecánica y el acoplamiento de campos fundamentan los sensores piezoeléctricos de banda ancha de la División 2."
        }
    },

    # =========================================================================
    # ERA II: TERMODINÁMICA, CAMPOS & MECÁNICA ESTADÍSTICA (1850 - 1898)
    # =========================================================================
    {
        "id": "1850",
        "era_id": "era2",
        "era_name": "ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA",
        "short_title": "1850 · Clausius",
        "year": "1850",
        "author": "Rudolf Clausius, Sadi Carnot & Lord Kelvin",
        "work": "Über die bewegende Kraft der Wärme & El Concepto de Entropía",
        "category": "TERMODINÁMICA CLÁSICA, IRREVERSIBILIDAD & FLECHA DEL TIEMPO",
        "institution": "Universidad de Berlín & ETH Zúrich · Alemania / Suiza",
        "collaborators": "Sadi Carnot (1824), William Thomson (Lord Kelvin), Hermann von Helmholtz, J. Willard Gibbs",
        "image_url": "assets/milestones/1850.jpg",
        "image_caption": "Rudolf Julius Emanuel Clausius (1822–1888), creador de la función de estado Entropía (S).",
        "primary_url": "https://onlinelibrary.wiley.com/doi/10.1002/andp.18652010702",
        "primary_label": "Consultar Memoria Original de Clausius sobre la Entropía en Annalen der Physik (1865) ↗",
        "quote": "«La energía del universo es constante. La entropía del universo tiende hacia un máximo.»",
        "crisis_previa": "Las ecuaciones de la mecánica newtoniana y lagrangiana son estrictamente simétricas bajo inversión temporal ($t \\to -t$). Sin embargo, en el mundo real el calor jamás fluye espontáneamente de un cuerpo frío a uno caliente y toda máquina térmica sufre pérdidas irreversibles.",
        "summary": "Formulación axiomática de la Primera y Segunda Ley de la Termodinámica. Clausius reconcilia el teorema de eficiencia máxima de Carnot con la equivalencia mecánica del calor de Joule-Mayer e introduce en 1865 una nueva función de estado fundamental llamada **Entropía** ($S$, del griego *τροπή*, transformación), cuya diferencial es exacta para ciclos reversibles pero estrictamente creciente en todo proceso natural irreversible.",
        "experimento_clave": "Ciclo termodinámico ideal de Carnot entre dos focos térmicos $(T_H, T_C)$ y experimentos calorimétricos de fricción de paletas de James Prescott Joule que fijaron el equivalente mecánico del calor ($4.184\\text{ J/cal}$).",
        "equation": r"dU = \delta Q - \delta W, \qquad dS \ge \frac{\delta Q}{T} \implies \Delta S_{\text{univ}} = \Delta S_{\text{sist}} + \Delta S_{\text{ent}} \ge 0",
        "equation_secondary": r"\eta_{\text{Carnot}} = 1 - \frac{T_C}{T_H}, \qquad dG = dH - T\,dS = V\,dP - S\,dT \le 0",
        "eq_terms": [
            "U: Energía interna total conservada del sistema termodinámico (1ª Ley)",
            "S: Entropía macroscópica que cuantifica la degradación irreversible del trabajo útil (2ª Ley)",
            "η_Carnot: Cota superior universal de eficiencia de cualquier motor térmico cíclico"
        ],
        "eq_notes": "La desigualdad de Clausius introduce por primera vez en la física fundamental una asimetría temporal intrínseca: la Flecha Termodinámica del Tiempo.",
        "legacy": "Cimiento de la ingeniería térmica, la fisicoquímica de equilibrios de fase (energía libre de Gibbs y potencial químico del agua en plantas) y la cosmología térmica.",
        "lab_connection": {
            "div": "optica",
            "label": "Ir a División 1 · Ecología (Termodinámica TSEB & Potencial Químico) →",
            "reason": "El ascenso de savia por gradiente de potencial químico (Ψ) y la partición de calor latente/sensible en la canopia son aplicaciones directas de las leyes de Clausius y Gibbs."
        }
    },
    {
        "id": "1865",
        "era_id": "era2",
        "era_name": "ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA",
        "short_title": "1865 · Maxwell",
        "year": "1865",
        "author": "James Clerk Maxwell",
        "work": "A Dynamical Theory of the Electromagnetic Field",
        "category": "ELECTROMAGNETISMO CLÁSICO & ÓPTICA ONDULATORIA",
        "institution": "King's College London & Laboratorio Cavendish, Cambridge · Reino Unido",
        "collaborators": "Michael Faraday, Heinrich Hertz (confirmación experimental 1887), Oliver Heaviside",
        "image_url": "assets/milestones/1865.jpg",
        "image_caption": "James Clerk Maxwell (c. 1870), fundador de la teoría electromagnética unificada y la teoría cinética de gases.",
        "primary_url": "https://royalsocietypublishing.org/doi/10.1098/rstl.1865.0008",
        "primary_label": "Leer Artículo Original en Philosophical Transactions of the Royal Society (1865) ↗",
        "quote": "«El acuerdo de los resultados parece demostrar que la luz y el magnetismo son afecciones de la misma sustancia, y que la luz es una perturbación electromagnética propagada a través del campo según leyes electromagnéticas.»",
        "crisis_previa": "La ley circuital de Ampère ($\\nabla \\times \\mathbf{B} = \\mu_0 \\mathbf{J}$) violaba la conservación de la carga eléctrica ($\\nabla \\cdot \\mathbf{J} + \\partial_t \\rho = 0$) cuando se aplicaba a circuitos con condensadores en proceso de carga, y la naturaleza física de las ondas luminosas de Fresnel y Young era un misterio.",
        "summary": "La mayor síntesis unificadora del siglo XIX: electricidad, magnetismo y óptica se funden en una sola entidad. Maxwell añade el término de **corriente de desplazamiento** ($\\mu_0 \\varepsilon_0 \\partial_t \\mathbf{E}$) a la ley de Ampère para restaurar la continuidad de la carga. Al acoplar las ecuaciones en el vacío, descubre que los campos transversales $\\mathbf{E}$ y $\\mathbf{B}$ satisfacen una ecuación de onda hiperbólica cuya velocidad $c = 1/\\sqrt{\\mu_0 \\varepsilon_0}$ coincide exactamente con la velocidad medida de la luz.",
        "experimento_clave": "Comparación metrológica entre unidades electrostáticas y electromagnéticas de carga (experimento de Weber y Kohlrausch) y la generación y recepción de ondas de radio en el laboratorio por Heinrich Hertz en 1887.",
        "equation": r"\nabla \cdot \mathbf{E} = \frac{\rho}{\varepsilon_0}, \quad \nabla \cdot \mathbf{B} = 0, \quad \nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}, \quad \nabla \times \mathbf{B} = \mu_0 \mathbf{J} + \mu_0 \varepsilon_0 \frac{\partial \mathbf{E}}{\partial t}",
        "equation_secondary": r"\nabla^2 \mathbf{E} - \frac{1}{c^2}\frac{\partial^2 \mathbf{E}}{\partial t^2} = 0, \qquad c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} \approx 2.9979 \times 10^8\text{ m/s}",
        "eq_terms": [
            "ε_0, μ_0: Permitividad eléctrica y permeabilidad magnética del vacío libre",
            "μ_0 ε_0 ∂E/∂t: Corriente de desplazamiento de Maxwell que permite ondas autopropagadas",
            "c: Velocidad invariante de propagación de la radiación electromagnética en el vacío"
        ],
        "eq_notes": "Las ecuaciones de Maxwell ya eran implícitamente invariantes bajo transformaciones de Lorentz (y no de Galileo), conteniendo la semilla matemática de la Relatividad Especial.",
        "legacy": "Abrió todo el espectro electromagnético (radio, microondas, infrarrojo, rayos X), las telecomunicaciones modernas y el paradigma de las teorías de campo gauge.",
        "lab_connection": {
            "div": "optica",
            "label": "Ir a División 1 · Ecología y Óptica (Transferencia Radiativa) →",
            "reason": "La propagación de ondas electromagnéticas de Maxwell en medios dieléctricos estratificados es la base exacta del modelo óptico foliar PROSPECT."
        }
    },
    {
        "id": "1877",
        "era_id": "era2",
        "era_name": "ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA",
        "short_title": "1877 · Boltzmann",
        "year": "1877",
        "author": "Ludwig Eduard Boltzmann",
        "work": "Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der Wahrscheinlichkeitsrechnung",
        "category": "MECÁNICA ESTADÍSTICA, ENTROPÍA MICROSCÓPICA & TEORÍA DE LA INFORMACIÓN",
        "institution": "Universidad de Graz & Universidad de Viena · Austria",
        "collaborators": "James Clerk Maxwell, J. Willard Gibbs, Paul Ehrenfest · Opositores: Ernst Mach, Wilhelm Ostwald",
        "image_url": "assets/milestones/1877.jpg",
        "image_caption": "Ludwig Boltzmann (1844–1906), cuya fórmula S = k log W está grabada en su lápida en el Zentralfriedhof de Viena.",
        "primary_url": "https://www.biodiversitylibrary.org/item/121882#page/425/mode/1up",
        "primary_label": "Ver Memoria Original de Boltzmann en la Academia Imperial de Ciencias de Viena (1877) ↗",
        "quote": "«El segundo principio de la termodinámica puede reducirse a un cálculo de probabilidades: el sistema evoluciona desde estados de menor probabilidad hacia el estado más probable.»",
        "crisis_previa": "La escuela energetista positivista (Mach, Ostwald) negaba la existencia real de los átomos, y la paradoja de la reversibilidad de Loschmidt cuestionaba cómo dinámicas colisionales microscópicamente reversibles podían engendrar una Segunda Ley macroscópicamente irreversible.",
        "summary": "Puente supremo entre la mecánica microscópica y la termodinámica macroscópica. Boltzmann demuestra que la entropía $S$ de un macroestado no es un fluido misterioso, sino una medida logarítmica de la multiplicidad combinatoria $\\Omega$ (el volumen en el espacio de fases de todos los microestados atómicos compatibles con ese macroestado). La irreversibilidad surge estadísticamente de las condiciones iniciales de baja entropía.",
        "experimento_clave": "Deducción de la ecuación cinética de transporte de Boltzmann y el Teorema H ($dH/dt \\le 0$), cuya discretización combinatoria de niveles de energía en paquetes $\\epsilon$ en su memoria de 1877 fue copiada directamente por Max Planck en 1900 para deducir la ley del cuerpo negro.",
        "equation": r"S = k_B \ln \Omega = -k_B \sum_{i} p_i \ln p_i, \qquad p_i = \frac{1}{Z} \exp\left(-\frac{E_i}{k_B T}\right)",
        "equation_secondary": r"\frac{\partial f}{\partial t} + \mathbf{v}\cdot\nabla_{\mathbf{x}} f + \frac{\mathbf{F}}{m}\cdot\nabla_{\mathbf{v}} f = \left(\frac{\partial f}{\partial t}\right)_{\text{col}}, \qquad \frac{d\mathcal{H}_B}{dt} \le 0",
        "eq_terms": [
            "Ω (o W): Número de microestados cuánticos o volumen de espacio de fases accesible",
            "k_B: Constante universal de Boltzmann (1.380649 × 10⁻²³ J/K)",
            "p_i = e^(-E_i / k_B T) / Z: Distribución canónica de Boltzmann-Gibbs en equilibrio térmico"
        ],
        "eq_notes": "La expresión de Boltzmann-Gibbs S = -k_B Σ p_i ln p_i es matemáticamente isomorfa a la Entropía de Información de Claude Shannon (1948) y a la Energía Libre Variacional.",
        "legacy": "Fundamentó toda la física estadística, la física de semiconductores, la química cuántica, la teoría de la información de Shannon y el aprendizaje automático basado en energía (máquinas de Boltzmann).",
        "lab_connection": {
            "div": "informacional",
            "label": "Ir a División 3 · Campos Informacionales (Entropía & Shannon) →",
            "reason": "La entropía estadística de Boltzmann-Gibbs-Shannon es el núcleo matemático de la División 3 (Flujo Entrópico y Causalidad)."
        }
    },
    {
        "id": "1897",
        "era_id": "era2",
        "era_name": "ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA",
        "short_title": "1897 · Thomson",
        "year": "1897",
        "author": "Sir J.J. Thomson",
        "work": "Cathode Rays & The Discovery of the Subatomic Particle",
        "category": "FÍSICA ATÓMICA & MATERIA FUNDAMENTAL",
        "institution": "Laboratorio Cavendish, Universidad de Cambridge · Reino Unido",
        "collaborators": "Ernest Rutherford, Charles T. R. Wilson, Robert Millikan (carga elemental e)",
        "image_url": "assets/milestones/1897.jpg",
        "image_caption": "Sir Joseph John Thomson en el Laboratorio Cavendish junto a sus tubos de alto vacío de rayos catódicos.",
        "primary_url": "https://web.lemoyne.edu/~giunta/thomson1897.html",
        "primary_label": "Leer Publicación Original en Philosophical Magazine (Vol. 44, 1897) ↗",
        "quote": "«Como los rayos catódicos llevan una carga de electricidad negativa y son desviados por una fuerza electrostática como si estuvieran electrificados negativamente, la conclusión parece ineludible: son cargas transportadas por partículas de materia en un nuevo estado subdividido...»",
        "crisis_previa": "Desde Demócrito y John Dalton se postulaba que el átomo (*ἄτομος*, 'indivisible') era la unidad última e inmutable de la materia, mientras que la escuela alemana (Hertz, Lenard) creía que los rayos catódicos eran ondas en el éter porque no lograban desviarlos con campos eléctricos.",
        "summary": "Descubrimiento de la primera partícula elemental subatómica: el **electrón**. Logrando un vacío mucho más profundo en sus tubos de descarga para eliminar el apantallamiento iónico, Thomson desvía los rayos catódicos con campos eléctricos y magnéticos cruzados. Al medir su relación carga-masa ($e/m_e$), descubre que es universal (independiente del gas o metal del cátodo) y casi 2000 veces mayor que la del ion hidrógeno.",
        "experimento_clave": "Tubo de rayos catódicos con placas deflectoras electrostáticas internas y bobinas de Helmholtz externas: al equilibrar la fuerza eléctrica $eE$ con la fuerza magnética de Lorentz $evB$, midió la velocidad del haz $v = E/B$ y su deflexión parabólica.",
        "equation": r"\mathbf{F}_{\text{Lorentz}} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B}) = 0 \implies v = \frac{E}{B}, \qquad \frac{e}{m_e} = \frac{E}{B^2 r} \approx 1.7588 \times 10^{11}\text{ C/kg}",
        "equation_secondary": r"m_e = \frac{m_{\text{H}^+}}{1836.15} \approx 9.109 \times 10^{-31}\text{ kg}, \qquad e \approx 1.602 \times 10^{-19}\text{ C}",
        "eq_terms": [
            "F_Lorentz: Fuerza electromagnética total sobre una partícula cargada en movimiento",
            "e / m_e:Carga específica universal del electrón medida por deflexión cruzada",
            "r: Radio de curvatura ciclotrónica de la trayectoria bajo campo magnético puro"
        ],
        "eq_notes": "La universalidad absoluta de e/m_e para electrones extraídos de cualquier elemento químico planteó el enigma de la identidad cuántica que Wheeler intentaría resolver en 1940.",
        "legacy": "Demolió la indivisibilidad del átomo, abrió la física de partículas elementales, la espectrometría de masas y toda la ingeniería electrónica moderna.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (El Electrón de Wheeler-Dirac) →",
            "reason": "El corpúsculo descubierto por Thomson en 1897 es el protagonista absoluto de nuestra monografía sobre el Universo de un Solo Electrón en la División 4."
        }
    },
    {
        "id": "1898",
        "era_id": "era2",
        "era_name": "ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA",
        "short_title": "1898 · Marie Curie",
        "year": "1898",
        "author": "Marie Skłodowska-Curie & Pierre Curie",
        "work": "Sur une substance nouvelle radio-active, contenue dans la pechblende",
        "category": "FÍSICA NUCLEAR, RADIACTIVIDAD & TRANSMUTACIÓN CUÁNTICA",
        "institution": "ESPCI París & Universidad de la Sorbona · Francia",
        "collaborators": "Henri Becquerel, Ernest Rutherford, Irène Joliot-Curie",
        "image_url": "assets/milestones/1898.jpg",
        "image_caption": "Marie Skłodowska-Curie (1867–1934), única persona en la historia laureada con el Premio Nobel en Física (1903) y en Química (1911).",
        "primary_url": "https://gallica.bnf.fr/ark:/12148/bpt6k30833/f1215.item",
        "primary_label": "Leer Comunicación Original de Marie y Pierre Curie en Comptes Rendus de l'Académie des Sciences (1898) ↗",
        "quote": "«Nada en la vida debe ser temido, solamente comprendido. Ahora es el momento de comprender más, para que podamos temer menos.»",
        "crisis_previa": "Los elementos químicos se consideraban especies eternas e inmutables, y la emisión espontánea e inagotable de energía por las sales de uranio (observada por Becquerel en 1896) parecía violar frontalmente la ley de conservación de la energía.",
        "summary": "Acuñación del concepto de **radiactividad** y descubrimiento del Polonio y el Radio. Mediante mediciones electrómetricas de precisión extrema con una balanza de cuarzo piezoeléctrico inventada por Pierre Curie, Marie demuestra que la emisión de radiación es una **propiedad atómica intrínseca** (estrictamente proporcional al número de átomos e inmune a la temperatura, presión o estado químico), revelando que el núcleo atómico encierra una reserva colosal de energía y puede transmutarse espontáneamente.",
        "experimento_clave": "Fraccionamiento químico de toneladas de pechblenda de Joachimsthal guiado por el electrómetro piezoeléctrico de cuarzo compensado, detectando una actividad radiactiva 400 veces superior a la del uranio puro.",
        "equation": r"\frac{dN(t)}{dt} = -\lambda N(t) \implies N(t) = N_0 e^{-\lambda t}, \qquad t_{1/2} = \frac{\ln 2}{\lambda}",
        "equation_secondary": r"Q_{\alpha} = \left(m_X - m_Y - m_{\text{He}}\right)c^2, \qquad P_{\text{túnel}} \propto \exp\left(-2 \int_{r_1}^{r_2} \sqrt{\frac{2m}{\hbar^2}\big(V(r) - E\big)}\,dr\right)",
        "eq_terms": [
            "λ: Constante de desintegración probabilística por unidad de tiempo (proceso de Poisson sin memoria)",
            "t_{1/2}: Periodo de semidesintegración nuclear característico del isótopo",
            "Q_α = Δm c²: Energía liberada a partir del defecto de masa relativista por efecto túnel cuántico"
        ],
        "eq_notes": "La ley exponencial de desintegración radiactiva fue la primera manifestación experimental de un proceso físico gobernado por azar cuántico puro y no por causalidad determinista.",
        "legacy": "Fundó la física y química nuclear, la radioterapia oncológica, la geocronología radiométrica para datar la edad de la Tierra y preparó el descubrimiento del núcleo atómico de Rutherford.",
        "lab_connection": {
            "div": "bioacustica",
            "label": "Ir a División 2 · Bioacústica (Efecto Piezoeléctrico de los Curie) →",
            "reason": "El efecto piezoeléctrico descubierto por Pierre y Jacques Curie y empleado por Marie en su electrómetro es el principio físico de los sensores ultrasónicos de cavitación de la División 2."
        }
    },

    # =========================================================================
    # ERA III: RELATIVIDAD, SIMETRÍAS & REVOLUCIÓN CUÁNTICA (1900 - 1928)
    # =========================================================================
    {
        "id": "1900",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1900 · Planck",
        "year": "1900",
        "author": "Max Karl Ernst Ludwig Planck",
        "work": "Ueber das Gesetz der Energieverteilung im Normalspektrum",
        "category": "CUANTIZACIÓN DE LA ACCIÓN, CUERPO NEGRO & ESCALA DE PLANCK",
        "institution": "Universidad Friedrich-Wilhelms de Berlín & Physikalisch-Technische Reichsanstalt",
        "collaborators": "Heinrich Rubens, Ferdinand Kurlbaum, Wilhelm Wien, Albert Einstein",
        "image_url": "assets/milestones/1900.jpg",
        "image_caption": "Max Planck (1858–1947), padre de la teoría cuántica y descubridor de la constante fundamental h.",
        "primary_url": "https://onlinelibrary.wiley.com/doi/abs/10.1002/andp.19013090310",
        "primary_label": "Consultar Paper Fundacional en Annalen der Physik (Vol. 309, 1901) ↗",
        "quote": "«En resumen, puedo caracterizar todo el procedimiento como un acto de desesperación, ya que por naturaleza soy pacífico y contrario a toda aventura dudosa... pero había que encontrar una interpretación teórica a cualquier precio, por alto que fuera, salvo la inviolabilidad de las dos leyes de la termodinámica.»",
        "crisis_previa": "La física clásica (teorema de equipartición de Rayleigh-Jeans: $u(\\nu,T) \\propto \\nu^2 k_B T$) predecía que cualquier cavidad en equilibrio térmico debía emitir una potencia infinita en las altas frecuencias: la **Catástrofe Ultravioleta**.",
        "summary": "El nacimiento de la física cuántica (14 de diciembre de 1900). Para calcular la entropía $S = k_B \\ln \\Omega$ de los resonadores electromagnéticos de una cavidad, Planck se ve obligado a postular que la energía radiante no puede emitirse ni absorberse de forma continua, sino exclusivamente en paquetes discretos o **cuantos** de magnitud $\\epsilon = h\\nu$. Además, al combinar las constantes universales $(h, c, G, k_B)$, define las unidades naturales absolutas de longitud, tiempo y masa de Planck.",
        "experimento_clave": "Mediciones bolométricas de precisión en el infrarrojo lejano por Rubens y Kurlbaum en Berlín (octubre de 1900), que refutaron la ley exponencial de Wien a bajas frecuencias y encajaron con exactitud milimétrica en la fórmula de interpolación de Planck.",
        "equation": r"\epsilon = h\nu = \hbar\omega, \qquad u(\nu, T) = \frac{8\pi h \nu^3}{c^3} \frac{1}{\exp\left(\frac{h\nu}{k_B T}\right) - 1}",
        "equation_secondary": r"\ell_P = \sqrt{\frac{\hbar G}{c^3}} \approx 1.616 \times 10^{-35}\text{ m}, \qquad t_P = \sqrt{\frac{\hbar G}{c^5}} \approx 5.391 \times 10^{-44}\text{ s}",
        "eq_terms": [
            "h = 6.62607015 × 10⁻³⁴ J·s: Cuanto elemental de acción de Planck (ħ = h / 2π)",
            "1 / (e^(hν/k_B T) - 1): Factor estadístico de ocupación bosónica que suprime los modos UV",
            "ℓ_P, t_P: Longitud y tiempo de Planck donde gravitación relativista y mecánica cuántica convergen"
        ],
        "eq_notes": "Cuando hν ≪ k_B T la ley de Planck recupera Rayleigh-Jeans; cuando hν ≫ k_B T recupera la caída exponencial de Wien, integrando una energía total finita (ley de Stefan-Boltzmann u = aT⁴).",
        "legacy": "Inauguró la revolución cuántica, explicó la estabilidad de la materia, la radiación cósmica de fondo de microondas (CMB, cuerpo negro perfecto a 2.725 K) y fijó la frontera de la gravedad cuántica.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Cap. 2: Escala de Planck & GUP) →",
            "reason": "En el Capítulo 2 de la División 4 dispones del simulador interactivo en vivo del Microscopio de Planck y la curva GUP."
        }
    },
    {
        "id": "1905",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1905 · Einstein (RE)",
        "year": "1905",
        "author": "Albert Einstein",
        "work": "Zur Elektrodynamik bewegter Körper & Annus Mirabilis Papers",
        "category": "RELATIVIDAD ESPECIAL, CUANTO DE LUZ & ESPACIOTIEMPO DE MINKOWSKI",
        "institution": "Oficina Federal de la Propiedad Intelectual, Berna · Suiza",
        "collaborators": "Hendrik Antoon Lorentz, Henri Poincaré, Hermann Minkowski, Michele Besso",
        "image_url": "assets/milestones/1905.jpg",
        "image_caption": "Albert Einstein en Berna durante su Annus Mirabilis (1905), cuando publicó cuatro artículos que refundaron la física.",
        "primary_url": "https://einsteinpapers.press.princeton.edu/vol2-doc/311",
        "primary_label": "Ver Manuscrito en Digital Einstein Papers (Princeton University Press) ↗",
        "quote": "«La introducción de un 'éter luminífero' resultará superflua, en la medida en que la concepción que aquí se desarrollará no requerirá un 'espacio absolutamente en reposo' dotado de propiedades especiales.»",
        "crisis_previa": "Existía una incompatibilidad radical entre la mecánica de Newton (invariante bajo transformaciones de Galileo, donde las velocidades se suman $c' = c + v$) y la electrodinámica de Maxwell (donde la velocidad de la luz $c$ es una constante universal fija), agravada por el resultado nulo del interferómetro de Michelson-Morley (1887).",
        "summary": "En un solo año (*Annus Mirabilis*), Einstein: 1) Explica el efecto fotoeléctrico postulando que la propia luz está compuesta por cuantos corpusculares de energía $E=h\\nu$ (fotones); 2) Demuestra la realidad física de los átomos mediante la difusión estocástica del movimiento browniano; 3) Formula la **Relatividad Especial** a partir de dos axiomas (relatividad inercial e invarianza de $c$), demoliendo la simultaneidad absoluta; y 4) Deduce la equivalencia universal entre masa inercial y energía $E = mc^2$.",
        "experimento_clave": "Interferómetro de Michelson-Morley, efecto fotoeléctrico con potencial de frenado lineal en frecuencia $eV_0 = h\\nu - \\Phi$ (confirmado por Millikan en 1915) y dilatación temporal del tiempo de vida de muones relativistas.",
        "equation": r"ds^2 = \eta_{\mu\nu} dx^\mu dx^\nu = -c^2 dt^2 + dx^2 + dy^2 + dz^2, \qquad E^2 = (pc)^2 + (m_0 c^2)^2",
        "equation_secondary": r"t' = \gamma\left(t - \frac{vx}{c^2}\right), \quad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}, \qquad E_{\text{kin}}^{\text{foto}} = h\nu - \Phi_{\text{trabajo}}",
        "eq_terms": [
            "ds² = -c²dτ²: Intervalo espaciotemporal invariante de Lorentz en la variedad de Minkowski",
            "γ: Factor relativista de Lorentz que gobierna la dilatación del tiempo y contracción de longitudes",
            "E² = (pc)² + (m_0 c²)²: Relación de dispersión relativista energía-momento en el cono de luz"
        ],
        "eq_notes": "Hermann Minkowski reformuló en 1908 la teoría de Einstein como la geometría de un espacio-tiempo cuadridimensional pseudo-euclídeo con métrica η_μν = diag(-1, +1, +1, +1).",
        "legacy": "Cimiento de toda la física de altas energías, aceleradores de partículas, energía nuclear, células fotovoltaicas, láseres y sincronización de relojes atómicos GPS.",
        "lab_connection": {
            "div": "optica",
            "label": "Ir a División 1 · Ecología (Fotoquímica Cuántica & SIF) →",
            "reason": "La absorción de cuantos de luz (fotones de Einstein) por el centro de reacción del Fotosistema II es el punto de partida de la División 1."
        }
    },
    {
        "id": "1915",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1915 · Einstein (RG)",
        "year": "1915",
        "author": "Albert Einstein",
        "work": "Die Feldgleichungen der Gravitation",
        "category": "RELATIVIDAD GENERAL, GEOMETRÍA DE RIEMANN & GRAVITACIÓN",
        "institution": "Academia Prusiana de Ciencias & Instituto Kaiser Wilhelm, Berlín",
        "collaborators": "Marcel Grossmann, David Hilbert, Karl Schwarzschild, Arthur Eddington",
        "image_url": "assets/milestones/1915.jpg",
        "image_caption": "Albert Einstein retratado en 1921 por Ferdinand Schmutzer tras la confirmación de la deflexión estelar en el eclipse de 1919.",
        "primary_url": "https://einsteinpapers.press.princeton.edu/vol6-doc/244",
        "primary_label": "Consultar 'Las Ecuaciones de Campo' en Princeton Einstein Papers (Doc. 25, 1915) ↗",
        "quote": "«El espacio-tiempo le dice a la materia cómo moverse; la materia le dice al espacio-tiempo cómo curvarse.» (Síntesis geometrodinámica de John A. Wheeler)",
        "crisis_previa": "La ley gravitatoria de Newton postulaba acción instantánea a distancia ($c \\to \\infty$), violando la causalidad relativista, y era incapaz de explicar la anomalía secular de $43''$ de arco por siglo en la precesión del perihelio de Mercurio.",
        "summary": "La culminación de ocho años de lucha intelectual a partir del **Principio de Equivalencia** ('el pensamiento más feliz de mi vida': un observador en caída libre no siente su propio peso). Einstein identifica el campo gravitatorio con el tensor métrico $g_{\\mu\\nu}(x)$ de una variedad pseudoriemanniana curva: las partículas libres siguen geodésicas de curvatura y el tensor de Einstein $G_{\\mu\\nu}$ se acopla proporcionalmente al tensor de energía-momento $T_{\\mu\\nu}$.",
        "experimento_clave": "Cálculo exacto de los $43''$/siglo del perihelio de Mercurio (18 de noviembre de 1915) y la expedición de Arthur Eddington al eclipse solar del 29 de mayo de 1919 en la isla de Príncipe y Sobral, que midió la deflexión de la luz estelar $\\Delta \\theta = 4GM/(c^2 R_\\odot) \\approx 1.75''$ (el doble del valor newtoniano).",
        "equation": r"G_{\mu\nu} + \Lambda g_{\mu\nu} \equiv R_{\mu\nu} - \frac{1}{2} R g_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}",
        "equation_secondary": r"\frac{d^2 x^\mu}{d\tau^2} + \Gamma^\mu_{\alpha\beta} \frac{dx^\alpha}{d\tau} \frac{dx^\beta}{d\tau} = 0, \qquad R_S = \frac{2GM}{c^2}",
        "eq_terms": [
            "g_μν: Tensor métrico dinámico de 10 componentes independientes que define distancias y tiempos",
            "G_μν = R_μν - ½ R g_μν: Tensor de curvatura de Einstein con divergencia covariante nula (∇^μ G_μν = 0)",
            "T_μν: Tensor de energía-momento-tensiones de toda la materia y campos no gravitatorios"
        ],
        "eq_notes": "Un sistema acoplado de 10 ecuaciones en derivadas parciales hiperbólicas no lineales para la geometría dinámica del cosmos.",
        "legacy": "Predijo los agujeros negros (solución de Schwarzschild y Kerr), la expansión del universo (Friedmann-Lemaître), las lentes gravitacionales, el corrimiento al rojo gravitatorio y las ondas gravitacionales.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Horizonte de Schwarzschild & GUP) →",
            "reason": "El radio de Schwarzschild R_S = 2GM/c² deducido de las ecuaciones de Einstein de 1915 gobierna el colapso de la sonda en el simulador de Planck de la División 4."
        }
    },
    {
        "id": "1918",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1918 · Noether",
        "year": "1918",
        "author": "Amalie Emmy Noether",
        "work": "Invariante Variationsprobleme (Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen)",
        "category": "SIMETRÍAS CONTINUAS, GRUPOS DE LIE & LEYES DE CONSERVACIÓN",
        "institution": "Universidad de Gotinga · Alemania (invitada por David Hilbert y Felix Klein)",
        "collaborators": "David Hilbert, Felix Klein, Hermann Weyl, Albert Einstein",
        "image_url": "assets/milestones/1918.jpg",
        "image_caption": "Emmy Noether (1882–1935), calificada por Albert Einstein como «el genio matemático creativo más significativo desde que comenzó la educación superior de las mujeres».",
        "primary_url": "https://eudml.org/doc/59024",
        "primary_label": "Leer 'Invariante Variationsprobleme' en Göttinger Nachrichten (1918) ↗",
        "quote": "«Mis métodos son realmente métodos de trabajo y de pensamiento; por eso se han infiltrado en todas partes de forma anónima.»",
        "crisis_previa": "Al formular la Relatividad General en 1915, Hilbert y Einstein descubrieron con desconcierto que la conservación local ordinaria de la energía parecía fallar en un espaciotiempo curvo general, sin comprender por qué se conservan la energía, el momento o la carga.",
        "summary": "Uno de los teoremas más profundos y bellos de toda la ciencia. Emmy Noether demuestra dos teoremas fundamentales: **Primer Teorema** — A toda simetría diferenciable continua (grupo de Lie global de dimensión finita) de la Acción $\\mathcal{S}$ le corresponde biunívocamente una corriente conservada $\\partial_\\mu j^\\mu = 0$ y una carga constante en el tiempo; **Segundo Teorema** — Las simetrías locales de dimensión infinita (invarianza gauge y difeomorfismos) imponen identidades diferenciales exactas entre las ecuaciones de campo (identidades de Bianchi).",
        "experimento_clave": "Resolución matemática definitiva de la conservación de la energía en Relatividad General y unificación de todas las leyes de conservación de la física clásica y cuántica bajo la teoría de invariantes variacionales.",
        "equation": r"\delta \mathcal{S} = 0 \iff \partial_\mu j^\mu = 0, \qquad j^\mu = \frac{\partial \mathcal{L}}{\partial(\partial_\mu \phi_a)} \delta \phi_a - \mathcal{T}^\mu_{\ \nu} \delta x^\nu",
        "equation_secondary": r"\text{Traslación } t \implies E, \quad \text{Traslación } \mathbf{x} \implies \mathbf{p}, \quad \text{Rotación } SO(3) \implies \mathbf{L}, \quad \text{Fase } U(1) \implies Q",
        "eq_terms": [
            "j^μ: Cuadricorriente de Noether cuya divergencia cuadridimensional se anula sobre las soluciones (on-shell)",
            "T^μ_ν: Tensor canónico de energía-momento generado por invariancia bajo traslaciones espaciotemporales",
            "Fase U(1) → Q: La invariancia bajo rotación compleja del campo ψ → e^(iα)ψ conserva la carga eléctrica"
        ],
        "eq_notes": "El Teorema de Noether reveló que las leyes de conservación no son axiomas empíricos fortuitos, sino consecuencias geométricas necesarias de las simetrías del universo.",
        "legacy": "Pilar arquitectónico del Modelo Estándar de física de partículas ($SU(3)_C \\times SU(2)_L \\times U(1)_Y$), la gravitación y el diseño de arquitecturas de inteligencia artificial con sesgos inductivos físicos.",
        "lab_connection": {
            "div": "latente",
            "label": "Ir a División 5 · Dinámica Latente (Conservación de Noether en IA) →",
            "reason": "En la División 5 demostramos experimentalmente cómo una red neuronal estándar viola la simetría temporal de Noether (derivando la energía), mientras que una red simpléctica la conserva."
        }
    },
    {
        "id": "1926",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1926 · Schrödinger & Heisenberg",
        "year": "1926",
        "author": "Werner Heisenberg, Erwin Schrödinger & Max Born",
        "work": "Mecánica Matricial (1925) & Quantisierung als Eigenwertproblem (1926)",
        "category": "MECÁNICA CUÁNTICA NO RELATIVISTA, ÁLGEBRA DE OPERADORES & FUNCIÓN DE ONDA",
        "institution": "Universidad de Gotinga, Universidad de Zúrich & Instituto Niels Bohr, Copenhague",
        "collaborators": "Niels Bohr, Pascual Jordan, Wolfgang Pauli, Louis de Broglie",
        "image_url": "assets/milestones/1926.jpg",
        "image_caption": "Erwin Schrödinger (1887–1961), autor de la ecuación de evolución cuántica para la función de onda Ψ.",
        "primary_url": "https://onlinelibrary.wiley.com/doi/10.1002/andp.19263840404",
        "primary_label": "Consultar 'Quantisierung als Eigenwertproblem' de Schrödinger en Annalen der Physik (1926) ↗",
        "quote": "«Si vamos a tener que seguir soportando estos malditos saltos cuánticos, lamento haberme metido siquiera en la teoría cuántica.» — Erwin Schrödinger a Niels Bohr.",
        "crisis_previa": "El antiguo modelo atómico semiclásico de Bohr-Sommerfeld (1913) era un híbrido inconsistente que solo funcionaba para el átomo de hidrógeno, fracasando al predecir las intensidades espectrales, el átomo de helio o la dispersión aperiódica.",
        "summary": "En menos de doce meses nacen dos formulaciones aparentemente opuestas pero matemáticamente isomorfas de la nueva Mecánica Cuántica: Heisenberg, Born y Jordan reemplazan las coordenadas clásicas por matrices de observables no conmutativos ($[\\hat{x}, \\hat{p}] = i\\hbar$), mientras que Schrödinger —inspirado en las ondas de materia de Louis de Broglie ($\\lambda = h/p$)— deduce la ecuación diferencial en derivadas parciales para la función de onda $\\Psi(\\mathbf{r},t)$ en el espacio de Hilbert. Max Born aporta la regla probabilística $|\\Psi|^2$.",
        "experimento_clave": "Difracción de electrones en cristales de níquel por Davisson y Germer (1927) —que probó que las partículas materiales interfieren como ondas— y la deducción exacta del espectro discreto de autovalores del átomo de hidrógeno $E_n = -13.6\\text{ eV}/n^2$.",
        "equation": r"i\hbar \frac{\partial}{\partial t}\Psi(\mathbf{r}, t) = \hat{H}\Psi(\mathbf{r}, t) = \left(-\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})\right)\Psi(\mathbf{r}, t)",
        "equation_secondary": r"[\hat{x}_j, \hat{p}_k] = i\hbar \delta_{jk}, \qquad \Delta x \, \Delta p_x \ge \frac{\hbar}{2}, \qquad \rho_{\text{prob}}(\mathbf{r}, t) = |\Psi(\mathbf{r}, t)|^2",
        "eq_terms": [
            "Ψ(r,t): Amplitud de probabilidad compleja (vector de estado |Ψ⟩ en espacio de Hilbert L²)",
            "Ĥ = -ħ²/2m ∇² + V: Operador hamiltoniano autoadjunto cuyos autovalores son las energías cuantizadas",
            "[x̂, p̂] = iħ: Relación de conmutación canónica que impone el Principio de Incertidumbre de Heisenberg"
        ],
        "eq_notes": "La ecuación de Schrödinger es unitaria y determinista en la evolución de Ψ, pero intrínsecamente probabilística en el colapso proyectivo de la medición (regla de Born).",
        "legacy": "Explicó toda la tabla periódica de los elementos, el enlace químico covalente (Heitler-London, Pauling), el efecto túnel, los láseres, los transistores y la resonancia magnética.",
        "lab_connection": {
            "div": "optica",
            "label": "Ir a División 1 · Ecología (Excitones Cuánticos en Clorofila) →",
            "reason": "La transferencia coherente de excitones en las antenas de clorofila y los rendimientos cuánticos Φ_PSII y Φ_SIF se rigen por la ecuación de Schrödinger."
        }
    },
    {
        "id": "1927",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1927 · Solvay",
        "year": "1927",
        "author": "Quinta Conferencia Solvay (Bohr, Einstein, Curie, Dirac, Heisenberg)",
        "work": "Électrons et Photons: La Consagración de la Mecánica Cuántica",
        "category": "FUNDAMENTOS CUÁNTICOS, COMPLEMENTARIEDAD & DEBATE BOHR-EINSTEIN",
        "institution": "Instituto Internacional de Física Solvay, Bruselas · Bélgica",
        "collaborators": "29 participantes (17 Premios Nobel): Lorentz, Planck, Einstein, Bohr, Marie Curie, Dirac, Pauli, Born, Heisenberg, Schrödinger, De Broglie, Compton...",
        "image_url": "assets/milestones/1927.jpg",
        "image_caption": "La Quinta Conferencia Solvay en Bruselas (octubre de 1927), la fotografía científica más célebre de la historia (17 Premios Nobel).",
        "primary_url": "https://www.lorentz.leidenuniv.nl/history/solvay/solvay.html",
        "primary_label": "Ver Actas y Archivo Histórico de las Conferencias Solvay (Lorentz Institute) ↗",
        "quote": "«Dios no juega a los dados con el universo.» — Albert Einstein. «¡Einstein, deja de decirle a Dios lo que tiene que hacer con sus dados!» — Niels Bohr.",
        "crisis_previa": "Aunque el formalismo matemático cuántico ya predecía los espectros atómicos con éxito arrollador, existía una guerra epistemológica sobre su ontología: ¿es la función de onda $\\Psi$ una onda física real (Schrödinger), una guía piloto determinista (De Broglie) o una descripción probabilística completa e irreductible de la naturaleza (Bohr, Heisenberg)?",
        "summary": "El duelo intelectual más trascendental del siglo XX, presidido por H. A. Lorentz en Bruselas. Niels Bohr y Werner Heisenberg presentan la **Interpretación de Copenhague** (Principio de Complementariedad onda-corpúsculo e Incertidumbre $\\Delta x \\Delta p \\ge \\hbar/2$). Durante los desayunos y cenas en el Hotel Métropole, Einstein propone ingeniosos experimentos mentales de doble rendija con retroceso para violar la incertidumbre de Heisenberg, y Bohr los refuta cada noche utilizando la propia dilatación temporal gravitatoria de Einstein.",
        "experimento_clave": "El experimento mental de la doble rendija con obturador móvil y la 'caja de fotones' de Einstein colgada de una balanza de resorte: Bohr demostró que la incertidumbre en la posición dentro del campo gravitatorio induce una incertidumbre en el ritmo del reloj ($\\Delta T / T = g \\Delta x / c^2$) que restaura exactamente $\\Delta E \\Delta t \\ge \\hbar/2$.",
        "equation": r"\Delta x \, \Delta p_x \ge \frac{\hbar}{2}, \qquad \Delta E \, \Delta t \ge \frac{\hbar}{2}, \qquad \mathcal{V}^2 + \mathcal{D}^2 \le 1",
        "equation_secondary": r"\langle A \rangle = \operatorname{Tr}(\hat{\rho} \hat{A}), \qquad \sigma_A \sigma_B \ge \frac{1}{2}\big|\langle [\hat{A}, \hat{B}] \rangle\big|",
        "eq_terms": [
            "Δx Δp ≥ ħ/2: Límite cuántico fundamental de preparación y medición simultánea de variables conjugadas",
            "V² + D² ≤ 1: Dualidad de Englert-Greenberger entre visibilidad de interferencia (onda) y distinguibilidad de camino (partícula)",
            "ρ̂: Operador matriz de densidad introducido por Von Neumann y Landau en 1927"
        ],
        "eq_notes": "El debate Bohr-Einstein en Solvay 1927 sembró directamente la semilla de la paradoja EPR (1935), el teorema de Bell (1964) y la información cuántica moderna.",
        "legacy": "Consagró el marco operacional de la física cuántica moderna e impulsó el nacimiento de la óptica cuántica, la criptografía cuántica y los ordenadores cuánticos.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Incertidumbre de Heisenberg a Planck) →",
            "reason": "El Principio de Incertidumbre debatido en Solvay 1927 se extiende con correcciones gravitacionales (GUP) en el Capítulo 2 de la División 4."
        }
    },
    {
        "id": "1928",
        "era_id": "era3",
        "era_name": "ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA",
        "short_title": "1928 · Dirac",
        "year": "1928",
        "author": "Paul Adrien Maurice Dirac",
        "work": "The Quantum Theory of the Electron",
        "category": "MECÁNICA CUÁNTICA RELATIVISTA, ESPINORES & ANTIMATERIA",
        "institution": "St. John's College, Universidad de Cambridge · Reino Unido",
        "collaborators": "Wolfgang Pauli, Hermann Weyl, Carl David Anderson (descubrimiento experimental del positrón, 1932)",
        "image_url": "assets/milestones/1928.jpg",
        "image_caption": "Paul Dirac (Premio Nobel 1933 a los 31 años), titular de la Cátedra Lucasiana de Matemáticas en Cambridge (la misma de Newton).",
        "primary_url": "https://royalsocietypublishing.org/doi/10.1098/rspa.1928.0023",
        "primary_label": "Leer Artículo Original en Proceedings of the Royal Society A (1928) ↗",
        "quote": "«Mi ecuación era más inteligente que yo. Una ecuación hermosa que sea matemática y lógicamente coherente es más probable que sea correcta que una fea que encaje con datos experimentales preliminares.»",
        "crisis_previa": "La ecuación de Schrödinger no era invariante de Lorentz (derivada primera en $t$, derivada segunda en $\\mathbf{x}$), mientras que la ecuación relativista escalar de Klein-Gordon ($(\\Box + m^2)\\phi = 0$) producía densidades de probabilidad negativas y no explicaba el espín $1/2$ del electrón ni su factor giromagnético $g=2$.",
        "summary": "Triunfo supremo de la belleza matemática en la física. Buscando una ecuación de onda relativista lineal de primer orden tanto en tiempo como en espacio, Dirac factoriza el operador de d'Alembert introduciendo un álgebra de matrices $4\\times 4$ anticonmutativas ($\\gamma^\\mu$, álgebra de Clifford) que actúan sobre un **espinor de cuatro componentes** $\\psi(x)$. Sin haberlo introducido a mano, de la ecuación emergen automáticamente: 1) El espín intrínseco $S = \\hbar/2$; 2) El momento magnético anómalo $g=2$; 3) La estructura fina del hidrógeno; y 4) Dos componentes adicionales de frecuencia negativa que conducen a la predicción teórica de la **antimateria** (el positrón $e^+$).",
        "experimento_clave": "Descubrimiento experimental del positrón ($e^+$) en 1932 por Carl D. Anderson en una cámara de niebla de rayos cósmicos con campo magnético: una traza con idéntica relación masa-carga que el electrón pero curvándose en sentido opuesto.",
        "equation": r"(i\hbar \gamma^\mu \partial_\mu - m_e c)\psi(x) = 0, \qquad \{\gamma^\mu, \gamma^\nu\} = \gamma^\mu \gamma^\nu + \gamma^\nu \gamma^\mu = 2\eta^{\mu\nu}\mathbf{I}_4",
        "equation_secondary": r"j^\mu = \bar{\psi}\gamma^\mu \psi = (\psi^\dagger \psi, \, c\psi^\dagger \boldsymbol{\alpha}\psi), \qquad \partial_\mu j^\mu = 0, \qquad E = \pm \sqrt{(pc)^2 + (m_e c^2)^2}",
        "eq_terms": [
            "ψ(x) = (ψ_1, ψ_2, ψ_3, ψ_4)^T: Campo espinorial bispinor de Dirac (partícula spin ↑↓ y antipartícula spin ↑↓)",
            "γ^μ: Matrices de Dirac 4×4 que satisfacen el álgebra de Clifford del espaciotiempo de Minkowski",
            "j^μ = ψ̄γ^μψ: Cuadricorriente de probabilidad y carga con densidad j⁰ = ψ†ψ ≥ 0 estrictamente definida positiva"
        ],
        "eq_notes": "La existencia de las soluciones de energía negativa (-E_p) obligó a abandonar la mecánica cuántica de una sola partícula y fundar la Teoría Cuántica de Campos con creación y aniquilación de pares.",
        "legacy": "Predijo por primera vez en la historia la existencia de todo un espejo de materia (antimateria), fundamentó la tomografía médica por emisión de positrones (PET), los materiales de Dirac (grafeno) y todo el sector fermiónico del Modelo Estándar.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Cap. 3: Simulador de Dirac) →",
            "reason": "El Capítulo 3 de la División 4 incluye el simulador interactivo de fase espinorial de Dirac y la inversión temporal de la 4-corriente."
        }
    },

    # =========================================================================
    # ERA IV: TEORÍA CUÁNTICA DE CAMPOS & MODELO ESTÁNDAR (1935 - 1964)
    # =========================================================================
    {
        "id": "1935",
        "era_id": "era4",
        "era_name": "ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR",
        "short_title": "1935 · Paradoja EPR",
        "year": "1935",
        "author": "Albert Einstein, Boris Podolsky & Nathan Rosen",
        "work": "Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?",
        "category": "ENTRELAZAMIENTO CUÁNTICO, NO-SEPARABILIDAD & INFORMACIÓN CUÁNTICA",
        "institution": "Institute for Advanced Study (IAS), Princeton · Nueva Jersey, EE. UU.",
        "collaborators": "Erwin Schrödinger (quien acuñó el término 'Verschränkung' / Entrelazamiento en respuesta a EPR), Niels Bohr, David Bohm",
        "image_url": "assets/milestones/1935.jpg",
        "image_caption": "Albert Einstein en el Institute for Advanced Study de Princeton, donde formuló el argumento EPR en mayo de 1935.",
        "primary_url": "https://journals.aps.org/pr/abstract/10.1103/PhysRev.47.777",
        "primary_label": "Leer Artículo Original EPR en Physical Review 47, 777 (1935) ↗",
        "quote": "«Ninguna definición razonable de la realidad podría permitir que la realidad física en un sistema segundo dependa del proceso de medición llevado a cabo sobre el primer sistema, que no perturba al segundo de ninguna manera.»",
        "crisis_previa": "Einstein aceptaba la exactitud predictiva de la mecánica cuántica, pero rechazaba que la naturaleza fuera intrínsecamente aleatoria o no local ('acción fantasmal a distancia' / *spukhafte Fernwirkung*), buscando demostrar que la función de onda $\\Psi$ era una descripción estadística incompleta a la que le faltaban 'variables ocultas locales'.",
        "summary": "El artículo más citado y fecundo sobre los fundamentos de la realidad física. Einstein, Podolsky y Rosen consideran un par de partículas que han interactuado y se separan a distancias arbitrariamente grandes en un estado conjunto cuya función de onda no puede factorizarse ($|\\Psi_{AB}\\rangle \\neq |\\psi_A\\rangle \\otimes |\\psi_B\\rangle$). Demuestran que medir la posición (o el momento) de la partícula $A$ colapsa instantáneamente el estado de la partícula distante $B$, planteando una disyuntiva histórica: o bien existe **no-localidad cuántica** (no-separabilidad del estado), o bien la mecánica cuántica es incompleta.",
        "experimento_clave": "Reformulación de espín singlete de David Bohm (1951): $|\\Psi^-\\rangle = \\frac{1}{\\sqrt{2}}(|\\uparrow_A \\downarrow_B\\rangle - |\\downarrow_A \\uparrow_B\\rangle)$, donde la correlación cuántica de espines $E(\\mathbf{a},\\mathbf{b}) = -\\mathbf{a}\\cdot\\mathbf{b} = -\\cos\\theta_{ab}$ desafía toda explicación clásica.",
        "equation": r"|\Psi_{AB}\rangle = \frac{1}{\sqrt{2}}\Big(|\uparrow\rangle_A \otimes |\downarrow\rangle_B - |\downarrow\rangle_A \otimes |\uparrow\rangle_B\Big) \neq |\psi\rangle_A \otimes |\phi\rangle_B",
        "equation_secondary": r"\hat{\rho}_A = \operatorname{Tr}_B\big(|\Psi_{AB}\rangle\langle\Psi_{AB}|\big) = \frac{1}{2}\mathbf{I}_2, \qquad S_{\text{vN}}(\hat{\rho}_A) = -\operatorname{Tr}(\hat{\rho}_A \ln \hat{\rho}_A) = \ln 2",
        "eq_terms": [
            "|Ψ_AB⟩: Estado puro máximamente entrelazado de Bell-EPR en el espacio producto tensorial H_A ⊗ H_B",
            "ρ̂_A = Tr_B(|Ψ⟩⟨Ψ|): Matriz densidad reducida local completamente mixta a pesar de que el estado global es puro",
            "S_vN(ρ̂_A): Entropía de entrelazamiento de von Neumann que mide la información cuántica no local compartida"
        ],
        "eq_notes": "Lo que Einstein concibió como una reducción al absurdo contra la mecánica cuántica terminó descubriendo su recurso físico más poderoso: el Entrelazamiento Cuántico.",
        "legacy": "Piedra angular de la computación cuántica, la teleportación cuántica, la criptografía cuántica inmune a espionaje (QKD) y la correspondencia moderna entre entrelazamiento y geometría del espaciotiempo ($ER = EPR$).",
        "lab_connection": {
            "div": "informacional",
            "label": "Ir a División 3 · Campos Informacionales (Coherencia & Correlaciones No Locales) →",
            "reason": "La entropía de información mutua y la coherencia de red estudiadas en la División 3 son el análogo estadístico de la estructura de correlaciones EPR."
        }
    },
    {
        "id": "1940",
        "era_id": "era4",
        "era_name": "ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR",
        "short_title": "1940 · Wheeler",
        "year": "1940",
        "author": "John Archibald Wheeler & Ernst C. G. Stückelberg",
        "work": "The One-Electron Universe Hypothesis & Retrograde Worldlines",
        "category": "TOPOLOGÍA ESPACIOTEMPORAL, LÍNEAS DE MUNDO & POSITRONES RETRÓGRADOS",
        "institution": "Universidad de Princeton · Nueva Jersey, EE. UU. & Universidad de Ginebra · Suiza",
        "collaborators": "Richard P. Feynman (entonces estudiante doctoral de Wheeler en Princeton)",
        "image_url": "assets/milestones/1940.jpg",
        "image_caption": "John Archibald Wheeler (1911–2008), maestro de Feynman y Kip Thorne, acuñador de los términos 'agujero negro', 'agujero de gusano' y 'espuma cuántica'.",
        "primary_url": "https://www.nobelprize.org/prizes/physics/1965/feynman/lecture/",
        "primary_label": "Ver Feynman Nobel Lecture (1965): Relato Histórico de la Llamada de Wheeler ↗",
        "quote": "«Recibí una llamada telefónica de mi profesor Wheeler en la escuela de posgrado de Princeton en la que dijo: '¡Feynman, ya sé por qué todos los electrones tienen la misma carga y la misma masa! ¡Porque todos son el mismo electrón!'» — Richard Feynman.",
        "crisis_previa": "En física clásica, dos cuerpos jamás tienen exactamente la misma masa hasta el infinito decimal. ¿Por qué cada electrón del cosmos observable —ya provenga de una estrella lejana o de una desintegración beta en un laboratorio— tiene rigurosamente la misma masa $m_e$ y carga $-e$, y cómo interpretar geométricamente la creación y aniquilación de pares $e^- e^+$?",
        "summary": "En una célebre llamada telefónica nocturna en la primavera de 1940, Wheeler propone a su doctorando Richard Feynman una hipótesis geométrica deslumbrante: en todo el universo existe **un único electrón** cuya línea de mundo $x^\\mu(\\tau)$ teje un colosal nudo continuo adelante y atrás en el tiempo de Minkowski. Al intersecar el plano del presente (hipersuperficie espacial de Cauchy $\\Sigma_t$), los tramos con $dt/d\\tau > 0$ aparecen como millones de electrones $e^-$, y los tramos que regresan hacia el pasado ($dt/d\\tau < 0$) se observan exactamente como **positrones** $e^+$.",
        "experimento_clave": "Objeción inmediata de Feynman en la misma llamada ('Pero profesor Wheeler, ¡entonces debería haber tantos positrones como electrones en el universo!') y rescate de la segunda mitad de la idea: la reinterpretación de Stückelberg-Feynman del positrón como un electrón que viaja hacia atrás en el tiempo.",
        "equation": r"\Sigma_t \cap \mathcal{W} = \{e^-_1, e^-_2, \dots, e^+_1, e^+_2, \dots\}, \qquad q_{\text{eff}} = q \cdot \operatorname{sgn}\left(\frac{dt}{d\tau}\right)",
        "equation_secondary": r"j^\mu(x) = q \int_{-\infty}^{\infty} d\tau \, \frac{dx^\mu(\tau)}{d\tau}\,\delta^{(4)}\!\big(x - x(\tau)\big) \implies \partial_\mu j^\mu(x) = 0",
        "eq_terms": [
            "W = {x^μ(τ)}: Línea de mundo diferenciable cerrada única en el espaciotiempo de Minkowski M⁴",
            "Σ_t: Hipersuperficie espacial de simultaneidad de Cauchy a tiempo coordenado constante t",
            "dt/dτ < 0: Tramo retrógrado en tiempo propio cuya carga efectiva observada se invierte a +e (positrón)"
        ],
        "eq_notes": "En los vértices donde la curva gira de dt/dτ > 0 a dt/dτ < 0 ocurre la aniquilación e⁻ + e⁺ → 2γ; donde gira de dt/dτ < 0 a dt/dτ > 0 ocurre la creación del par.",
        "legacy": "Aunque la igualdad global $N(e^-) = N(e^+)$ obligó a reemplazar la hebra única por el campo cuántico $\\hat{\\psi}(x)$, la interpretación de positrones retrógrados de Wheeler dio a Feynman la llave maestra para construir los diagramas de Feynman y la QED.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Cap. 1: Simulador de Wheeler en Vivo) →",
            "reason": "El Capítulo 1 de la División 4 es nuestra monografía dedicada al Universo de un Solo Electrón con el simulador interactivo de corte de Cauchy."
        }
    },
    {
        "id": "1949",
        "era_id": "era4",
        "era_name": "ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR",
        "short_title": "1949 · Feynman (QED)",
        "year": "1949",
        "author": "Richard P. Feynman, Julian Schwinger & Sin-Itiro Tomonaga",
        "work": "The Theory of Positrons & Space-Time Approach to Quantum Electrodynamics",
        "category": "ELECTRODINÁMICA CUÁNTICA (QED), INTEGRALES DE CAMINO & PROPAGADOR CAUSAL",
        "institution": "Universidad de Cornell & Caltech · Estados Unidos",
        "collaborators": "Freeman Dyson (quien demostró la equivalencia matemática entre Feynman, Schwinger y Tomonaga), Hans Bethe",
        "image_url": "assets/milestones/1949.jpg",
        "image_caption": "Richard Phillips Feynman (1918–1988, Premio Nobel 1965), arquitecto de las integrales de camino y los diagramas de Feynman.",
        "primary_url": "https://journals.aps.org/pr/abstract/10.1103/PhysRev.76.749",
        "primary_label": "Descargar 'The Theory of Positrons' en Physical Review 76, 749 (1949) ↗",
        "quote": "«Lo que no puedo crear, no lo entiendo. Sepan cómo resolver cada problema que ya ha sido resuelto.» (Última inscripción en la pizarra de Feynman en Caltech, 1988).",
        "crisis_previa": "Al intentar calcular correcciones radiativas de segundo orden en electrodinámica cuántica durante los años 1930 (autoenergía del electrón y polarización del vacío), todas las integrales divergían hacia el infinito ($\\infty$), mientras que el experimento de Willis Lamb (1947) midió un desplazamiento finito minúsculo en el hidrógeno (*Lamb shift* de $1057\\text{ MHz}$).",
        "summary": "Refundación completa de la mecánica cuántica y la teoría de campos. Feynman demuestra que una partícula cuántica explora simultáneamente **todas las trayectorias posibles** entre dos puntos espaciotemporales, pesadas por la fase exponencial de la acción clásica $\\exp(i\\mathcal{S}/\\hbar)$. Introduce el **Propagador Causal de Feynman** $S_F(p)$ con la prescripción de polos $i\\varepsilon$ (que propaga electrones hacia el futuro y positrones hacia el pasado) y codifica la serie perturbativa de la matriz $S$ mediante los **Diagramas de Feynman** renormalizados.",
        "experimento_clave": "Cálculo y medición del desplazamiento de Lamb ($2S_{1/2} - 2P_{1/2}$) y del momento magnético anómalo del electrón $a_e = (g-2)/2 = \\alpha/(2\\pi) - 0.328 (\\alpha/\\pi)^2 + \\dots$, verificado experimentalmente hasta 12 cifras decimales significativas.",
        "equation": r"\mathcal{K}(b, a) = \int_{x(t_a)=x_a}^{x(t_b)=x_b} \mathcal{D}[x(t)] \, \exp\left(\frac{i}{\hbar}\mathcal{S}[x(t)]\right), \qquad S_F(p) = \frac{i(\not{p} + m)}{p^2 - m^2 + i\varepsilon}",
        "equation_secondary": r"\mathcal{L}_{\text{QED}} = \bar{\psi}(i\gamma^\mu D_\mu - m)\psi - \frac{1}{4}F_{\mu\nu}F^{\mu\nu}, \qquad D_\mu = \partial_\mu + ieA_\mu, \qquad a_e \approx \frac{\alpha}{2\pi} \approx 0.0011614",
        "eq_terms": [
            "∫ D[x(t)] e^(iS/ħ): Integral funcional de caminos de Feynman sobre todas las historias posibles",
            "S_F(p): Propagador fermiónico de Green con desplazamiento infinitesimal +iε en los polos de energía",
            "L_QED: Densidad lagrangiana invariante gauge U(1) que acopla el espinor ψ con el campo fotónico A_μ"
        ],
        "eq_notes": "En el límite clásico ħ → 0, la fase oscila violentamente salvo donde δS = 0 (fase estacionaria), recuperando el Principio de Mínima Acción de Lagrange-Hamilton.",
        "legacy": "Consagró la teoría científica más precisa jamás concebida por la humanidad y estableció el lenguaje universal de diagramas, propagadores y grupo de renormalización de toda la física moderna.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Cap. 4: Simulador del Propagador S_F) →",
            "reason": "En el Capítulo 4 de la División 4 puedes interactuar directamente con el plano complejo de momentos p⁰ y los contornos de Jordan del propagador S_F(p) de Feynman."
        }
    },
    {
        "id": "1954",
        "era_id": "era4",
        "era_name": "ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR",
        "short_title": "1954 · Yang-Mills",
        "year": "1954",
        "author": "Chen-Ning Yang & Robert L. Mills",
        "work": "Conservation of Isotopic Spin and Isotopic Gauge Invariance",
        "category": "TEORÍAS GAUGE NO ABELIANAS, FIBRADOS PRINCIPALES & INTERACCIONES NUCLEARES",
        "institution": "Brookhaven National Laboratory & Institute for Advanced Study, Princeton · EE. UU.",
        "collaborators": "Wolfgang Pauli, Ronald Shaw, Ryoyu Utiyama, Gerard 't Hooft & Martinus Veltman (renormalizabilidad, 1971)",
        "image_url": "assets/milestones/1954.jpg",
        "image_caption": "Chen-Ning Yang (nacido en 1922, Premio Nobel 1957), coautor con Robert Mills de las teorías de campos gauge no abelianos.",
        "primary_url": "https://journals.aps.org/pr/abstract/10.1103/PhysRev.96.191",
        "primary_label": "Leer Artículo Fundacional de Yang & Mills en Physical Review 96, 191 (1954) ↗",
        "quote": "«La simetría dicta la interacción.» — Principio rector de Chen-Ning Yang.",
        "crisis_previa": "El electromagnetismo (QED) se basaba en una simetría de fase local abeliana simple $U(1)$ (donde las transformaciones conmutan). Nadie sabía cómo formular una teoría de campos fundamental para las fuerzas nucleares fuerte y débil que unían protones y neutrones bajo rotaciones internas no conmutativas.",
        "summary": "Generalización maestra del principio de invarianza gauge del grupo abeliano $U(1)$ a grupos de Lie compactos **no abelianos** $SU(N)$. Yang y Mills exigen que la orientación del espín isotópico pueda elegirse independientemente en cada punto del espaciotiempo. Para preservar la covarianza de la derivada $D_\\mu$, se ven obligados a introducir un triplete de campos vectoriales de conexión $A_\\mu^a$ cuyos cuantos mediadores —a diferencia del fotón— **transportan carga gauge y autointeractúan directamente entre sí** a través del conmutador $[A_\\mu, A_\\nu]$.",
        "experimento_clave": "Descubrimiento en colisionadores de los chorros (*jets*) de tres gluones en DESY (1979) y de los bosones vectoriales autointeractuantes $W^\\pm$ y $Z^0$ en el CERN por Carlo Rubbia y Simon van der Meer (1983), además del descubrimiento de Yang y Lee de la violación de paridad (experimento de Chien-Shiung Wu, 1956).",
        "equation": r"D_\mu = \partial_\mu - ig A_\mu^a T^a, \qquad F_{\mu\nu}^a = \partial_\mu A_\nu^a - \partial_\nu A_\mu^a + g f^{abc} A_\mu^b A_\nu^c",
        "equation_secondary": r"\mathcal{L}_{\text{YM}} = -\frac{1}{4} F_{\mu\nu}^a F^{a\mu\nu} + \bar{\psi}(i\gamma^\mu D_\mu - m)\psi, \qquad [T^a, T^b] = i f^{abc} T^c",
        "eq_terms": [
            "T^a: Generadores matriciales del álgebra de Lie su(N) con constantes de estructura f^(abc)",
            "g f^(abc) A_μ^b A_ν^c: Término no lineal no abeliano que genera vértices de autointeracción cúbicos y cuárticos entre bosones gauge",
            "F_μν^a: Tensor de curvatura (intensidad de campo) de la conexión sobre el fibrado principal"
        ],
        "eq_notes": "La geometría de Yang-Mills reveló que las fuerzas fundamentales de la naturaleza son literalmente la curvatura de conexiones en fibrados matemáticos sobre el espaciotiempo.",
        "legacy": "Arquitectura matemática exacta de la Cromodinámica Cuántica ($SU(3)_C$ de quarks y gluones con libertad asintótica de Gross-Politzer-Wilczek) y de la unificación Electrodébil ($SU(2)_L \\times U(1)_Y$ de Glashow-Weinberg-Salam). Uno de los 7 Problemas del Milenio del Instituto Clay.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Lagrangianos Gauge & QFT) →",
            "reason": "La estructura gauge de la derivada covariante D_μ vista en el Capítulo 4 de la División 4 encuentra en Yang-Mills su generalización a todas las fuerzas nucleares."
        }
    },
    {
        "id": "1964",
        "era_id": "era4",
        "era_name": "ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR",
        "short_title": "1964 · Higgs",
        "year": "1964",
        "author": "Peter Higgs, François Englert & Robert Brout",
        "work": "Broken Symmetries and the Masses of Gauge Bosons",
        "category": "RUPTURA ESPONTÁNEA DE SIMETRÍA, MECANISMO BEH & ORIGEN DE LA MASA",
        "institution": "Universidad de Edimburgo · Escocia & Universidad Libre de Bruselas · Bélgica",
        "collaborators": "Gerald Guralnik, C. R. Hagen, Tom Kibble, Philip W. Anderson, Steven Weinberg, Abdus Salam",
        "image_url": "assets/milestones/1964.jpg",
        "image_caption": "Peter Higgs (1929–2024) frente a la pizarra con el lagrangiano de ruptura espontánea de simetría (Premio Nobel 2013 junto a François Englert).",
        "primary_url": "https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.13.508",
        "primary_label": "Leer Publicación Original en Physical Review Letters 13, 508 (1964) ↗",
        "quote": "«Es muy agradable tener razón de vez en cuando... Es un triunfo para la capacidad humana de deducir la estructura oculta del vacío a partir de principios de simetría.» — Peter Higgs.",
        "crisis_previa": "La invarianza gauge exacta de Yang-Mills prohibía terminantemente añadir términos de masa $m^2 A_\\mu A^\\mu$ para los bosones mediadores (exigiendo partículas de masa cero y alcance infinito como el fotón), mientras que la fuerza nuclear débil tenía un alcance subatómico cortísimo ($\\sim 10^{-18}\\text{ m}$) que exigía bosones mediadores enormemente masivos ($W^\\pm, Z^0$).",
        "summary": "Resolución del enigma del origen de la masa en el universo. Brout, Englert y Higgs demuestran que las ecuaciones del lagrangiano pueden poseer una simetría gauge exacta que el **estado fundamental de vacío** rompe espontáneamente. Al introducir un campo escalar complejo $\\phi$ con un potencial en forma de 'sombrero mexicano' ($V(\\phi) = -\\mu^2 |\\phi|^2 + \\lambda |\\phi|^4$), el vacío adquiere un valor esperado no nulo $\\langle \\phi \\rangle = v/\\sqrt{2} \\approx 246\\text{ GeV}$. Los modos de Goldstone son absorbidos como polarizaciones longitudinales por los bosones gauge, dotándolos de masa sin violar la renormalizabilidad, y emerge una excitación escalar masiva: el **Bosón de Higgs**.",
        "experimento_clave": "Descubrimiento experimental del bosón de Higgs ($m_H \\approx 125.1\\text{ GeV}/c^2$) anunciado el 4 de julio de 2012 por las colaboraciones ATLAS y CMS en el Gran Colisionador de Hadrones (LHC) del CERN tras analizar billones de colisiones protón-protón en los canales $H \\to \\gamma\\gamma$ y $H \\to ZZ^* \\to 4\\ell$.",
        "equation": r"V(\phi) = -\mu^2 \phi^\dagger \phi + \lambda (\phi^\dagger \phi)^2, \qquad \langle 0 | \phi | 0 \rangle = \frac{v}{\sqrt{2}} = \sqrt{\frac{\mu^2}{2\lambda}} \approx 246\text{ GeV}",
        "equation_secondary": r"m_W = \frac{1}{2} g v, \qquad m_Z = \frac{1}{2}\sqrt{g^2 + g'^2}\,v, \qquad m_f = \frac{y_f v}{\sqrt{2}}, \qquad m_H = \sqrt{2\lambda}\,v \approx 125.1\text{ GeV}",
        "eq_terms": [
            "V(φ): Potencial escalar cuártico con mínimo degenerado fuera del origen (ruptura espontánea de simetría)",
            "v ≈ 246 GeV: Valor esperado de vacío (VEV) del condensado de Higgs que permea todo el cosmos",
            "m_f = y_f v / √2: Masa de quarks y leptones (como el electrón) generada por su acoplamiento de Yukawa y_f con el vacío"
        ],
        "eq_notes": "Sin el condensado de vacío del campo de Higgs, los electrones tendrían masa cero, viajarían a la velocidad de la luz y no existirían átomos, química ni vida en el universo.",
        "legacy": "Coronó y cerró el Modelo Estándar de la física de partículas, conectando la física de la materia condensada (superconductividad de Ginzburg-Landau-BCS) con la cosmología primordial.",
        "lab_connection": {
            "div": "informacional",
            "label": "Ir a División 3 · Campos Informacionales (Transiciones de Fase & Atractores) →",
            "reason": "La bifurcación del mínimo del potencial de Higgs es el arquetipo de las transiciones de fase de ruptura de simetría y atractores estudiados en la División 3."
        }
    },
    {
        "id": "1964b",
        "era_id": "era4",
        "era_name": "ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR",
        "short_title": "1964 · Bell",
        "year": "1964",
        "author": "John Stewart Bell (y Experimentos de Clauser, Aspect & Zeilinger)",
        "work": "On the Einstein Podolsky Rosen Paradox",
        "category": "TEOREMA DE BELL, NO-LOCALIDAD EXPERIMENTAL & TECNOLOGÍAS CUÁNTICAS",
        "institution": "CERN, Ginebra · Suiza (en estancia en la Universidad de Wisconsin y SLAC)",
        "collaborators": "John F. Clauser (1972), Alain Aspect (1982), Anton Zeilinger (1998) — Premios Nobel de Física 2022",
        "image_url": "assets/milestones/1964b.jpg",
        "image_caption": "John Stewart Bell (1928–1990) en el CERN frente a una pizarra con la derivación de su histórica desigualdad.",
        "primary_url": "https://journals.aps.org/ppf/abstract/10.1103/PhysicsPhysiqueFizika.1.195",
        "primary_label": "Leer 'On the Einstein Podolsky Rosen Paradox' en Physics 1, 195 (1964) ↗",
        "quote": "«En una teoría en la que se añaden parámetros a la mecánica cuántica para determinar los resultados de mediciones individuales sin cambiar las predicciones estadísticas, debe existir un mecanismo por el cual la disposición de un aparato de medición influya en la lectura de otro instrumento, por muy remoto que sea.»",
        "crisis_previa": "Durante casi 30 años desde el artículo EPR de 1935, la disputa entre el realismo local de Einstein ('variables ocultas locales' $\\lambda$) y el entrelazamiento no local de Bohr se consideraba una cuestión puramente metafísica o filosófica imposible de decidir mediante un experimento de laboratorio.",
        "summary": "La transformación de la metafísica experimental en ciencia exacta. John Bell demuestra matemáticamente que **cualquier teoría física que obedezca simultáneamente el Realismo y la Localidad relativista** ($A(\\mathbf{a},\\lambda) = \\pm 1$, $B(\\mathbf{b},\\lambda) = \\pm 1$ con distribución de probabilidad $\\rho(\\lambda)$) debe satisfacer necesariamente una cota algebraica lineal en sus correlaciones cruzadas ($|S_{\\text{CHSH}}| \\le 2$). En cambio, el estado singlete entrelazado de la mecánica cuántica predice $|S_{\\text{QM}}| = 2\\sqrt{2} \\approx 2.828 > 2$, violando la desigualdad.",
        "experimento_clave": "Cascadas de fotones entrelazados en calcio de John Clauser (1972) y el experimento decisivo de Alain Aspect en Orsay (1982) con conmutadores acústico-ópticos ultrarrápidos que cambiaban la orientación de los polarizadores mientras los fotones estaban en vuelo (separación espaciotemporal tipo espacio), violando la desigualdad de Bell por más de 40 desviaciones estándar.",
        "equation": r"|S_{\text{CHSH}}| = \big|E(\mathbf{a}, \mathbf{b}) - E(\mathbf{a}, \mathbf{b}') + E(\mathbf{a}', \mathbf{b}) + E(\mathbf{a}', \mathbf{b}')\big| \le 2 \quad (\text{Realismo Local})",
        "equation_secondary": r"E_{\text{QM}}(\mathbf{a}, \mathbf{b}) = -\mathbf{a}\cdot\mathbf{b} = -\cos\theta_{ab} \implies |S_{\text{QM}}^{\text{máx}}| = 2\sqrt{2} \approx 2.8284 > 2",
        "eq_terms": [
            "E(a,b) = ⟨A(a) B(b)⟩: Función de correlación estadística de espín o polarización entre observadores distantes",
            "S_CHSH ≤ 2: Cota superior infranqueable de Clauser-Horne-Shimony-Holt para cualquier teoría de variables ocultas locales",
            "2√2 (Cota de Tsirelson): Violación cuántica máxima alcanzada con ángulos relativos de 22.5° / 45°"
        ],
        "eq_notes": "Los experimentos de Bell libres de lagunas (loophole-free tests de 2015 y Premio Nobel 2022) probaron que la naturaleza viola el realismo local: el universo está entrelazado no localmente.",
        "legacy": "Inauguró la Segunda Revolución Cuántica: redes cuánticas seguras basadas en tests de Bell independientes del dispositivo, generadores cuánticos de números aleatorios certificados y supremacía cuántica.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (No-Localidad & Causalidad) →",
            "reason": "La estructura causal del espaciotiempo de Minkowski y las correlaciones cuánticas analizadas por Bell conectan directamente con los capítulos de Wheeler y Feynman en la División 4."
        }
    },

    # =========================================================================
    # ERA V: GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA ACTUAL (1974 - 2015)
    # =========================================================================
    {
        "id": "1974",
        "era_id": "era5",
        "era_name": "ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA",
        "short_title": "1974 · Hawking",
        "year": "1974",
        "author": "Stephen W. Hawking & Jacob D. Bekenstein",
        "work": "Black Hole Explosions? (Nature, 1974) & Particle Creation by Black Holes (1975)",
        "category": "TERMODINÁMICA DE AGUJEROS NEGROS, RADIACIÓN DE HAWKING & HOLOGRAFÍA",
        "institution": "DAMTP, Universidad de Cambridge · Reino Unido & Universidad de Princeton",
        "collaborators": "Roger Penrose (teoremas de singularidad), Brandon Carter, James Bardeen, Gerard 't Hooft, Leonard Susskind, Juan Maldacena",
        "image_url": "assets/milestones/1974.jpg",
        "image_caption": "Stephen William Hawking (1942–2018), quien unificó por primera vez en una sola ecuación la relatividad general (G, c), la mecánica cuántica (ħ) y la termodinámica (k_B).",
        "primary_url": "https://www.nature.com/articles/248030a0",
        "primary_label": "Consultar 'Black hole explosions?' de Stephen Hawking en Nature 248, 30 (1974) ↗",
        "quote": "«Los agujeros negros no son tan negros como los pintan. No son las prisiones eternas que alguna vez se pensó... Las cosas pueden salir de un agujero negro tanto hacia el exterior como, posiblemente, a otro universo.»",
        "crisis_previa": "En Relatividad General clásica, nada puede escapar del horizonte de sucesos de un agujero negro (por lo que su temperatura efectiva debía ser el cero absoluto $T=0$), lo que contradecía la conjetura de Jacob Bekenstein (1972) de que el área del horizonte $A$ debía poseer una entropía física real para no violar la Segunda Ley cuando cae materia caliente al agujero negro.",
        "summary": "La primera gran síntesis entre la Relatividad General, la Teoría Cuántica de Campos y la Termodinámica. Al cuantizar campos de materia en el espaciotiempo curvo cercano al horizonte de sucesos, Hawking descubre para su asombro que las fluctuaciones cuánticas del vacío se separan por fuerzas de marea gravitatorias, haciendo que el agujero negro emita radiación térmica de cuerpo negro perfecto a la **Temperatura de Hawking** $T_H$ y posea una entropía proporcional al **área de su superficie** (y no a su volumen) medida en unidades del área de Planck $\\ell_P^2$.",
        "experimento_clave": "Experimentos modernos de gravedad análoga con horizontes acústicos en condensados de Bose-Einstein (Jeff Steinhauer, Technion, 2016–2019), que observaron la emisión espontánea de fonones térmicos de Hawking entrelazados a través de un horizonte sónico.",
        "equation": r"S_{\text{BH}} = \frac{k_B c^3 A}{4 G \hbar} = \frac{k_B A}{4 \ell_P^2}, \qquad T_H = \frac{\hbar c^3}{8\pi G M k_B} = \frac{\hbar \kappa}{2\pi k_B c}",
        "equation_secondary": r"dM c^2 = \frac{\kappa c^2}{8\pi G}\,dA + \Omega_H\,dJ + \Phi_H\,dQ \iff dE = T_H\,dS_{\text{BH}} + \Omega_H\,dJ + \Phi_H\,dQ",
        "eq_terms": [
            "S_BH = k_B A / (4 ℓ_P²): Entropía de Bekenstein-Hawking (1 bit de información cuántica por cada 4 áreas de Planck)",
            "T_H: Temperatura cuántica de radiación de Hawking inversamente proporcional a la masa M del agujero negro",
            "κ = c⁴ / (4GM): Gravedad superficial del horizonte de sucesos de Schwarzschild"
        ],
        "eq_notes": "La proporcionalidad de la entropía máxima con el área superficial A (y no con el volumen V) dio origen al Principio Holográfico ('t Hooft, Susskind) y a la correspondencia AdS/CFT de Maldacena (1997).",
        "legacy": "Abrió el problema moderno de la paradoja de la pérdida de información en agujeros negros, el principio holográfico del universo y la termodinámica cuántica del espaciotiempo.",
        "lab_connection": {
            "div": "fundamental",
            "label": "Ir a División 4 · Física Fundamental (Cap. 2: Microagujeros Negros & Escala de Planck) →",
            "reason": "La formación de horizontes a escala de Planck ℓ_P y la cuantización del área estudiadas por Bekenstein y Hawking se simulan en el Capítulo 2 de la División 4."
        }
    },
    {
        "id": "1977",
        "era_id": "era5",
        "era_name": "ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA",
        "short_title": "1977 · Prigogine",
        "year": "1977",
        "author": "Ilya Romanovich Prigogine (con Lars Onsager, Thomas Schreiber & Karl Friston)",
        "work": "Time, Structure, and Fluctuations & Self-Organization in Nonequilibrium Systems",
        "category": "TERMODINÁMICA FUERA DEL EQUILIBRIO, ESTRUCTURAS DISIPATIVAS & BIOFÍSICA DE REDES",
        "institution": "Universidad Libre de Bruselas · Bélgica & Universidad de Texas en Austin · EE. UU.",
        "collaborators": "Théophile De Donder, Paul Glansdorff, Isabelle Stengers, Hermann Haken (Sinergética)",
        "image_url": "assets/milestones/1977.jpg",
        "image_caption": "Ilya Prigogine (1917–2003, Premio Nobel 1977), creador de la teoría de las estructuras disipativas y la autoorganización lejos del equilibrio.",
        "primary_url": "https://www.nobelprize.org/prizes/chemistry/1977/prigogine/lecture/",
        "primary_label": "Leer Nobel Lecture de Ilya Prigogine: 'Time, Structure, and Fluctuations' (1977) ↗",
        "quote": "«La materia en equilibrio es ciega; lejos del equilibrio comienza a ver... La irreversibilidad no es una mera ilusión debida a nuestra ignorancia, sino la fuente misma del orden y la coherencia en el universo.»",
        "crisis_previa": "Existía una contradicción aparente entre la Segunda Ley de la Termodinámica de Clausius-Boltzmann (que predice la degradación hacia el desorden térmico y la muerte entrópica en sistemas aislados) y la evolución biológica (donde las células, plantas y ecosistemas crean y mantienen estructuras de orden espacial y funcional extraordinariamente complejas).",
        "summary": "Reconciliación física entre la termodinámica y la biología. Prigogine divide la variación total de entropía en dos flujos: la producción interna irreversible $d_i S \\ge 0$ y el intercambio con el entorno $d_e S$. Demuestra que los **sistemas abiertos** atravesados por flujos continuos de energía y materia pueden mantener estados estacionarios de baja entropía exportando calor disipado ($d_e S < -d_i S$), y que más allá de un umbral crítico de inestabilidad no lineal emergen espontáneamente patrones macroscópicos coherentes: las **Estructuras Disipativas**.",
        "experimento_clave": "Celdas convectivas hexagonales de Rayleigh-Bénard, relojes químicos oscilantes de Belousov-Zhabotinsky (ondas espirales químicas autoorganizadas) y la regulación homeostática transpiratoria en doseles vegetales.",
        "equation": r"\frac{dS}{dt} = \frac{d_e S}{dt} + \frac{d_i S}{dt}, \qquad \sigma \equiv \frac{1}{V}\frac{d_i S}{dt} = \sum_{k} J_k X_k \ge 0, \qquad \frac{d\sigma}{dt} \le 0",
        "equation_secondary": r"\frac{dS}{dt} < 0 \iff -\frac{d_e S}{dt} > \frac{d_i S}{dt} \ge 0, \qquad \mathcal{F}_{\text{Friston}} = D_{\text{KL}}\big(q(s)\,\|\,p(s\mid o)\big) - \ln p(o)",
        "eq_terms": [
            "σ = Σ J_k X_k ≥ 0: Tasa local de producción entrópica (suma de flujos termodinámicos J_k por fuerzas generalizadas X_k)",
            "d_e S / dt < 0: Flujo de entropía negativa (neguentropía de Schrödinger) importado desde el medio ambiente",
            "dσ / dt ≤ 0: Teorema de mínima producción de entropía de Prigogine cerca del estado estacionario lineal"
        ],
        "eq_notes": "Los seres vivos no violan la Segunda Ley: son estructuras disipativas abiertas que pagan su orden interno acelerando la exportación de entropía radiativa y evaporativa al entorno.",
        "legacy": "Fundó la física de sistemas complejos, la biofísica de redes metabólicas y ecológicas, la teoría de bifurcaciones dinámicas y el principio moderno de energía libre en neurociencia y biología.",
        "lab_connection": {
            "div": "informacional",
            "label": "Ir a División 3 · Campos Informacionales (Prigogine, Schreiber & Friston) →",
            "reason": "La División 3 implementa directamente el atractor de producción entrópica de Prigogine (σ), la causalidad de Schreiber y la energía libre de Friston."
        }
    },
    {
        "id": "2015",
        "era_id": "era5",
        "era_name": "ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA",
        "short_title": "2015 · LIGO",
        "year": "2015",
        "author": "Colaboración Científica LIGO-Virgo (Kip Thorne, Rainer Weiss & Barry Barish)",
        "work": "Observation of Gravitational Waves from a Binary Black Hole Merger (GW150914)",
        "category": "ONDAS GRAVITACIONALES, INTERFEROMETRÍA CUÁNTICA & ASTROFÍSICA MULTIMENSAJERA",
        "institution": "Caltech, MIT & Observatorios LIGO (Hanford, WA y Livingston, LA) · EE. UU.",
        "collaborators": "Rainer Weiss, Kip S. Thorne, Barry C. Barish (Premios Nobel 2017), Ronald Drever, Frans Pretorius (relatividad numérica)",
        "image_url": "assets/milestones/2015.jpg",
        "image_caption": "Vista aérea del interferómetro láser de 4 km de brazo LIGO en Livingston, Louisiana (Premio Nobel de Física 2017).",
        "primary_url": "https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.116.061102",
        "primary_label": "Ver Anuncio del Descubrimiento en Physical Review Letters 116, 061102 (2016) ↗",
        "quote": "«Señoras y caballeros, hemos detectado ondas gravitacionales. Lo logramos... Hasta ahora habíamos estado sordos al universo; hoy hemos aprendido a escucharlo por primera vez.» — David Reitze.",
        "crisis_previa": "Cien años después de que Einstein predijera las ondas gravitacionales en 1916 (e incluso dudara en 1936 de su existencia física real), jamás se habían detectado directamente ni se había observado la fusión dinámica en campo fuerte de dos agujeros negros, pues la deformación métrica esperada en la Tierra era mil veces menor que el diámetro de un protón ($\\Delta L / L \\sim 10^{-21}$).",
        "summary": "El 14 de septiembre de 2015 a las 09:50:45 UTC, los dos detectores interferométricos LIGO separados por $3002\\text{ km}$ registraron con $7\\text{ ms}$ de diferencia la señal transitoria **GW150914**: el chirrido gravitacional (*chirp* de $35$ a $250\\text{ Hz}$) producido por la espiral final, colisión y enfriamiento cuasinormal (*ringdown*) de dos agujeros negros de $36\\,M_\\odot$ y $29\\,M_\\odot$ hace $1.300$ millones de años, que irradiaron $3\\,M_\\odot c^2$ en forma de ondas gravitacionales puras en apenas $0.2$ segundos (superando la luminosidad combinada de todas las estrellas del universo observable).",
        "experimento_clave": "Interferómetros láser de Michelson con cavidades resonantes Fabry-Pérot de $4\\text{ km}$ en ultra-alto vacío, espejos suspendidos como péndulos cuádruples aislados sísmicamente y luz comprimida cuánticamente (*squeezed light*), capaces de medir desplazamientos diferenciales $\\Delta L = h L / 2 \\approx 4 \\times 10^{-18}\\text{ m}$ ($1/1000$ del radio nuclear).",
        "equation": r"g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}, \qquad \Box \bar{h}_{\mu\nu} = -\frac{16\pi G}{c^4} T_{\mu\nu}, \qquad h_{ij}^{\text{TT}}(t, r) = \frac{2G}{c^4 r} \ddot{I}_{ij}^{\text{TT}}\!\left(t - \frac{r}{c}\right)",
        "equation_secondary": r"\frac{\Delta L}{L} = \frac{1}{2} h_+ \sim 1.0 \times 10^{-21}, \qquad \mathcal{M}_c = \frac{(m_1 m_2)^{3/5}}{(m_1 + m_2)^{1/5}} \approx 28\,M_\odot, \qquad E_{\text{rad}} \approx 3.0\,M_\odot c^2",
        "eq_terms": [
            "h_μν: Perturbación tensorial métrica en el gauge transverso sin traza (TT) propagándose a velocidad c",
            "Ï_ij^TT: Segunda derivada temporal del tensor momento cuadrupolar de masa del sistema binario",
            "M_c: Masa de chirrido (chirp mass) que gobierna la evolución en frecuencia ḟ ∝ M_c^(5/3) f^(11/3)"
        ],
        "eq_notes": "La forma de onda observada encajó con la integración numérica completa de las ecuaciones no lineales de Einstein de 1915 con una relación señal-ruido SNR = 24 (5.1σ).",
        "legacy": "Inauguró la astronomía de ondas gravitacionales y la astrofísica multimensajera (confirmada en 2017 con la kilonova de estrellas de neutrones GW170817, origen de los elementos pesados como el oro y el platino).",
        "lab_connection": {
            "div": "bioacustica",
            "label": "Ir a División 2 · Bioacústica (Análisis Tiempo-Frecuencia Wavelet de Chirps) →",
            "reason": "La descomposición tiempo-frecuencia mediante transformadas Wavelet (CWT) utilizada por LIGO para aislar el chirp GW150914 del ruido instrumental es idéntica a la empleada en la División 2 para aislar ráfagas UAE."
        }
    }
]
