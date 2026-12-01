# historical_milestones_data.py
# Base de datos curada de 67 hitos fundamentales de la historia de la física (250 a.C. – 2019)
# organizados en 5 Grandes Eras Paradigmáticas.

HISTORICAL_ERAS = [{'id': 'all',
  'short': 'Todas las Eras (67)',
  'title': 'Panorama Completo · De Arquímedes al Horizonte de Sucesos M87* (250 a.C. – 2019 · 67 Hitos)',
  'span': '250 a.C. – 2019',
  'desc': 'Recorrido exhaustivo por los 65 momentos fundacionales de la física a través de veintitrés siglos: estática '
          'y óptica antigua, revolución copernicana y mecánica analítica, termodinámica y electromagnetismo, '
          'relatividad y mecánica cuántica, teoría cuántica de campos, materia condensada, teoría de la información y '
          'cosmología moderna.'},
 {'id': 'era1',
  'short': 'I · Clásica, Óptica & Acción (250 a.C.–1831)',
  'title': 'Era I · Antigüedad, Revolución Copernicana, Cálculo Variacional & Óptica Ondulatoria',
  'span': '250 a.C. – 1831',
  'desc': 'Desde la hidrostática de Arquímedes y la cámara oscura de Alhazen hasta el heliocentrismo de Copérnico, las '
          'órbitas elípticas de Kepler, la cinemática de Galileo, los frentes de onda de Huygens, los Principia de '
          'Newton, la hidrodinámica de Bernoulli-Euler, la acción estacionaria de Lagrange-Hamilton, la doble rendija '
          'de Young-Fresnel, el análisis armónico de Fourier y la inducción de Faraday.'},
 {'id': 'era2',
  'short': 'II · Termodinámica & Campos (1824–1898)',
  'title': 'Era II · Termodinámica, Fluidos Viscosos, Unificación de Maxwell & Física Subatómica',
  'span': '1824 – 1898',
  'desc': 'El ciclo reversible de Carnot, el teorema del flujo de Gauss-Coulomb, las ecuaciones de Navier-Stokes y la '
          'fluorescencia, la entropía de Clausius, la síntesis electromagnética de Maxwell, la mecánica estadística de '
          'Boltzmann, el interferómetro de Michelson-Morley, las ondas de radio de Hertz, los rayos X de Röntgen, el '
          'electrón de Thomson y la radiactividad de Marie y Pierre Curie.'},
 {'id': 'era3',
  'short': 'III · Relatividad & Cuántica (1900–1929)',
  'title': 'Era III · Relatividad Espaciotemporal, Simetrías de Noether, Átomo Cuántico & Expansión Cósmica',
  'span': '1900 – 1929',
  'desc': 'El cuanto de acción de Planck, el grupo de Lorentz-Poincaré, el Annus Mirabilis de Einstein (1905), el '
          'núcleo atómico de Rutherford, los saltos cuánticos de Bohr, la Relatividad General (1915), el teorema de '
          'Noether, la dispersión de Compton, las ondas de materia de De Broglie, la estadística de Bose-Einstein, la '
          'exclusión de Pauli, la mecánica de Heisenberg-Schrödinger, Solvay 1927, la ecuación de Dirac y la expansión '
          'del universo de Hubble-Lemaître.'},
 {'id': 'era4',
  'short': 'IV · Nuclear, QFT & Modelo Estándar (1931–1973)',
  'title': 'Era IV · Astrofísica Relativista, Materia Condensada, QED, Información & Modelo Estándar',
  'span': '1931 – 1973',
  'desc': 'El límite de Chandrasekhar y el colapso de Oppenheimer, el neutrón de Chadwick y la interacción débil de '
          'Fermi, el entrelazamiento EPR, las transiciones de fase y superfluidez de Landau, la línea de mundo de '
          'Wheeler, el transistor y la teoría BCS de Bardeen, la entropía en bits de Shannon, la holografía óptica de '
          'Gabor, la QED de Feynman, las teorías gauge de Yang-Mills, la violación de paridad de C. S. Wu, el '
          'mecanismo de Higgs, el teorema de Bell, los quarks de Gell-Mann, el CMB de Penzias-Wilson, la unificación '
          'electrodébil de Weinberg-Salam-Glashow, el grupo de renormalización de Kenneth Wilson y la libertad '
          'asintótica de la QCD.'},
 {'id': 'era5',
  'short': 'V · Gravedad Cuántica & Frontera (1974–2019)',
  'title': 'Era V · Agujeros Negros, Complejidad, Topología Cuántica, Holografía AdS/CFT & Multimensajeros',
  'span': '1974 – 2019',
  'desc': 'La radiación y entropía de agujeros negros de Bekenstein-Hawking, las estructuras disipativas fuera del '
          'equilibrio de Prigogine, el efecto Hall cuántico topológico de von Klitzing-Thouless, la violación '
          "experimental de Bell y teleportación de Aspect-Clauser-Zeilinger, el principio holográfico de 't "
          'Hooft-Susskind, la dualidad AdS/CFT de Maldacena, la energía oscura de Perlmutter-Schmidt-Riess, la '
          'oscilación de neutrinos de Kajita-McDonald, el descubrimiento del bosón de Higgs en el LHC, las ondas '
          'gravitacionales en LIGO y la primera imagen del horizonte de sucesos M87* por el EHT.'}]

HISTORICAL_MILESTONES = [{'id': '0250ac',
  'sort_year': -250,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '250 a.C. · Arquímedes',
  'year': '250 a.C.',
  'author': 'Arquímedes de Siracusa',
  'work': 'Sobre el Equilibrio de los Planos & Sobre los Cuerpos Flotantes',
  'category': 'ESTÁTICA, HIDROSTÁTICA & CÁLCULO INFINITESIMAL',
  'institution': 'Siracusa, Magna Grecia (Sicilia) · Correspondencia con la Biblioteca de Alejandría',
  'collaborators': 'Conón de Samos, Eratóstenes de Cirene, Dositeo de Pelusio',
  'wiki_title': 'Archimedes',
  'image_url': 'assets/milestones/0250ac.jpg',
  'image_caption': 'Arquímedes de Siracusa (287–212 a.C.), fundador de la física matemática, la estática y la '
                   'hidrostática.',
  'primary_url': 'https://www.archimedespalimpsest.org/',
  'primary_label': "Explorar el Palimpsesto de Arquímedes ('El Método de los Teoremas Mecánicos') ↗",
  'quote': '«Dadme un punto de apoyo y moveré el mundo.» (Δῶς μοι πᾶ στῶ καὶ τὰν γᾶν κινάσω)',
  'crisis_previa': 'La filosofía natural griega carecía de una formulación axiomática cuantitativa que vinculara la '
                   'geometría deductiva de Euclides con las fuerzas mecánicas, el centro de gravedad y el equilibrio '
                   'de los fluidos.',
  'summary': 'Fundación de la física matemática en la Antigüedad. Arquímedes axiomatiza la estática deduciendo la ley '
             'de los momentos de la palanca y el concepto geométrico de **centro de gravedad** (baricentro). En su '
             'tratado *Sobre los cuerpos flotantes*, formula el principio fundamental de la hidrostática y utiliza en '
             '*El Método* sumas infinitas de secciones indivisibles que anticipan en diecinueve siglos el cálculo '
             'integral de Newton y Leibniz.',
  'experimento_clave': 'Determinación no destructiva de la densidad de la corona votiva del rey Hierón II mediante el '
                       'desplazamiento volumétrico y la pérdida aparente de peso sumergido en agua (¡Eureka!), además '
                       'de las poleas compuestas (polipastos) y el tornillo hidráulico.',
  'equation': '\\mathbf{F}_{\\text{empuje}} = -\\rho_{\\text{fluido}} \\, V_{\\text{sumergido}} \\, \\mathbf{g}, '
              '\\qquad \\sum_{i} \\boldsymbol{\\tau}_i = \\sum_{i} (\\mathbf{r}_i \\times \\mathbf{F}_i) = \\mathbf{0}',
  'equation_secondary': '\\mathbf{R}_{\\text{CM}} = \\frac{1}{M}\\int \\mathbf{r}\\,\\rho(\\mathbf{r})\\,d^3r, \\qquad '
                        '\\nabla P = \\rho_{\\text{fluido}} \\mathbf{g}',
  'eq_terms': ['F_empuje: Fuerza vertical ascendente igual al peso del volumen de fluido desalojado',
               'τ = r × F: Momento de torsión (torque) cuyo equilibrio rige la ley de la palanca F₁d₁ = F₂d₂',
               'R_CM: Centro de masas obtenido por integración infinitesimal (método mecánico de exhaución)'],
  'eq_notes': 'El principio de Arquímedes es la integral superficial del tensor de presiones hidrostáticas (−∮ P dA = '
              '∫ ∇P dV = ρ_f V g) sobre un cuerpo sumergido.',
  'legacy': "Inspiró directamente a Galileo ('el sobrehumano Arquímedes'), Huygens y Newton, sentando las bases de la "
            'mecánica de medios continuos y la ingeniería naval.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Hidrostática & Presión de Turgencia) →',
                     'reason': 'El equilibrio hidrostático de presiones de Arquímedes es el punto de partida para '
                               'entender la presión de turgencia celular y la columna hidrostática en el xilema.'}},
 {'id': '1021',
  'sort_year': 1021,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1021 · Alhazen',
  'year': '1021',
  'author': 'Ibn al-Haytham (Alhazen)',
  'work': 'Kitāb al-Manāẓir (El Libro de la Óptica / De Aspectibus)',
  'category': 'ÓPTICA GEOMÉTRICA, CÁMARA OSCURA & MÉTODO CIENTÍFICO EXPERIMENTAL',
  'institution': 'El Cairo (Dar al-Ilm) & Basora',
  'collaborators': 'Recepción posterior por Witelo, Roger Bacon, Johannes Kepler y René Descartes',
  'wiki_title': 'Ibn_al-Haytham',
  'image_url': 'assets/milestones/1021.jpg',
  'image_caption': 'Ibn al-Haytham (Alhazen, 965–1040), padre de la óptica moderna y pionero del método '
                   'hipotético-deductivo experimental.',
  'primary_url': 'https://archive.org/details/opticaethesauru00alha',
  'primary_label': "Consultar 'Opticae Thesaurus' (Edición Latina de 1572 del Kitāb al-Manāẓir) ↗",
  'quote': '«El deber del hombre que investiga los escritos de los científicos, si su meta es conocer la verdad, es '
           'convertirse en enemigo de todo lo que lee y someterlo a prueba desde todos los ángulos.»',
  'crisis_previa': "Durante más de mil años predominó la teoría griega de la 'extramisión' (Euclides, Ptolomeo), según "
                   'la cual los ojos humanos emiten rayos visuales activos que palpan los objetos externos.',
  'summary': 'Refundación experimental de la óptica física y fisiológica. Ibn al-Haytham refuta definitivamente la '
             'teoría de la extramisión demostrando mediante experimentos controlados con cámaras oscuras, lentes y '
             'espejos esféricos/parabólicos que la visión ocurre por **intromisión** de rayos luminosos que viajan en '
             'línea recta desde cada punto del objeto iluminado hacia la pupila. Formula además el principio de tiempo '
             'mínimo del camino óptico (precursor del principio de Fermat).',
  'experimento_clave': 'Experimento de la cámara oscura (*Al-Bayt al-Muthlim*) con múltiples linternas exteriores: '
                       'demostró que los rayos de luz se cruzan en el pequeño orificio proyectando una imagen '
                       'invertida sin interferir ni mezclarse entre sí en el aire.',
  'equation': '\\theta_{\\text{incidencia}} = \\theta_{\\text{reflexión}}, \\qquad (\\hat{\\mathbf{k}}_{\\text{inc}} '
              '\\times \\hat{\\mathbf{n}}) \\cdot \\hat{\\mathbf{k}}_{\\text{refl}} = 0, \\qquad \\delta \\int '
              'n(\\mathbf{r})\\,ds = 0',
  'equation_secondary': '\\frac{1}{f} = \\frac{1}{d_o} + \\frac{1}{d_i}, \\qquad M = -\\frac{d_i}{d_o}',
  'eq_terms': ['n(r): Índice de refracción óptico del medio que gobierna la velocidad de fase v = c / n',
               '∫ n(r) ds: Camino óptico estacionario (principio variacional de Alhazen-Fermat)',
               'k̂_inc, k̂_refl, n̂: Vectores directores del rayo incidente, reflejado y normal coplanares'],
  'eq_notes': 'Sus siete volúmenes del Kitāb al-Manāẓir establecieron el protocolo moderno de hipótesis matemática, '
              'control de variables e instrumentación repetible.',
  'legacy': 'Hizo posible la invención del telescopio y el microscopio en el siglo XVII y fundamentó la óptica '
            'geométrica y radiométrica moderna.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología y Óptica (Óptica de Placas Dieléctricas) →',
                     'reason': 'El trazado de rayos con reflexión y refracción interna en interfaces desarrollado por '
                               'Alhazen es la base del modelo de placas foliares de Stokes y PROSPECT.'}},
 {'id': '1543',
  'sort_year': 1543,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1543 · Copérnico',
  'year': '1543',
  'author': 'Nicolás Copérnico (Mikolaj Kopernik)',
  'work': 'De revolutionibus orbium coelestium',
  'category': 'REVOLUCIÓN HELIOCÉNTRICA, COSMOLOGÍA & PRINCIPIO COPERNICANO',
  'institution': 'Observatorio de Frombork (Frauenburg) & Universidad de Cracovia / Bolonia / Padua',
  'collaborators': 'Georg Joachim Rheticus (quien impulsó la publicación en Núremberg, 1543), Aristarco de Samos '
                   '(precursor)',
  'wiki_title': 'Nicolaus_Copernicus',
  'image_url': 'assets/milestones/1543.jpg',
  'image_caption': 'Nicolás Copérnico (1473–1543), retratado en el Ayuntamiento de Toruń (c. 1580).',
  'primary_url': 'https://cudl.lib.cam.ac.uk/view/PR-ADAMS-00003-00054-00003/1',
  'primary_label': "Examinar Primera Edición de 'De revolutionibus orbium coelestium' (1543) ↗",
  'quote': '«En el centro de todo reside el Sol. Pues, ¿quién colocaría esta lámpara de un templo bellísimo en otro '
           'lugar o en uno mejor que aquel desde donde puede iluminarlo todo simultáneamente?»',
  'crisis_previa': 'El sistema geocéntrico ptolemaico (*Almagesto*) requería decenas de epiciclos, deferentes y puntos '
                   'ecuantes artificiales para ajustar el movimiento retrógrado aparente de Marte, Júpiter y Saturno, '
                   'violando la propia uniformidad circular que postulaba.',
  'summary': 'El giro cosmológico que inauguró la ciencia moderna. Copérnico desplaza a la Tierra del centro inmóvil '
             'del universo y la sitúa como un planeta más dotado de triple movimiento: rotación diurna sobre su eje, '
             'traslación anual alrededor del Sol y precesión equinoccial. Demuestra que el movimiento retrógrado '
             'planetario no es un retroceso físico real, sino un efecto cinemático de perspectiva relativista cuando '
             'la Tierra adelanta o es adelantada en su órbita.',
  'experimento_clave': 'Reordenamiento geométrico riguroso de las distancias planetarias relativas en unidades '
                       'astronómicas (UA) a partir de los ángulos de máxima elongación de Mercurio y Venus y las '
                       'oposiciones de los planetas exteriores.',
  'equation': '\\frac{1}{P_{\\text{sinódico}}} = \\left|\\frac{1}{T_{\\oplus}} - '
              '\\frac{1}{T_{\\text{planeta}}}\\right|, \\qquad \\mathbf{r}_{\\text{aparente}}(t) = '
              '\\mathbf{r}_{\\text{planeta}}(t) - \\mathbf{r}_{\\oplus}(t)',
  'equation_secondary': 'a_{\\text{inf}} = 1\\,\\text{UA}\\cdot \\sin(\\varepsilon_{\\text{máx}}), \\qquad '
                        '\\omega_{\\oplus} = \\frac{2\\pi}{T_{\\text{sidéreo}}} \\approx 7.292 \\times 10^{-5}\\text{ '
                        'rad/s}',
  'eq_terms': ['P_sinódico: Periodo observable entre dos conjunciones u oposiciones sucesivas vistas desde la Tierra',
               'T_⊕, T_planeta: Periodos orbitales heliocéntricos reales de la Tierra y del planeta',
               'r_aparente(t): Vector posición geocéntrico cuya proyección explica los bucles retrógrados'],
  'eq_notes': 'El Principio Copernicano (ningún observador ocupa una posición privilegiada en el cosmos) evolucionó '
              'hasta convertirse en el Principio Cosmológico de homogeneidad e isotropía de Einstein-Friedmann.',
  'legacy': 'Desencadenó la Revolución Científica, obligando a Galileo y Newton a construir una nueva física inercial '
            'donde una Tierra en movimiento a $30\\text{ km/s}$ no deje atrás a los objetos en su superficie.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Geometría Solar & Radiación Incidente Rg) →',
                     'reason': 'La geometría orbital heliocéntrica determina el ángulo cenital solar y el forzamiento '
                               'radiativo Rg que alimenta nuestro Gemelo Digital en la División 1.'}},
 {'id': '1609',
  'sort_year': 1609,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1609 · Kepler',
  'year': '1609',
  'author': 'Johannes Kepler',
  'work': 'Astronomia Nova (1609) & Harmonices Mundi (1619)',
  'category': 'LEYES DEL MOVIMIENTO PLANETARIO, ÓRBITAS ELÍPTICAS & ASTROFÍSICA',
  'institution': 'Observatorio de Uraniborg / Praga (Matemático Imperial de Rodolfo II)',
  'collaborators': 'Tycho Brahe (cuyos 20 años de observaciones de Marte con precisión de 1 minuto de arco hicieron '
                   'posible el descubrimiento)',
  'wiki_title': 'Johannes_Kepler',
  'image_url': 'assets/milestones/1609.jpg',
  'image_caption': 'Johannes Kepler (1571–1630), descubridor de las tres leyes matemáticas de la dinámica orbital '
                   'planetaria.',
  'primary_url': 'https://archive.org/details/Astronomianova00Kepl',
  'primary_label': "Consultar Edición Original de 'Astronomia Nova' de Johannes Kepler (1609) ↗",
  'quote': '«Me había propuesto demostrar que la órbita de Marte es un círculo perfecto, pero una diferencia de ocho '
           'minutos de arco en las observaciones de Tycho Brahe me obligó a reformar toda la astronomía.»',
  'crisis_previa': 'Incluso el modelo heliocéntrico de Copérnico seguía aferrado al dogma platónico de que los cuerpos '
                   'celestes solo podían moverse en combinaciones de círculos perfectos a velocidad constante, '
                   'acumulando errores de varios grados en la posición de Marte.',
  'summary': 'Ruptura de dos milenios de dogma circular en favor de la precisión empírica. Tras años de cálculos '
             'heroicos sobre las tablas marcianas de Tycho Brahe, Kepler descubre sus **Tres Leyes Universales**: 1) '
             'Los planetas describen **elipses** con el Sol en uno de sus focos; 2) El radio vector barre **áreas '
             'iguales en tiempos iguales** (conservación del momento angular); y 3) El cuadrado del periodo orbital es '
             'proporcional al **cubo del semieje mayor** ($T^2 \\propto a^3$).',
  'experimento_clave': 'Triangulación de la órbita de Marte desde distintas posiciones de la órbita terrestre '
                       'separadas por el periodo marciano de $687$ días, descartando un modelo tras otro por una '
                       "discrepancia de apenas $8'$ de arco.",
  'equation': 'r(\\theta) = \\frac{a(1 - e^2)}{1 + e\\cos\\theta}, \\qquad \\frac{dA}{dt} = \\frac{1}{2} r^2 '
              '\\dot{\\theta} = \\frac{L}{2m} = \\text{cte}, \\qquad \\frac{T^2}{a^3} = \\frac{4\\pi^2}{G(M_\\odot + '
              'm)}',
  'equation_secondary': 'M(t) = E - e\\sin E = \\frac{2\\pi}{T}(t - t_0), \\qquad e = \\sqrt{1 + \\frac{2 '
                        'E_{\\text{mec}} L^2}{m (G M_\\odot m)^2}}',
  'eq_terms': ['a, e: Semieje mayor y excentricidad orbital de la sección cónica elíptica (0 ≤ e < 1)',
               'dA/dt = L / 2m: Velocidad areolar constante equivalente a la conservación del momento angular L',
               'M = E - e sin E: Ecuación trascendente de Kepler que vincula la anomalía excéntrica E con el tiempo t'],
  'eq_notes': 'Las tres leyes cinemáticas de Kepler fueron la piedra de Rosetta que permitió a Isaac Newton deducir en '
              '1687 que la fuerza gravitatoria decae exactamente como 1/r².',
  'legacy': 'Gobierna desde la astrodinámica de satélites artificiales (como Sentinel-2 y Landsat) y sondas '
            'interplanetarias hasta el descubrimiento moderno de exoplanetas y la masa del agujero negro supermasivo '
            'Sgr A*.',
  'lab_connection': {'div': 'latente',
                     'label': 'Ir a División 5 · Dinámica Latente (Integración Simpléctica de Órbitas) →',
                     'reason': 'La conservación exacta del momento angular y la energía en órbitas cerradas de Kepler '
                               'requiere integradores simplécticos como Störmer-Verlet estudiados en la División 5.'}},
 {'id': '1638',
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1638 · Galileo',
  'year': '1638',
  'author': 'Galileo Galilei',
  'work': 'Discorsi e Dimostrazioni Matematiche intorno a due nuove scienze',
  'category': 'CINEMÁTICA EXPERIMENTAL & INVARIANZA INERCIAL',
  'institution': 'Arcetri (Florencia) & Universidad de Padua · Italia',
  'collaborators': 'Publicación en Leiden (Elzevir) · Interlocutores: Salviati, Sagredo y Simplicio',
  'image_url': 'assets/milestones/1638.jpg',
  'image_caption': 'Galileo Galilei retratado por Justus Sustermans (1636). Galería Uffizi, Florencia.',
  'primary_url': 'https://archive.org/details/discorsiedimostr00gali',
  'primary_label': "Examinar Edición Príncipe de los 'Discorsi' de Galileo (1638, Leiden) ↗",
  'quote': '«La filosofía está escrita en ese grandísimo libro que tenemos abierto ante los ojos —quiero decir, el '
           'universo—, pero no se puede entender si antes no se aprende a entender la lengua y los caracteres en que '
           'está escrito. Está escrito en lengua matemática.»',
  'crisis_previa': 'La física escolástica aristotélica sostenía que los cuerpos más pesados caen con velocidad '
                   'proporcional a su peso y que todo movimiento horizontal requiere un motor continuo en contacto '
                   'para no detenerse.',
  'summary': 'Fundación de la física matemática experimental moderna. Galileo demuestra que en ausencia de resistencia '
             'del medio todos los cuerpos caen con idéntica aceleración constante independientemente de su masa, '
             'descubre la ley cuadrática del espacio recorrido ($s \\propto t^2$), descompone el movimiento parabólico '
             'en componentes ortogonales independientes y formula el principio de relatividad galileana.',
  'experimento_clave': 'Planos inclinados de bronce pulido con campanas acústicas equidistantes y relojes de agua '
                       '(clepsidras) para diluir la gravedad y medir con precisión de fracciones de pulso que las '
                       'distancias recorridas en tiempos iguales siguen la progresión de los números impares $1, 3, 5, '
                       '7\\dots$',
  'equation': "s(t) = v_0 t + \\frac{1}{2} g t^2, \\qquad \\mathbf{x}' = \\mathbf{x} - \\mathbf{V}t, \\quad "
              "\\mathbf{a}' = \\mathbf{a}",
  'equation_secondary': 'T_{\\text{péndulo}} = 2\\pi \\sqrt{\\frac{L}{g}}, \\qquad y(x) = x \\tan\\theta - \\frac{g}{2 '
                        'v_0^2 \\cos^2\\theta} x^2',
  'eq_terms': ['s(t): Desplazamiento cinemático cuadrático bajo aceleración gravitatoria uniforme g',
               "x' = x - Vt: Transformación de coordenadas del Grupo de Galileo entre sistemas inerciales",
               "a' = a: Invarianza de las leyes dinámicas bajo traslaciones de velocidad uniforme"],
  'eq_notes': 'La invarianza inercial de Galileo (el experimento bajo cubierta de un navío en movimiento uniforme) '
              'constituye la primera simetría relativista de la historia de la física.',
  'legacy': 'Abrió la vía directa a las leyes de Newton, estableció la equivalencia entre masa inercial y gravitatoria '
            'que inspiraría a Einstein tres siglos después e inauguró el método científico moderno.',
  'lab_connection': {'div': 'latente',
                     'label': 'Ir a División 5 · Dinámica Latente (Péndulo y Conservación) →',
                     'reason': 'El péndulo físico descubierto por Galileo es precisamente el sistema hamiltoniano no '
                               'lineal que integramos con redes neuronales simplécticas en la División 5.'},
  'sort_year': 1638.0},
 {'id': '1678',
  'sort_year': 1678,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1678 · Huygens',
  'year': '1678',
  'author': 'Christiaan Huygens',
  'work': 'Traité de la Lumière (1678/1690) & Horologium Oscillatorium (1673)',
  'category': 'TEORÍA ONDULATORIA DE LA LUZ, FUERZA CENTRÍFUGA & SINCRONIZACIÓN',
  'institution': 'Académie Royale des Sciences, París & La Haya · Países Bajos',
  'collaborators': 'Gottfried Wilhelm Leibniz, Antonie van Leeuwenhoek, Isaac Newton',
  'wiki_title': 'Christiaan_Huygens',
  'image_url': 'assets/milestones/1678.jpg',
  'image_caption': 'Christiaan Huygens (1629–1695), creador del principio de frentes de onda secundarios y del reloj '
                   'de péndulo cicloidal.',
  'primary_url': 'https://archive.org/details/traitdelalumir00huyg',
  'primary_label': "Leer 'Traité de la Lumière' de Christiaan Huygens (Edición de Leiden, 1690) ↗",
  'quote': '«Cada partícula de la materia en la que se propaga una onda no solo debe comunicar su movimiento a la '
           'partícula siguiente en línea recta, sino necesariamente a todas las demás que la tocan, formándose '
           'alrededor de cada partícula una onda particular.»',
  'crisis_previa': 'La teoría corpuscular de la luz no podía explicar por qué dos haces luminosos se cruzan sin '
                   'colisionar ni dispersarse como proyectiles, ni podía dar cuenta de la misteriosa doble refracción '
                   '(birrefringencia) recién descubierta en el espato de Islandia.',
  'summary': 'Formulación de la **Teoría Ondulatoria de la Luz**. Huygens postula que cada punto de un frente de onda '
             'luminoso actúa como fuente puntual de ondas esféricas secundarias, cuya envolvente geométrica construye '
             'el frente de onda en el instante posterior (**Principio de Huygens**). Con esta construcción geométrica '
             'deduce la ley de Snell ($n_1 \\sin\\theta_1 = n_2 \\sin\\theta_2$ con $v = c/n$) y explica la '
             'birrefringencia mediante ondas secundarias elipsoidales en cristales anisótropos.',
  'experimento_clave': 'Explicación de la doble refracción del espato de Islandia (calcita) y el descubrimiento en '
                       '1665 de la **sincronización en antifase de dos relojes de péndulo** acoplados por una viga de '
                       'madera (primer fenómeno de sincronización no lineal de la historia).',
  'equation': 'n_1 \\sin\\theta_1 = n_2 \\sin\\theta_2 \\iff \\frac{\\sin\\theta_1}{\\sin\\theta_2} = '
              '\\frac{v_1}{v_2}, \\qquad a_{\\text{centrípeta}} = \\frac{v^2}{r} = \\omega^2 r',
  'equation_secondary': 'U(P) = -\\frac{i}{\\lambda}\\iint_{\\Sigma} '
                        'U(Q)\\,\\frac{e^{ikr}}{r}\\cos(\\hat{\\mathbf{n}}, \\mathbf{r})\\,dS, \\qquad '
                        'T_{\\text{cicloide}} = 4\\pi\\sqrt{\\frac{R}{g}}',
  'eq_terms': ['U(P): Integral de difracción de Huygens-Fresnel-Kirchhoff como superposición de ondas secundarias',
               'v_1 / v_2 = n_2 / n_1: Predicción ondulatoria de que la luz viaja más lento en medios más densos',
               'a_c = v²/r: Aceleración centrípeta deducida por Huygens en su Horologium Oscillatorium (1673)'],
  'eq_notes': 'Feynman demostró en 1948 que el Principio de Huygens de superposición de frentes de onda secundarios es '
              'la manifestación óptica directa de la Integral de Caminos cuántica.',
  'legacy': 'Fundamentó la óptica ondulatoria, la cristalografía óptica anisótropa, la cronometría de precisión y la '
            'teoría moderna de sincronización de osciladores acoplados.',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Frentes de Onda en Medios Anisótropos) →',
                     'reason': 'La construcción de frentes de onda elipsoidales de Huygens en cristales anisótropos es '
                               'idéntica a la propagación fonónica anisótropa en el xilema de la División 2.'}},
 {'id': '1687',
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1687 · Newton',
  'year': '1687',
  'author': 'Sir Isaac Newton',
  'work': 'Philosophiae Naturalis Principia Mathematica',
  'category': 'MECÁNICA CLÁSICA & GRAVITACIÓN UNIVERSAL',
  'institution': 'Trinity College, Universidad de Cambridge · Royal Society, Londres',
  'collaborators': 'Impulsado y editado por Edmond Halley · Correspondencia con Robert Hooke y Gottfried Leibniz',
  'image_url': 'assets/milestones/1687.jpg',
  'image_caption': 'Sir Isaac Newton retratado por Sir Godfrey Kneller (1689). Trinity College, Cambridge.',
  'primary_url': 'https://cudl.lib.cam.ac.uk/view/PR-ADV-B-00039-00001/1',
  'primary_label': 'Examinar Manuscrito Original con Anotaciones de Newton (Cambridge Digital Library) ↗',
  'quote': '«No sé lo que puedo parecer al mundo, pero para mí mismo parece que sólo he sido como un niño jugando en '
           'la orilla del mar... mientras el gran océano de la verdad yacía todo sin descubrir ante mí.»',
  'crisis_previa': 'Existía una fractura cosmológica total entre la física sublunar terrestre (caída de graves, '
                   'rozamiento) y la astronomía celeste (las tres leyes empíricas de Kepler sobre órbitas elípticas '
                   'planetarias), sin una causa dinámica común.',
  'summary': 'Publicación cumbre de la Revolución Científica. Newton establece los tres axiomas del movimiento, '
             'inventa el cálculo diferencial e integral (método de las fluxiones) y demuestra geométrica y '
             'analíticamente que una fuerza central atractiva inversamente proporcional al cuadrado de la distancia '
             'produce necesariamente secciones cónicas keplerianas, unificando la caída de una manzana con la órbita '
             'de la Luna.',
  'experimento_clave': 'Cálculo comparativo de la aceleración centrípeta lunar ($a_L \\approx 2.72 \\times '
                       '10^{-3}\\text{ m/s}^2$) frente a la gravedad terrestre en superficie ($g \\approx 9.81\\text{ '
                       'm/s}^2$) a una distancia de $60$ radios terrestres: $g / a_L \\approx 3600 = 60^2$, junto al '
                       'experimento del cubo giratorio de agua y la descomposición espectral de la luz blanca con '
                       'prismas.',
  'equation': '\\mathbf{F} = \\frac{d\\mathbf{p}}{dt} = m\\frac{d^2\\mathbf{r}}{dt^2}, \\qquad '
              '\\mathbf{F}_{\\text{grav}} = -G \\frac{m_1 m_2}{r^2} \\hat{\\mathbf{r}}',
  'equation_secondary': '\\nabla^2 \\Phi_{\\text{grav}} = 4\\pi G \\rho(\\mathbf{r}), \\qquad r(\\theta) = \\frac{L^2 '
                        '/ (G M m^2)}{1 + e \\cos\\theta}',
  'eq_terms': ['p = mv: Cantidad de movimiento (momento lineal) cuya tasa temporal iguala la fuerza neta',
               'G: Constante de gravitación universal (6.674 × 10⁻¹¹ N·m²/kg²)',
               'Φ_grav: Potencial escalar gravitatorio gobernado por la ecuación elíptica de Poisson'],
  'eq_notes': 'Unificación exacta de la mecánica terrestre y la mecánica celeste bajo ecuaciones diferenciales '
              'ordinarias de segundo orden en tiempo absoluto.',
  'legacy': 'Estableció el paradigma mecanicista determinista que gobernó la ciencia durante más de dos siglos y '
            'constituye el límite de campo débil y bajas velocidades ($v \\ll c$) de la Relatividad General.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología y Óptica (Espectroscopía) →',
                     'reason': "La descomposición espectral de la luz descubierta por Newton en su 'Opticks' "
                               'fundamenta toda la espectroscopía de reflectancia foliar PROSPECT-SAIL.'},
  'sort_year': 1687.0},
 {'id': '1738',
  'sort_year': 1738,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1738 · Bernoulli & Euler',
  'year': '1738',
  'author': 'Daniel Bernoulli & Leonhard Euler',
  'work': 'Hydrodynamica (1738) & Principes généraux du mouvement des fluides (1757)',
  'category': 'DINÁMICA DE FLUIDOS, CONSERVACIÓN DE ENERGÍA HIDRÁULICA & MEDIOS CONTINUOS',
  'institution': 'Academia de Ciencias de San Petersburgo, Universidad de Basilea & Academia de Berlín',
  'collaborators': "Johann Bernoulli, Jean le Rond d'Alembert",
  'wiki_title': 'Leonhard_Euler',
  'image_url': 'assets/milestones/1738.jpg',
  'image_caption': 'Leonhard Euler (1707–1783), quien junto a Daniel Bernoulli formuló las ecuaciones en derivadas '
                   'parciales de la dinámica de fluidos y de cuerpos rígidos.',
  'primary_url': 'https://archive.org/details/hydrodynamicasiv00bern',
  'primary_label': "Consultar 'Hydrodynamica' de Daniel Bernoulli (Edición de Estrasburgo, 1738) ↗",
  'quote': '«Dado que la fábrica del universo es perfectísima y obra de un Creador sapientísimo, nada sucede en el '
           'mundo en lo que no brille alguna razón de máximo o de mínimo.» — Leonhard Euler.',
  'crisis_previa': 'Las leyes de Newton estaban formuladas exclusivamente para masas puntuales discretas; nadie sabía '
                   'cómo aplicar la conservación de energía y momento a un medio fluido continuo deformable ni cómo se '
                   'relacionaban la presión interna y la velocidad de una corriente.',
  'summary': 'Nacimiento de la **Mecánica de Fluidos** y primera aparición de ecuaciones en derivadas parciales para '
             "campos continuos. Daniel Bernoulli aplica el principio de conservación de las 'fuerzas vivas' (*vis "
             'viva*) al flujo de un líquido, descubriendo que un aumento en la velocidad del fluido implica '
             'necesariamente una caída en su presión estática (y anticipando además la teoría cinética de los gases). '
             'Leonhard Euler generaliza el resultado formulando las **Ecuaciones de Euler** en coordenadas espaciales '
             'fijas (descripción euleriana con derivada material $D/Dt = \\partial_t + \\mathbf{u}\\cdot\\nabla$).',
  'experimento_clave': 'Medición manométrica de la caída de presión en estrechamientos de tuberías (efecto '
                       'Venturi-Bernoulli) y velocidad de efusión de Torricelli ($v = \\sqrt{2gh}$).',
  'equation': 'P + \\frac{1}{2}\\rho v^2 + \\rho g z = \\text{constante}, \\qquad \\frac{\\partial \\rho}{\\partial t} '
              '+ \\nabla \\cdot (\\rho \\mathbf{u}) = 0',
  'equation_secondary': '\\rho\\left(\\frac{\\partial \\mathbf{u}}{\\partial t} + '
                        '(\\mathbf{u}\\cdot\\nabla)\\mathbf{u}\\right) = -\\nabla P + \\rho \\mathbf{g}',
  'eq_terms': ['P + ½ρv² + ρgz: Trinomio energético de Bernoulli (presión estática + presión dinámica + potencial '
               'gravitatorio)',
               '∂_t u + (u·∇)u: Derivada material convectiva de Euler que captura la no-linealidad advectiva del '
               'fluido',
               '∂_t ρ + ∇·(ρu) = 0: Ecuación diferencial local de continuidad (conservación de la masa)'],
  'eq_notes': 'El término advectivo no lineal (u·∇)u introducido por Euler en 1757 es la fuente matemática universal '
              'de las ondas de choque, los vórtices y la turbulencia.',
  'legacy': 'Pilar de la aerodinámica (sustentación de perfiles alares), la ingeniería hidráulica, la hemodinámica '
            'cardiovascular y el transporte vascular en plantas.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Hidráulica Vascular & Cavitación) →',
                     'reason': 'El balance de presión hidrostática, potencial gravitatorio y caída de presión en '
                               'conductos de Bernoulli-Euler rige el ascenso de savia y la cavitación en la División '
                               '1.'}},
 {'id': '1788',
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1788 · Lagrange & Hamilton',
  'year': '1788',
  'author': 'Joseph-Louis Lagrange & William Rowan Hamilton',
  'work': 'Mécanique Analytique (1788) & On a General Method in Dynamics (1834)',
  'category': 'CÁLCULO VARIACIONAL, ACCIÓN ESTACIONARIA & GEOMETRÍA SIMPLÉCTICA',
  'institution': 'Académie des Sciences, París & Trinity College, Dublín',
  'collaborators': 'Leonhard Euler, Pierre-Louis Moreau de Maupertuis, Carl Gustav Jacob Jacobi',
  'image_url': 'assets/milestones/1788.jpg',
  'image_caption': 'Joseph-Louis Lagrange (1736–1813), arquitecto de la mecánica analítica y el cálculo de '
                   'variaciones.',
  'primary_url': 'https://archive.org/details/mcaniqueanalyt00lagr',
  'primary_label': "Consultar 'Mécanique Analytique' de Lagrange (Edición Original de París, 1788) ↗",
  'quote': '«No se encontrarán figuras en esta obra. Los métodos que expongo no requieren ni construcciones ni '
           'razonamientos geométricos o mecánicos, sino únicamente operaciones algebraicas sujetas a una marcha '
           'regular y uniforme.»',
  'crisis_previa': 'La formulación vectorial newtoniana exigía conocer todas las fuerzas de ligadura geométrica en '
                   'coordenadas cartesianas, volviéndose intratable en sistemas multicuerpo con restricciones curvas o '
                   'grados de libertad internos.',
  'summary': 'Revolución variacional y geométrica de la física. En lugar de integrar fuerzas vectoriales locales '
             'instante a instante, la naturaleza selecciona globalmente aquella trayectoria en el espacio de '
             'configuración que hace estacionaria la integral funcional de Acción $\\mathcal{S}[q(t)]$. Hamilton '
             'transforma luego este sistema en un flujo de primer orden en el espacio de fases $(q_i, p_i)$ que '
             'preserva el volumen simpléctico (Teorema de Liouville).',
  'experimento_clave': 'Resolución analítica del problema de la braquistócrona, las perturbaciones seculares '
                       'planetarias de tres cuerpos y la analogía óptico-mecánica de Hamilton (donde las trayectorias '
                       'mecánicas son rayos ortogonales a los frentes de onda de igual acción, anticipando '
                       'directamente la mecánica ondulatoria de Schrödinger).',
  'equation': '\\delta \\mathcal{S} = \\delta \\int_{t_1}^{t_2} L(q_i, \\dot{q}_i, t)\\,dt = 0 \\implies '
              '\\frac{d}{dt}\\left(\\frac{\\partial L}{\\partial \\dot{q}_i}\\right) - \\frac{\\partial L}{\\partial '
              'q_i} = 0',
  'equation_secondary': '\\dot{q}_i = \\frac{\\partial \\mathcal{H}}{\\partial p_i}, \\quad \\dot{p}_i = '
                        '-\\frac{\\partial \\mathcal{H}}{\\partial q_i}, \\qquad \\frac{df}{dt} = \\{f, '
                        '\\mathcal{H}\\}_{\\text{Poisson}} + \\frac{\\partial f}{\\partial t}',
  'eq_terms': ['L = T - V: Función lagrangiana (exceso de energía cinética sobre energía potencial)',
               'S[q]: Funcional escalar de Acción con dimensiones de [Energía × Tiempo] (mismas que ħ)',
               'H(q,p) = Σ p_i q̇_i - L: Hamiltoniano generador de la evolución temporal en el espacio de fases'],
  'eq_notes': 'El principio de acción estacionaria δS = 0 y los corchetes de Poisson constituyen el puente estructural '
              'universal hacia la cuantización canónica y las integrales de camino de Feynman.',
  'legacy': 'Toda la física teórica moderna —desde el Modelo Estándar de partículas y la Relatividad General (acción '
            'de Einstein-Hilbert) hasta las Redes Neuronales Hamiltonianas (HNN)— se formula mediante lagrangianos y '
            'hamiltonianos.',
  'lab_connection': {'div': 'latente',
                     'label': 'Ir a División 5 · Dinámica Latente (Flujo Simpléctico) →',
                     'reason': 'El integrador simpléctico Störmer-Verlet de la División 5 preserva exactamente la '
                               'estructura hamiltoniana de espacio de fases formulada por Lagrange y Hamilton.'},
  'sort_year': 1788.0},
 {'id': '1801',
  'sort_year': 1801,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1801 · Young & Fresnel',
  'year': '1801',
  'author': 'Thomas Young & Augustin-Jean Fresnel',
  'work': 'On the Theory of Light and Colours (1801) & Mémoire sur la Diffraction de la Lumière (1818)',
  'category': 'INTERFERENCIA DE DOBLE RENDIJA, DIFRACCIÓN & POLARIZACIÓN TRANSVERSAL',
  'institution': 'Royal Society, Londres & Académie des Sciences, París',
  'collaborators': "François Arago, Siméon Denis Poisson (el 'punto luminoso de Poisson-Arago')",
  'wiki_title': 'Thomas_Young_(scientist)',
  'image_url': 'assets/milestones/1801.jpg',
  'image_caption': 'Thomas Young (1773–1829), cuyo experimento de interferencia de la doble rendija sigue siendo el '
                   'corazón conceptual de la física ondulatoria y cuántica.',
  'primary_url': 'https://royalsocietypublishing.org/doi/10.1098/rstl.1802.0004',
  'primary_label': "Leer 'On the Theory of Light and Colours' de Thomas Young en Philosophical Transactions (1802) ↗",
  'quote': '«Por mucho que veneremos el nombre de Newton, no estoy obligado a creer que fuera infalible... La luz '
           'sumada a la luz puede producir oscuridad.»',
  'crisis_previa': 'El inmenso prestigio de Isaac Newton había impuesto durante un siglo la teoría corpuscular de la '
                   'luz, incapaz de explicar por qué dos haces coherentes pueden anularse mutuamente para producir '
                   'franjas oscuras.',
  'summary': 'Consagración definitiva de la naturaleza ondulatoria y transversal de la luz. Thomas Young realiza en '
             '1801 el **experimento de la doble rendija**, demostrando el principio de **interferencia constructiva y '
             'destructiva** y midiendo por primera vez las longitudes de onda de la luz visible ($400$ a $700\\text{ '
             'nm}$). Augustin-Jean Fresnel completa la teoría matemática de la difracción mediante integrales de fase '
             'y demuestra junto a Arago que las ondas luminosas son **estrictamente transversales** (explicando la '
             'polarización).',
  'experimento_clave': 'El experimento de la doble rendija de Young y el dramático desafío de Siméon Poisson en la '
                       'Academia de París (1818): Poisson dedujo de las integrales de Fresnel que debía aparecer un '
                       'punto brillante justo en el centro de la sombra geométrica de un disco opaco, y François Arago '
                       'lo verificó experimentalmente días después.',
  'equation': 'I(\\theta) = 4 I_0 \\cos^2\\!\\left(\\frac{\\pi d '
              '\\sin\\theta}{\\lambda}\\right)\\,\\operatorname{sinc}^2\\!\\left(\\frac{\\pi a '
              '\\sin\\theta}{\\lambda}\\right), \\qquad \\Delta y_{\\text{franja}} = \\frac{\\lambda L}{d}',
  'equation_secondary': '\\Delta \\phi = \\frac{2\\pi}{\\lambda}\\Delta r = \\begin{cases} 2m\\pi & '
                        '(\\text{Constructiva: } I_{\\text{máx}} = 4I_0) \\\\ (2m+1)\\pi & (\\text{Destructiva: } '
                        'I_{\\text{mín}} = 0) \\end{cases}',
  'eq_terms': ['d, a: Separación entre las dos rendijas y anchura individual de cada rendija',
               'λ: Longitud de onda óptica medida por la separación interfranja Δy = λL/d',
               'Δφ = (2π/λ)Δr: Diferencia de fase coherente que gobierna la suma compleja de amplitudes'],
  'eq_notes': "Como afirmó Richard Feynman, el experimento de la doble rendija de Young contiene 'el único misterio' "
              'de toda la mecánica cuántica cuando se realiza fotón a fotón o electrón a electrón.',
  'legacy': 'Base de toda la interferometría óptica y gravitacional (Michelson, Fabry-Pérot, LIGO), la holografía, la '
            'espectroscopía por redes de difracción y la litografía de semiconductores.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología y Óptica (Espectroscopía de Alta Resolución SIF) →',
                     'reason': 'La resolución sub-nanométrica por difracción e interferencia de Young-Fresnel permite '
                               'separar las líneas solares de Fraunhofer O2-A (760 nm) en la División 1.'}},
 {'id': '1822',
  'sort_year': 1822,
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1822 · Fourier',
  'year': '1822',
  'author': 'Jean-Baptiste Joseph Fourier',
  'work': 'Théorie analytique de la chaleur',
  'category': 'CONDUCCIÓN TÉRMICA, ANÁLISIS ARMÓNICO & TRANSFORMADA DE FOURIER',
  'institution': 'École Polytechnique & Académie des Sciences, París · Francia',
  'collaborators': 'Pierre-Simon Laplace, Joseph-Louis Lagrange, Peter Gustav Lejeune Dirichlet',
  'wiki_title': 'Joseph_Fourier',
  'image_url': 'assets/milestones/1822.jpg',
  'image_caption': 'Joseph Fourier (1768–1830), creador de la ecuación de difusión del calor, el análisis espectral de '
                   'frecuencias y primer descubridor del efecto invernadero planetario (1824).',
  'primary_url': 'https://archive.org/details/thorieanalytiqu00fourgoog',
  'primary_label': "Leer 'Théorie analytique de la chaleur' de Joseph Fourier (Edición de París, 1822) ↗",
  'quote': '«El estudio profundo de la naturaleza es la fuente más fecunda de descubrimientos matemáticos.»',
  'crisis_previa': 'No existía ninguna teoría matemática para describir la propagación irreversible del calor en los '
                   'sólidos, y los grandes matemáticos de la época (Lagrange, Laplace) rechazaban como absurdo que una '
                   'función arbitraria o discontinua pudiera representarse como suma de senos y cosenos suaves.',
  'summary': 'Doble revolución física y matemática. Fourier formula la ley de conducción térmica ($\\mathbf{q} = '
             '-k\\nabla T$) y deduce la **Ecuación en Derivadas Parciales de Difusión del Calor** ($\\partial_t T = '
             '\\alpha \\nabla^2 T$). Para resolverla con condiciones de contorno arbitrarias, inventa las **Series de '
             'Fourier** y la **Transformada Integral de Fourier**, demostrando que cualquier señal espacial o temporal '
             'puede descomponerse de forma única en un espectro continuo de frecuencias armónicas ortogonales.',
  'experimento_clave': 'Mediciones de enfriamiento y ondas térmicas periódicas en anillos y barras metálicas, además '
                       'de su memoria de 1824 donde calculó el balance radiativo de la Tierra y descubrió que la '
                       'atmósfera actúa como un aislante infrarrojo (**efecto invernadero**).',
  'equation': '\\mathbf{q} = -k \\nabla T, \\qquad \\frac{\\partial T}{\\partial t} = \\alpha \\nabla^2 T = '
              '\\frac{k}{\\rho c_p}\\nabla^2 T',
  'equation_secondary': '\\hat{f}(\\omega) = \\int_{-\\infty}^{\\infty} f(t)\\,e^{-i\\omega t}\\,dt, \\qquad f(t) = '
                        '\\frac{1}{2\\pi}\\int_{-\\infty}^{\\infty} \\hat{f}(\\omega)\\,e^{i\\omega t}\\,d\\omega',
  'eq_terms': ['q = -k ∇T: Ley fenomenológica de Fourier del flujo conductivo de calor proporcional al gradiente '
               'térmico',
               'α = k / (ρ c_p): Difusividad térmica del medio continuo [m²/s]',
               'f̂(ω): Transformada de Fourier que proyecta el dominio temporal t en el dominio espectral de '
               'frecuencias ω'],
  'eq_notes': 'La dualidad entre tiempo/espacio y frecuencia/momento de la Transformada de Fourier es la base '
              'matemática directa de la relación de incertidumbre cuántica Δx Δk ≥ 1/2 y de las wavelets.',
  'legacy': 'Omnipresente en toda la ciencia moderna: procesamiento digital de señales (FFT), espectroscopía, '
            'telecomunicaciones, imagen médica (MRI, TAC), operadores neuronales de Fourier (FNO) y climatología.',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Análisis Espectral de Fourier & Wavelet) →',
                     'reason': 'La Densidad Espectral de Potencia (PSD) y la descomposición tiempo-frecuencia de la '
                               'División 2 así como el flujo térmico del suelo G en TSEB nacen directamente de la obra '
                               'de Fourier.'}},
 {'id': '1824',
  'sort_year': 1824,
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1824 · Carnot',
  'year': '1824',
  'author': 'Nicolas Léonard Sadi Carnot',
  'work': 'Réflexions sur la puissance motrice du feu et sur les machines propres à développer cette puissance',
  'category': 'CICLO TERMODINÁMICO DE CARNOT, REVERSIBILIDAD & POTENCIA MOTRIZ',
  'institution': 'École Polytechnique, París · Francia',
  'collaborators': 'Lazare Carnot (su padre), Émile Clapeyron (quien representó el ciclo en diagramas P-V en 1834), '
                   'Lord Kelvin, Rudolf Clausius',
  'wiki_title': 'Nicolas_Léonard_Sadi_Carnot',
  'image_url': 'assets/milestones/1824.jpg',
  'image_caption': 'Sadi Carnot (1796–1832) a los 17 años con el uniforme de la École Polytechnique; su único libro '
                   'fundó la termodinámica a los 28 años.',
  'primary_url': 'https://gallica.bnf.fr/ark:/12148/bpt6k655522/f1.item',
  'primary_label': "Leer Edición Original de 'Réflexions sur la puissance motrice du feu' (1824, Gallica BnF) ↗",
  'quote': '«La producción de potencia motriz se debe entonces en las máquinas de vapor, no a un consumo real del '
           'calórico, sino a su transporte de un cuerpo caliente a un cuerpo frío.»',
  'crisis_previa': 'Las máquinas de vapor de la Revolución Industrial se mejoraban por mero ensayo y error empírico; '
                   'nadie sabía si existía un límite físico teórico a la cantidad de trabajo mecánico que podía '
                   'extraerse de una fuente de calor.',
  'summary': 'El acta de nacimiento de la Termodinámica. Abstraído de cualquier mecanismo o fluido de trabajo '
             'particular, Sadi Carnot demuestra que **no puede extraerse trabajo térmico sin una diferencia de '
             'temperaturas** ($T_H > T_C$). Introduce el concepto idealizado de **Ciclo Reversible de Carnot** (dos '
             'isotermas y dos adiabáticas) y demuestra mediante reducción al absurdo (imposibilidad del móvil '
             'perpetuo) que ninguna máquina térmica operando entre dos focos puede superar el rendimiento de una '
             'máquina reversible, el cual depende única y exclusivamente de las temperaturas absolutas de los focos.',
  'experimento_clave': 'Demostración teórica por acoplamiento inverso de una máquina irreversible con una máquina '
                       'refrigeradora reversible de Carnot, que sirvió a Lord Kelvin en 1848 para definir la **Escala '
                       'Absoluta de Temperatura Termodinámica (Kelvin)**.',
  'equation': '\\eta_{\\text{máx}} = \\frac{W}{Q_H} = 1 - \\frac{|Q_C|}{|Q_H|} = 1 - \\frac{T_C}{T_H}, \\qquad '
              '\\oint_{\\text{Carnot}} \\frac{\\delta Q_{\\text{rev}}}{T} = 0',
  'equation_secondary': 'W_{\\text{ciclo}} = \\oint P\\,dV = (T_H - T_C)\\Delta S, \\qquad '
                        '\\frac{dP_{\\text{sat}}}{dT} = \\frac{L_{\\text{vap}}}{T\\,\\Delta v} \\quad '
                        '(\\text{Carnot-Clapeyron})',
  'eq_terms': ['T_H, T_C: Temperaturas termodinámicas absolutas [K] del foco caliente y del sumidero frío',
               'η_máx = 1 - T_C/T_H: Eficiencia límite universal de Carnot independiente de la sustancia de trabajo',
               'dP_sat/dT: Ecuación de Carnot-Clausius-Clapeyron que gobierna la presión de vapor de saturación'],
  'eq_notes': 'La ecuación de Carnot-Clapeyron derivada del ciclo infinitesimal de Carnot gobierna directamente el '
              'Déficit de Presión de Vapor atmosférico (VPD) en agrometeorología.',
  'legacy': 'Fundó la ciencia de la termodinámica, definió la escala Kelvin de temperatura absoluta y permitió a '
            'Clausius descubrir la función de estado Entropía.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Déficit de Presión de Vapor VPD & Clapeyron) →',
                     'reason': 'El forzamiento de VPD atmosférico que controla la apertura estomática en la División 1 '
                               'se calcula mediante la relación de saturación de Carnot-Clausius-Clapeyron.'}},
 {'id': '1831',
  'era_id': 'era1',
  'era_name': 'ERA I · REVOLUCIÓN CLÁSICA & MÍNIMA ACCIÓN',
  'short_title': '1831 · Faraday',
  'year': '1831',
  'author': 'Michael Faraday',
  'work': 'Experimental Researches in Electricity',
  'category': 'INDUCCIÓN ELECTROMAGNÉTICA & TEORÍA FÍSICA DE CAMPOS',
  'institution': 'Royal Institution of Great Britain, Londres · Inglaterra',
  'collaborators': 'Humphry Davy, William Whewell, joven James Clerk Maxwell',
  'image_url': 'assets/milestones/1831.jpg',
  'image_caption': 'Michael Faraday en su laboratorio de la Royal Institution sosteniendo una barra de vidrio pesado '
                   'para rotación magneto-óptica.',
  'primary_url': 'https://royalsocietypublishing.org/doi/10.1098/rstl.1832.0006',
  'primary_label': "Leer 'Experimental Researches in Electricity' en Philosophical Transactions (1832) ↗",
  'quote': '«Nada es demasiado maravilloso para ser verdad, si está de acuerdo con las leyes de la naturaleza; y en '
           'cosas como éstas, el experimento es la mejor prueba de tal acuerdo.»',
  'crisis_previa': 'Desde el descubrimiento de Ørsted (1820) se sabía que una corriente eléctrica desvía una aguja '
                   'magnética, pero nadie lograba el efecto recíproco (generar electricidad a partir del magnetismo) y '
                   "la física seguía dominada por el dogma de la 'acción instantánea a distancia' en el vacío.",
  'summary': 'Descubrimiento de la inducción electromagnética, el efecto magneto-óptico (rotación de Faraday de la '
             'polarización luminosa) y el diamagnetismo. Más importante aún: Faraday destierra la acción a distancia '
             'newtoniana e introduce la noción revolucionaria de **Campo Físico** —líneas de fuerza dotadas de tensión '
             'y energía real que llenan el espacio continuo.',
  'experimento_clave': 'El anillo de hierro dulce con dos bobinas aisladas (29 de agosto de 1831): Faraday descubre '
                       'que la corriente inducida no aparece con un campo magnético estático, sino exclusivamente '
                       'durante la variación temporal transitoria del flujo magnético ($\\partial_t \\Phi_B$), y '
                       'demuestra con un polarímetro que un campo magnético gira el plano de polarización de un haz de '
                       'luz.',
  'equation': '\\mathcal{E}_{\\text{ind}} = \\oint_{\\partial \\Sigma} \\mathbf{E} \\cdot d\\boldsymbol{\\ell} = '
              '-\\frac{d}{dt} \\iint_{\\Sigma} \\mathbf{B} \\cdot d\\mathbf{A}',
  'equation_secondary': '\\nabla \\times \\mathbf{E} = -\\frac{\\partial \\mathbf{B}}{\\partial t}, \\qquad '
                        '\\theta_{\\text{Faraday}} = \\mathcal{V} \\, B \\, L',
  'eq_terms': ['E_ind: Fuerza electromotriz inducida a lo largo de un circuito cerrado ∂Σ',
               'Φ_B = ∫∫ B·dA: Flujo magnético que atraviesa la superficie abierta Σ',
               '∇ × E = -∂B/∂t: Forma diferencial local de la ley de Faraday-Lenz'],
  'eq_notes': 'El descubrimiento del efecto Faraday (1845) fue la primera evidencia experimental directa de la '
              'historia de que la luz y el electromagnetismo están íntimamente acoplados.',
  'legacy': 'Hizo posible los generadores eléctricos, transformadores y motores que electrificaron la civilización, y '
            'entregó a Maxwell la intuición geométrica de las líneas de campo.',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Transducción Piezoeléctrica) →',
                     'reason': 'La transducción electromecánica y el acoplamiento de campos fundamentan los sensores '
                               'piezoeléctricos de banda ancha de la División 2.'},
  'sort_year': 1831.0},
 {'id': '1835',
  'sort_year': 1835,
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1835 · Gauss & Coulomb',
  'year': '1835',
  'author': 'Carl Friedrich Gauss & Charles-Augustin de Coulomb',
  'work': "Mémoires sur l'Électricité (1785) & Allgemeine Lehrsätze in Beziehung auf die im verkehrten Verhältnisse "
          'des Quadrats der Entfernung wirkenden Kräfte (1835/1840)',
  'category': 'TEORÍA DEL POTENCIAL, LEY DE GAUSS & ELECTROSTÁTICA CUANTITATIVA',
  'institution': 'Académie Royale des Sciences, París & Observatorio de la Universidad de Gotinga',
  'collaborators': 'Wilhelm Eduard Weber, Siméon Denis Poisson, George Green',
  'wiki_title': 'Carl_Friedrich_Gauss',
  'image_url': 'assets/milestones/1835.jpg',
  'image_caption': "Carl Friedrich Gauss (1777–1855), el 'Princeps Mathematicorum', autor del teorema del flujo de "
                   'divergencia, la teoría del potencial y la geometría diferencial intrínseca.',
  'primary_url': 'https://gdz.sub.uni-goettingen.de/id/PPN23599524X',
  'primary_label': 'Consultar Obras Completas de Carl Friedrich Gauss en Göttingen Digital Library ↗',
  'quote': '«No es el conocimiento, sino el acto de aprender, y no la posesión, sino el acto de llegar a ella, lo que '
           'concede el mayor disfrute.» — Carl Friedrich Gauss.',
  'crisis_previa': 'El electromagnetismo temprano era una colección de observaciones cualitativas; faltaba establecer '
                   'la ley exacta de fuerza entre cargas eléctricas y vincular las fuerzas locales inversamente '
                   'proporcionales al cuadrado de la distancia con la topología global del flujo a través de '
                   'superficies cerradas.',
  'summary': 'Nacimiento de la electrostática cuantitativa y la teoría matemática del potencial. Coulomb mide en 1785 '
             'con su balanza de torsión de hilo de plata la ley del inverso del cuadrado para cargas eléctricas ($F '
             '\\propto q_1 q_2 / r^2$). Medio siglo después, Gauss demuestra el **Teorema del Flujo de Gauss** (la '
             'primera de las cuatro ecuaciones de Maxwell): el flujo neto de cualquier campo $1/r^2$ a través de una '
             'superficie cerrada arbitraria es exactamente igual a la carga neta encerrada en su interior, '
             'independientemente de su geometría.',
  'experimento_clave': 'Balanza de torsión electrostática de Coulomb (precisión de $10^{-8}\\text{ N}$), magnetómetro '
                       'bifilar de Gauss-Weber para medir el campo geomagnético en unidades absolutas y el primer '
                       'telégrafo electromagnético operativo entre el observatorio y el laboratorio de física de '
                       'Gotinga (1833).',
  'equation': '\\oint_{\\partial V} \\mathbf{E} \\cdot d\\mathbf{A} = \\frac{Q_{\\text{enc}}}{\\varepsilon_0} = '
              '\\frac{1}{\\varepsilon_0}\\iiint_{V} \\rho(\\mathbf{r})\\,d^3r \\iff \\nabla \\cdot \\mathbf{E} = '
              '\\frac{\\rho}{\\varepsilon_0}',
  'equation_secondary': '\\mathbf{F}_{12} = \\frac{1}{4\\pi\\varepsilon_0}\\frac{q_1 '
                        'q_2}{r_{12}^2}\\hat{\\mathbf{r}}_{12}, \\qquad \\mathbf{E} = -\\nabla \\Phi \\implies '
                        '\\nabla^2 \\Phi = -\\frac{\\rho}{\\varepsilon_0}',
  'eq_terms': ['∮ E·dA = Q_enc / ε_0: Ley integral de Gauss que vincula el flujo superficial con las fuentes '
               'interiores',
               '∇·E = ρ/ε_0: Primera ecuación de Maxwell en forma diferencial local (Teorema de Gauss-Ostrogradski)',
               '1 / (4πε_0) ≈ 8.98755 × 10⁹ N·m²/C²: Constante electrostática de Coulomb'],
  'eq_notes': 'Gauss también desarrolló en 1827 la geometría diferencial intrínseca de superficies curvas (Theorema '
              'Egregium), que su discípulo Bernhard Riemann extendió a n dimensiones en 1854 para hacer posible la '
              'Relatividad General de Einstein.',
  'legacy': 'Pilar de la electrodinámica de Maxwell, la teoría matemática del potencial armónico, la estadística '
            '(distribución normal gaussiana y mínimos cuadrados) y la geometría riemanniana.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Conservación de la Carga & Teorema de Gauss) →',
                     'reason': 'La conservación de la carga total Q(t) sobre hipersuperficies de Cauchy en el Capítulo '
                               '1 de la División 4 se demuestra aplicando el teorema de la divergencia de Gauss.'}},
 {'id': '1845',
  'sort_year': 1845,
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1845 · Navier-Stokes',
  'year': '1845',
  'author': 'Claude-Louis Navier & Sir George Gabriel Stokes',
  'work': 'Mémoire sur les lois du mouvement des fluides (1822) & On the Theories of the Internal Friction of Fluids '
          'in Motion (1845)',
  'category': 'FLUIDOS VISCOSOS, DISIPACIÓN, CAPA LÍMITE & TURBULENCIA',
  'institution': 'École des Ponts et Chaussées, París & Universidad de Cambridge (Cátedra Lucasiana)',
  'collaborators': 'Jean Léonard Marie Poiseuille, Osborne Reynolds, Andrey Kolmogorov',
  'wiki_title': 'George_Stokes',
  'image_url': 'assets/milestones/1845.jpg',
  'image_caption': 'Sir George Gabriel Stokes (1819–1903), autor del tensor de esfuerzos viscosos, las ecuaciones de '
                   'Navier-Stokes y descubridor de la fluorescencia óptica (desplazamiento de Stokes).',
  'primary_url': 'https://archive.org/details/mathphyspapers01stokrich/page/75/mode/2up',
  'primary_label': "Leer 'On the Theories of the Internal Friction of Fluids in Motion' de G. G. Stokes (1845) ↗",
  'quote': '«La luz de alta refrangibilidad (ultravioleta) absorbida por un medio fluido es reemitida como luz de '
           'menor refrangibilidad (mayor longitud de onda).» — Descubrimiento de la Fluorescencia por Stokes (1852).',
  'crisis_previa': 'Las ecuaciones de un fluido ideal sin viscosidad de Euler conducían a la célebre **Paradoja de '
                   "d'Alembert**: predecían que un cuerpo moviéndose a través de un fluido no experimenta "
                   'absolutamente ninguna fuerza de resistencia o arrastre ($F_{\\text{drag}} = 0$).',
  'summary': 'Formulación de las **Ecuaciones de Navier-Stokes**, la ley fundamental que gobierna todos los fluidos '
             'reales (gases, océanos, atmósfera, plasmas y microflujos vasculares). Navier y Stokes incorporan el '
             'tensor de esfuerzos viscosos proporcional a la tasa de deformación simétrica del campo de velocidades '
             '($\\mu \\nabla^2 \\mathbf{u}$). En el límite de bajos números de Reynolds ($Re \\ll 1$, flujo laminar en '
             'microcapilares de xilema), se reducen al flujo de Stokes-Hagen-Poiseuille ($Q \\propto r^4 \\Delta P / '
             '\\mu L$). Además, Stokes descubrió y bautizó en 1852 el fenómeno de la **Fluorescencia**.',
  'experimento_clave': 'Verificación experimental de la ley de Hagen-Poiseuille ($Q = \\pi r^4 \\Delta P / 8\\mu L$) '
                       'en tubos capilares, caída viscosa de esferas ($F = 6\\pi\\mu R v$) y el descubrimiento de '
                       'Stokes del desplazamiento hacia el rojo en la fluorescencia de la quinina y la clorofila.',
  'equation': '\\rho\\left(\\frac{\\partial \\mathbf{u}}{\\partial t} + (\\mathbf{u}\\cdot\\nabla)\\mathbf{u}\\right) '
              '= -\\nabla P + \\mu \\nabla^2 \\mathbf{u} + \\left(\\zeta + '
              '\\frac{1}{3}\\mu\\right)\\nabla(\\nabla\\cdot\\mathbf{u}) + \\rho\\mathbf{g}',
  'equation_secondary': 'Q_{\\text{xilema}} = \\frac{\\pi r_{\\text{vaso}}^4}{8\\mu L}\\,\\Delta P, \\qquad '
                        '\\mathrm{Re} = \\frac{\\rho u L}{\\mu}, \\qquad \\lambda_{\\text{fluorescencia}} > '
                        '\\lambda_{\\text{excitación}} \\quad (\\text{Shift de Stokes})',
  'eq_terms': ['μ ∇²u: Disipación difusiva de cantidad de movimiento por viscosidad dinámica μ',
               'Q_xilema ∝ r⁴ ΔP / (8μL): Ley de Hagen-Poiseuille de conductancia hidráulica en vasos xilemáticos',
               'Re = ρuL/μ: Número adimensional de Reynolds que separa el régimen laminar del régimen turbulento'],
  'eq_notes': 'Demostrar la existencia y suavidad global en 3D de las soluciones de Navier-Stokes sigue siendo uno de '
              'los 7 Problemas del Milenio del Instituto Clay.',
  'legacy': 'Gobierna la predicción meteorológica y climática, la turbulencia atmosférica (vórtices tipo *La Noche '
            'Estrellada*), la conducción de savia en plantas y toda la espectroscopía de fluorescencia.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Conductancia Xilemática & Fluorescencia SIF de Stokes) →',
                     'reason': 'Tanto la conductancia hidráulica de Hagen-Poiseuille en los microvasos del xilema como '
                               'el desplazamiento espectral de la Fluorescencia SIF en la División 1 se deben a George '
                               'Gabriel Stokes.'}},
 {'id': '1850',
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1850 · Clausius',
  'year': '1850',
  'author': 'Rudolf Clausius, Sadi Carnot & Lord Kelvin',
  'work': 'Über die bewegende Kraft der Wärme & El Concepto de Entropía',
  'category': 'TERMODINÁMICA CLÁSICA, IRREVERSIBILIDAD & FLECHA DEL TIEMPO',
  'institution': 'Universidad de Berlín & ETH Zúrich · Alemania / Suiza',
  'collaborators': 'Sadi Carnot (1824), William Thomson (Lord Kelvin), Hermann von Helmholtz, J. Willard Gibbs',
  'image_url': 'assets/milestones/1850.jpg',
  'image_caption': 'Rudolf Julius Emanuel Clausius (1822–1888), creador de la función de estado Entropía (S).',
  'primary_url': 'https://onlinelibrary.wiley.com/doi/10.1002/andp.18652010702',
  'primary_label': 'Consultar Memoria Original de Clausius sobre la Entropía en Annalen der Physik (1865) ↗',
  'quote': '«La energía del universo es constante. La entropía del universo tiende hacia un máximo.»',
  'crisis_previa': 'Las ecuaciones de la mecánica newtoniana y lagrangiana son estrictamente simétricas bajo inversión '
                   'temporal ($t \\to -t$). Sin embargo, en el mundo real el calor jamás fluye espontáneamente de un '
                   'cuerpo frío a uno caliente y toda máquina térmica sufre pérdidas irreversibles.',
  'summary': 'Formulación axiomática de la Primera y Segunda Ley de la Termodinámica. Clausius reconcilia el teorema '
             'de eficiencia máxima de Carnot con la equivalencia mecánica del calor de Joule-Mayer e introduce en 1865 '
             'una nueva función de estado fundamental llamada **Entropía** ($S$, del griego *τροπή*, transformación), '
             'cuya diferencial es exacta para ciclos reversibles pero estrictamente creciente en todo proceso natural '
             'irreversible.',
  'experimento_clave': 'Ciclo termodinámico ideal de Carnot entre dos focos térmicos $(T_H, T_C)$ y experimentos '
                       'calorimétricos de fricción de paletas de James Prescott Joule que fijaron el equivalente '
                       'mecánico del calor ($4.184\\text{ J/cal}$).',
  'equation': 'dU = \\delta Q - \\delta W, \\qquad dS \\ge \\frac{\\delta Q}{T} \\implies \\Delta S_{\\text{univ}} = '
              '\\Delta S_{\\text{sist}} + \\Delta S_{\\text{ent}} \\ge 0',
  'equation_secondary': '\\eta_{\\text{Carnot}} = 1 - \\frac{T_C}{T_H}, \\qquad dG = dH - T\\,dS = V\\,dP - S\\,dT '
                        '\\le 0',
  'eq_terms': ['U: Energía interna total conservada del sistema termodinámico (1ª Ley)',
               'S: Entropía macroscópica que cuantifica la degradación irreversible del trabajo útil (2ª Ley)',
               'η_Carnot: Cota superior universal de eficiencia de cualquier motor térmico cíclico'],
  'eq_notes': 'La desigualdad de Clausius introduce por primera vez en la física fundamental una asimetría temporal '
              'intrínseca: la Flecha Termodinámica del Tiempo.',
  'legacy': 'Cimiento de la ingeniería térmica, la fisicoquímica de equilibrios de fase (energía libre de Gibbs y '
            'potencial químico del agua en plantas) y la cosmología térmica.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Termodinámica TSEB & Potencial Químico) →',
                     'reason': 'El ascenso de savia por gradiente de potencial químico (Ψ) y la partición de calor '
                               'latente/sensible en la canopia son aplicaciones directas de las leyes de Clausius y '
                               'Gibbs.'},
  'sort_year': 1850.0},
 {'id': '1865',
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1865 · Maxwell',
  'year': '1865',
  'author': 'James Clerk Maxwell',
  'work': 'A Dynamical Theory of the Electromagnetic Field',
  'category': 'ELECTROMAGNETISMO CLÁSICO & ÓPTICA ONDULATORIA',
  'institution': "King's College London & Laboratorio Cavendish, Cambridge · Reino Unido",
  'collaborators': 'Michael Faraday, Heinrich Hertz (confirmación experimental 1887), Oliver Heaviside',
  'image_url': 'assets/milestones/1865.jpg',
  'image_caption': 'James Clerk Maxwell (c. 1870), fundador de la teoría electromagnética unificada y la teoría '
                   'cinética de gases.',
  'primary_url': 'https://royalsocietypublishing.org/doi/10.1098/rstl.1865.0008',
  'primary_label': 'Leer Artículo Original en Philosophical Transactions of the Royal Society (1865) ↗',
  'quote': '«El acuerdo de los resultados parece demostrar que la luz y el magnetismo son afecciones de la misma '
           'sustancia, y que la luz es una perturbación electromagnética propagada a través del campo según leyes '
           'electromagnéticas.»',
  'crisis_previa': 'La ley circuital de Ampère ($\\nabla \\times \\mathbf{B} = \\mu_0 \\mathbf{J}$) violaba la '
                   'conservación de la carga eléctrica ($\\nabla \\cdot \\mathbf{J} + \\partial_t \\rho = 0$) cuando '
                   'se aplicaba a circuitos con condensadores en proceso de carga, y la naturaleza física de las ondas '
                   'luminosas de Fresnel y Young era un misterio.',
  'summary': 'La mayor síntesis unificadora del siglo XIX: electricidad, magnetismo y óptica se funden en una sola '
             'entidad. Maxwell añade el término de **corriente de desplazamiento** ($\\mu_0 \\varepsilon_0 \\partial_t '
             '\\mathbf{E}$) a la ley de Ampère para restaurar la continuidad de la carga. Al acoplar las ecuaciones en '
             'el vacío, descubre que los campos transversales $\\mathbf{E}$ y $\\mathbf{B}$ satisfacen una ecuación de '
             'onda hiperbólica cuya velocidad $c = 1/\\sqrt{\\mu_0 \\varepsilon_0}$ coincide exactamente con la '
             'velocidad medida de la luz.',
  'experimento_clave': 'Comparación metrológica entre unidades electrostáticas y electromagnéticas de carga '
                       '(experimento de Weber y Kohlrausch) y la generación y recepción de ondas de radio en el '
                       'laboratorio por Heinrich Hertz en 1887.',
  'equation': '\\nabla \\cdot \\mathbf{E} = \\frac{\\rho}{\\varepsilon_0}, \\quad \\nabla \\cdot \\mathbf{B} = 0, '
              '\\quad \\nabla \\times \\mathbf{E} = -\\frac{\\partial \\mathbf{B}}{\\partial t}, \\quad \\nabla '
              '\\times \\mathbf{B} = \\mu_0 \\mathbf{J} + \\mu_0 \\varepsilon_0 \\frac{\\partial '
              '\\mathbf{E}}{\\partial t}',
  'equation_secondary': '\\nabla^2 \\mathbf{E} - \\frac{1}{c^2}\\frac{\\partial^2 \\mathbf{E}}{\\partial t^2} = 0, '
                        '\\qquad c = \\frac{1}{\\sqrt{\\mu_0 \\varepsilon_0}} \\approx 2.9979 \\times 10^8\\text{ m/s}',
  'eq_terms': ['ε_0, μ_0: Permitividad eléctrica y permeabilidad magnética del vacío libre',
               'μ_0 ε_0 ∂E/∂t: Corriente de desplazamiento de Maxwell que permite ondas autopropagadas',
               'c: Velocidad invariante de propagación de la radiación electromagnética en el vacío'],
  'eq_notes': 'Las ecuaciones de Maxwell ya eran implícitamente invariantes bajo transformaciones de Lorentz (y no de '
              'Galileo), conteniendo la semilla matemática de la Relatividad Especial.',
  'legacy': 'Abrió todo el espectro electromagnético (radio, microondas, infrarrojo, rayos X), las telecomunicaciones '
            'modernas y el paradigma de las teorías de campo gauge.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología y Óptica (Transferencia Radiativa) →',
                     'reason': 'La propagación de ondas electromagnéticas de Maxwell en medios dieléctricos '
                               'estratificados es la base exacta del modelo óptico foliar PROSPECT.'},
  'sort_year': 1865.0},
 {'id': '1877',
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1877 · Boltzmann',
  'year': '1877',
  'author': 'Ludwig Eduard Boltzmann',
  'work': 'Über die Beziehung zwischen dem zweiten Hauptsatze der mechanischen Wärmetheorie und der '
          'Wahrscheinlichkeitsrechnung',
  'category': 'MECÁNICA ESTADÍSTICA, ENTROPÍA MICROSCÓPICA & TEORÍA DE LA INFORMACIÓN',
  'institution': 'Universidad de Graz & Universidad de Viena · Austria',
  'collaborators': 'James Clerk Maxwell, J. Willard Gibbs, Paul Ehrenfest · Opositores: Ernst Mach, Wilhelm Ostwald',
  'image_url': 'assets/milestones/1877.jpg',
  'image_caption': 'Ludwig Boltzmann (1844–1906), cuya fórmula S = k log W está grabada en su lápida en el '
                   'Zentralfriedhof de Viena.',
  'primary_url': 'https://www.biodiversitylibrary.org/item/121882#page/425/mode/1up',
  'primary_label': 'Ver Memoria Original de Boltzmann en la Academia Imperial de Ciencias de Viena (1877) ↗',
  'quote': '«El segundo principio de la termodinámica puede reducirse a un cálculo de probabilidades: el sistema '
           'evoluciona desde estados de menor probabilidad hacia el estado más probable.»',
  'crisis_previa': 'La escuela energetista positivista (Mach, Ostwald) negaba la existencia real de los átomos, y la '
                   'paradoja de la reversibilidad de Loschmidt cuestionaba cómo dinámicas colisionales '
                   'microscópicamente reversibles podían engendrar una Segunda Ley macroscópicamente irreversible.',
  'summary': 'Puente supremo entre la mecánica microscópica y la termodinámica macroscópica. Boltzmann demuestra que '
             'la entropía $S$ de un macroestado no es un fluido misterioso, sino una medida logarítmica de la '
             'multiplicidad combinatoria $\\Omega$ (el volumen en el espacio de fases de todos los microestados '
             'atómicos compatibles con ese macroestado). La irreversibilidad surge estadísticamente de las condiciones '
             'iniciales de baja entropía.',
  'experimento_clave': 'Deducción de la ecuación cinética de transporte de Boltzmann y el Teorema H ($dH/dt \\le 0$), '
                       'cuya discretización combinatoria de niveles de energía en paquetes $\\epsilon$ en su memoria '
                       'de 1877 fue copiada directamente por Max Planck en 1900 para deducir la ley del cuerpo negro.',
  'equation': 'S = k_B \\ln \\Omega = -k_B \\sum_{i} p_i \\ln p_i, \\qquad p_i = \\frac{1}{Z} '
              '\\exp\\left(-\\frac{E_i}{k_B T}\\right)',
  'equation_secondary': '\\frac{\\partial f}{\\partial t} + \\mathbf{v}\\cdot\\nabla_{\\mathbf{x}} f + '
                        '\\frac{\\mathbf{F}}{m}\\cdot\\nabla_{\\mathbf{v}} f = \\left(\\frac{\\partial f}{\\partial '
                        't}\\right)_{\\text{col}}, \\qquad \\frac{d\\mathcal{H}_B}{dt} \\le 0',
  'eq_terms': ['Ω (o W): Número de microestados cuánticos o volumen de espacio de fases accesible',
               'k_B: Constante universal de Boltzmann (1.380649 × 10⁻²³ J/K)',
               'p_i = e^(-E_i / k_B T) / Z: Distribución canónica de Boltzmann-Gibbs en equilibrio térmico'],
  'eq_notes': 'La expresión de Boltzmann-Gibbs S = -k_B Σ p_i ln p_i es matemáticamente isomorfa a la Entropía de '
              'Información de Claude Shannon (1948) y a la Energía Libre Variacional.',
  'legacy': 'Fundamentó toda la física estadística, la física de semiconductores, la química cuántica, la teoría de la '
            'información de Shannon y el aprendizaje automático basado en energía (máquinas de Boltzmann).',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Entropía & Shannon) →',
                     'reason': 'La entropía estadística de Boltzmann-Gibbs-Shannon es el núcleo matemático de la '
                               'División 3 (Flujo Entrópico y Causalidad).'},
  'sort_year': 1877.0},
 {'id': '1887',
  'sort_year': 1887,
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1887 · Michelson-Morley',
  'year': '1887',
  'author': 'Albert A. Michelson & Edward W. Morley',
  'work': 'On the Relative Motion of the Earth and the Luminiferous Ether',
  'category': 'INTERFEROMETRÍA DE PRECISIÓN, REFUTACIÓN DEL ÉTER & INVARIANZA DE c',
  'institution': 'Case School of Applied Science & Western Reserve University, Cleveland · EE. UU.',
  'collaborators': 'Hermann von Helmholtz, Hendrik Lorentz, George FitzGerald, Lord Rayleigh',
  'wiki_title': 'Albert_A._Michelson',
  'image_url': 'assets/milestones/1887.jpg',
  'image_caption': 'Albert Abraham Michelson (1852–1931), primer estadounidense en recibir el Premio Nobel de Física '
                   '(1907) por sus instrumentos ópticos de precisión.',
  'primary_url': 'https://en.wikisource.org/wiki/On_ the_Relative_Motion_of_the_Earth_and_the_Luminiferous_Ether',
  'primary_label': 'Leer Artículo Original de Michelson & Morley en American Journal of Science 34 (1887) ↗',
  'quote': '«El resultado del experimento muestra que si hay algún desplazamiento relativo entre la Tierra y el éter '
           'luminífero, debe ser menor que una sexta parte de la velocidad orbital de la Tierra.»',
  'crisis_previa': 'Si la luz era una onda propagándose en un medio mecánico estacionario que llenaba el cosmos (el '
                   "'éter luminífero'), la Tierra al orbitar alrededor del Sol a $v \\approx 30\\text{ km/s}$ debía "
                   "experimentar un 'viento de éter' que alterara la velocidad de la luz según la dirección de "
                   'propagación.',
  'summary': 'El experimento negativo más famoso y decisivo de la historia de la ciencia. Michelson y Morley '
             'construyen un interferómetro óptico de brazos ortogonales montado sobre una losa de piedra arenisca que '
             'flota en una cubeta anular de mercurio líquido para poder rotarlo suavemente sin vibraciones. Al '
             'comparar el tiempo de ida y vuelta de dos haces de luz perpendiculares, descubren con asombro que el '
             'desplazamiento de las franjas de interferencia es **rigurosamente nulo**: la velocidad de la luz $c$ es '
             'idéntica en todas las direcciones e independiente del movimiento del observador.',
  'experimento_clave': 'Interferómetro de Michelson con reflexiones múltiples en espejos que alargaban el camino '
                       'óptico efectivo a $L = 11\\text{ metros}$, capaz de detectar una centésima de franja '
                       '(correspondiente a diferencias de tiempo de $\\sim 10^{-17}\\text{ s}$).',
  'equation': '\\Delta t = t_{\\parallel} - t_{\\perp} = \\frac{2L/c}{1 - v^2/c^2} - \\frac{2L/c}{\\sqrt{1 - v^2/c^2}} '
              '\\approx \\frac{L}{c}\\left(\\frac{v}{c}\\right)^2 \\implies \\Delta N_{\\text{obs}} = 0.00 \\pm 0.01 '
              '\\ll 0.40',
  'equation_secondary': 'c(\\theta, \\mathbf{v}_{\\oplus}) = c_0 = \\text{constante universal invariante}',
  'eq_terms': ['t_∥, t_⊥: Tiempos clásicos esperados de tránsito longitudinal y transversal respecto al viento del '
               'éter',
               '(v/c)² ≈ 10⁻⁸: Efecto relativista de segundo orden que el interferómetro podía resolver con holgura',
               'ΔN_obs = 0: Ausencia total de corrimiento de franjas al rotar la mesa flotante en mercurio 360°'],
  'eq_notes': 'La topología óptica exacta del interferómetro de Michelson de 1887 es la que se escaló a brazos de 4 '
              'kilómetros en LIGO para detectar las ondas gravitacionales en 2015.',
  'legacy': 'Herida de muerte para la hipótesis del éter mecánico, inspiró la contracción de Lorentz-FitzGerald y '
            'consagró el Segundo Postulado de la Relatividad Especial de Einstein.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Invarianza de Minkowski & Cono de Luz) →',
                     'reason': 'La invarianza universal de la velocidad de la luz c demostrada por Michelson y Morley '
                               'define la estructura causal del espaciotiempo de Minkowski en la División 4.'}},
 {'id': '1887b',
  'sort_year': 1887.5,
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1887 · Hertz',
  'year': '1887',
  'author': 'Heinrich Rudolf Hertz',
  'work': 'Ueber sehr schnelle elektrische Schwingungen & Ueber einen Einfluss des ultravioletten Lichtes auf die '
          'elektrische Entladung',
  'category': 'ONDAS ELECTROMAGNÉTICAS EXPERIMENTALES, DIPOLO DE HERTZ & EFECTO FOTOELÉCTRICO',
  'institution': 'Technische Hochschule Karlsruhe & Universidad de Bonn · Alemania',
  'collaborators': 'Hermann von Helmholtz, Philipp Lenard, Guglielmo Marconi',
  'wiki_title': 'Heinrich_Hertz',
  'image_url': 'assets/milestones/1887b.jpg',
  'image_caption': 'Heinrich Hertz (1857–1894), quien demostró experimentalmente la existencia de las ondas '
                   'electromagnéticas de Maxwell y descubrió el efecto fotoeléctrico.',
  'primary_url': 'https://onlinelibrary.wiley.com/doi/10.1002/andp.18872670707',
  'primary_label': 'Consultar Artículo de Heinrich Hertz en Annalen der Physik 267 (1887) ↗',
  'quote': '«No creo que las ondas inalámbricas que he descubierto tengan ninguna aplicación práctica.» — Heinrich '
           'Hertz a sus estudiantes en 1888.',
  'crisis_previa': 'Veintidós años después de la publicación de las ecuaciones de Maxwell (1865), su predicción de '
                   'ondas electromagnéticas propagándose por el espacio libre seguía siendo una especulación '
                   'matemática sin verificación experimental directa.',
  'summary': 'Confirmación experimental triunfal de la teoría de Maxwell e irónica apertura de la física cuántica en '
             'el mismo experimento. Hertz construye un oscilador dipolar alimentado por una bobina de inducción de '
             'Ruhmkorff y una antena receptora de bucle con explosor micrométrico a varios metros de distancia. '
             'Produce ondas estacionarias de radio ($\\lambda \\approx 66\\text{ cm}$ a $450\\text{ MHz}$), mide su '
             'longitud de onda, polarización, reflexión y refracción, y verifica que se propagan a la **velocidad de '
             'la luz** $c = \\lambda \\nu$. Al mismo tiempo, observa que la luz ultravioleta facilita el salto de la '
             'chispa: el **Efecto Fotoeléctrico**.',
  'experimento_clave': 'Generador de chispa dipolar y espejo reflector de chapa de zinc en el aula de Karlsruhe para '
                       'formar ondas estacionarias electromagnéticas y medir la distancia entre nodos ($\\lambda / '
                       '2$).',
  'equation': '\\langle P_{\\text{dipolo}} \\rangle = \\frac{\\mu_0 p_0^2 \\omega^4}{12\\pi c}, \\qquad \\mathbf{S} = '
              '\\frac{1}{\\mu_0}(\\mathbf{E} \\times \\mathbf{B}), \\qquad c = \\lambda \\nu',
  'equation_secondary': 'E_\\theta(r, \\theta, t) = \\frac{\\mu_0 p_0 \\omega^2}{4\\pi r}\\sin\\theta '
                        '\\cos\\big(\\omega(t - r/c)\\big)',
  'eq_terms': ['P_dipolo ∝ p_0² ω⁴ / c: Potencia radiada al campo lejano por un dipolo eléctrico oscilante de Hertz',
               'S = (E × B)/μ_0: Vector de Poynting que mide el flujo direccional de energía electromagnética [W/m²]',
               'E_θ ∝ (sin θ / r): Campo eléctrico radiativo transversal que decae como 1/r en la zona de radiación'],
  'eq_notes': 'En su honor, la unidad internacional de frecuencia se denomina Hercio (1 Hz = 1 s⁻¹). Paradójicamente, '
              'al confirmar la onda clásica de Maxwell, descubrió el efecto fotoeléctrico que obligaría a Einstein en '
              '1905 a introducir el fotón cuántico.',
  'legacy': 'Dio nacimiento a la radio, televisión, radar, Wi-Fi, telefonía móvil, radioastronomía y a la física '
            'fotoeléctrica.',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Dinámica de Frecuencias en kHz y MHz) →',
                     'reason': 'El análisis espectral de frecuencias (medidas en Hercios y kilohercios en honor a '
                               'Hertz) y la física de radiación de ondas fundamentan toda la División 2.'}},
 {'id': '1895',
  'sort_year': 1895,
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1895 · Röntgen',
  'year': '1895',
  'author': 'Wilhelm Conrad Röntgen',
  'work': 'Über eine neue Art von Strahlen (Sobre una nueva especie de rayos)',
  'category': 'DESCUBRIMIENTO DE LOS RAYOS X, RADIOLOGÍA & CRISTALOGRAFÍA ATÓMICA',
  'institution': 'Universidad de Wurzburgo · Alemania',
  'collaborators': 'Max von Laue, William Henry Bragg & William Lawrence Bragg (difracción de rayos X en cristales, '
                   '1912)',
  'wiki_title': 'Wilhelm_Röntgen',
  'image_url': 'assets/milestones/1895.jpg',
  'image_caption': 'Wilhelm Conrad Röntgen (1845–1923), primer Premio Nobel de Física de la historia (1901) por el '
                   'descubrimiento de los Rayos X.',
  'primary_url': 'https://archive.org/details/b24758416',
  'primary_label': "Consultar Memoria Original 'Über eine neue Art von Strahlen' de W. C. Röntgen (1895) ↗",
  'quote': '«No pensé; investigué.» — Respuesta de Röntgen cuando le preguntaron qué pensó al ver brillar la pantalla '
           'fluorescente a través del cartón negro.',
  'crisis_previa': 'Se creía que toda radiación luminosa era detenida por la materia opaca ordinaria y nadie '
                   'sospechaba la existencia de radiación electromagnética ionizante de longitud de onda '
                   'sub-nanométrica comparable al espaciado interatómico.',
  'summary': 'La tarde del 8 de noviembre de 1895, trabajando con un tubo de descarga de Crookes envuelto '
             'completamente en cartulina negra opaca, Röntgen observa que una pantalla de platinocianuro de bario '
             'situada a dos metros comienza a brillar por fluorescencia en la oscuridad. Descubre una radiación '
             'penetrante desconocida a la que bautiza **Rayos X** (*X-Strahlen*), capaz de atravesar tejidos blandos y '
             'proyectar la sombra de los huesos y metales. Röntgen rehúsa patentar su descubrimiento para legarlo '
             'gratuitamente a toda la humanidad.',
  'experimento_clave': 'La histórica radiografía del 22 de diciembre de 1895 de la mano izquierda de su esposa Anna '
                       'Bertha Ludwig (mostrando los huesos de sus dedos y su anillo de bodas: *«¡He visto mi propia '
                       'muerte!»*), seguida en 1912 por la difracción de rayos X en cristales por Max von Laue y los '
                       'Bragg.',
  'equation': '2 d_{hkl} \\sin\\theta = n\\lambda \\quad (\\text{Ley de Bragg}), \\qquad \\lambda_{\\text{mín}} = '
              '\\frac{hc}{e V_{\\text{acel}}} \\approx \\frac{1.24\\times 10^{-6}\\text{ '
              'V}\\cdot\\text{m}}{V_{\\text{acel}}}',
  'equation_secondary': 'I(x) = I_0 \\exp\\big(-\\mu(\\lambda, Z)\\,x\\big), \\qquad \\mu_{\\text{foto}} \\propto Z^4 '
                        '\\lambda^3',
  'eq_terms': ['λ_mín = hc / (eV): Límite cuántico de Duane-Hunt de radiación de frenado (Bremsstrahlung) de rayos X',
               '2d sin θ = nλ: Condición de interferencia constructiva de Bragg en planos cristalinos separados por d',
               'μ ∝ Z⁴ λ³: Coeficiente de atenuación lineal fuertemente dependiente del número atómico Z (contraste '
               'óseo)'],
  'eq_notes': 'El descubrimiento de los rayos X desencadenó directamente los experimentos de Henri Becquerel (1896), '
              'J.J. Thomson (1897) y Marie Curie (1898), inaugurando la física moderna.',
  'legacy': 'Revolucionó la medicina diagnóstica en cuestión de semanas y, a través de la cristalografía de rayos X, '
            'permitió resolver la estructura atómica de los materiales, las proteínas y la doble hélice del ADN '
            '(Rosalind Franklin, Watson y Crick, 1953).',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Ley de Atenuación Exponencial Beer-Lambert) →',
                     'reason': 'La ley exponencial de transmisión y absorción radiativa en medios estratificados rige '
                               'tanto la radiología de Röntgen como la transferencia radiativa en el dosel vegetal de '
                               'la División 1.'}},
 {'id': '1897',
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1897 · Thomson',
  'year': '1897',
  'author': 'Sir J.J. Thomson',
  'work': 'Cathode Rays & The Discovery of the Subatomic Particle',
  'category': 'FÍSICA ATÓMICA & MATERIA FUNDAMENTAL',
  'institution': 'Laboratorio Cavendish, Universidad de Cambridge · Reino Unido',
  'collaborators': 'Ernest Rutherford, Charles T. R. Wilson, Robert Millikan (carga elemental e)',
  'image_url': 'assets/milestones/1897.jpg',
  'image_caption': 'Sir Joseph John Thomson en el Laboratorio Cavendish junto a sus tubos de alto vacío de rayos '
                   'catódicos.',
  'primary_url': 'https://web.lemoyne.edu/~giunta/thomson1897.html',
  'primary_label': 'Leer Publicación Original en Philosophical Magazine (Vol. 44, 1897) ↗',
  'quote': '«Como los rayos catódicos llevan una carga de electricidad negativa y son desviados por una fuerza '
           'electrostática como si estuvieran electrificados negativamente, la conclusión parece ineludible: son '
           'cargas transportadas por partículas de materia en un nuevo estado subdividido...»',
  'crisis_previa': "Desde Demócrito y John Dalton se postulaba que el átomo (*ἄτομος*, 'indivisible') era la unidad "
                   'última e inmutable de la materia, mientras que la escuela alemana (Hertz, Lenard) creía que los '
                   'rayos catódicos eran ondas en el éter porque no lograban desviarlos con campos eléctricos.',
  'summary': 'Descubrimiento de la primera partícula elemental subatómica: el **electrón**. Logrando un vacío mucho '
             'más profundo en sus tubos de descarga para eliminar el apantallamiento iónico, Thomson desvía los rayos '
             'catódicos con campos eléctricos y magnéticos cruzados. Al medir su relación carga-masa ($e/m_e$), '
             'descubre que es universal (independiente del gas o metal del cátodo) y casi 2000 veces mayor que la del '
             'ion hidrógeno.',
  'experimento_clave': 'Tubo de rayos catódicos con placas deflectoras electrostáticas internas y bobinas de Helmholtz '
                       'externas: al equilibrar la fuerza eléctrica $eE$ con la fuerza magnética de Lorentz $evB$, '
                       'midió la velocidad del haz $v = E/B$ y su deflexión parabólica.',
  'equation': '\\mathbf{F}_{\\text{Lorentz}} = q(\\mathbf{E} + \\mathbf{v} \\times \\mathbf{B}) = 0 \\implies v = '
              '\\frac{E}{B}, \\qquad \\frac{e}{m_e} = \\frac{E}{B^2 r} \\approx 1.7588 \\times 10^{11}\\text{ C/kg}',
  'equation_secondary': 'm_e = \\frac{m_{\\text{H}^+}}{1836.15} \\approx 9.109 \\times 10^{-31}\\text{ kg}, \\qquad e '
                        '\\approx 1.602 \\times 10^{-19}\\text{ C}',
  'eq_terms': ['F_Lorentz: Fuerza electromagnética total sobre una partícula cargada en movimiento',
               'e / m_e:Carga específica universal del electrón medida por deflexión cruzada',
               'r: Radio de curvatura ciclotrónica de la trayectoria bajo campo magnético puro'],
  'eq_notes': 'La universalidad absoluta de e/m_e para electrones extraídos de cualquier elemento químico planteó el '
              'enigma de la identidad cuántica que Wheeler intentaría resolver en 1940.',
  'legacy': 'Demolió la indivisibilidad del átomo, abrió la física de partículas elementales, la espectrometría de '
            'masas y toda la ingeniería electrónica moderna.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (El Electrón de Wheeler-Dirac) →',
                     'reason': 'El corpúsculo descubierto por Thomson en 1897 es el protagonista absoluto de nuestra '
                               'monografía sobre el Universo de un Solo Electrón en la División 4.'},
  'sort_year': 1897.0},
 {'id': '1898',
  'era_id': 'era2',
  'era_name': 'ERA II · TERMODINÁMICA, CAMPOS & ESTADÍSTICA',
  'short_title': '1898 · Marie Curie',
  'year': '1898',
  'author': 'Marie Skłodowska-Curie & Pierre Curie',
  'work': 'Sur une substance nouvelle radio-active, contenue dans la pechblende',
  'category': 'FÍSICA NUCLEAR, RADIACTIVIDAD & TRANSMUTACIÓN CUÁNTICA',
  'institution': 'ESPCI París & Universidad de la Sorbona · Francia',
  'collaborators': 'Henri Becquerel, Ernest Rutherford, Irène Joliot-Curie',
  'image_url': 'assets/milestones/1898.jpg',
  'image_caption': 'Marie Skłodowska-Curie (1867–1934), única persona en la historia laureada con el Premio Nobel en '
                   'Física (1903) y en Química (1911).',
  'primary_url': 'https://gallica.bnf.fr/ark:/12148/bpt6k30833/f1215.item',
  'primary_label': "Leer Comunicación Original de Marie y Pierre Curie en Comptes Rendus de l'Académie des Sciences "
                   '(1898) ↗',
  'quote': '«Nada en la vida debe ser temido, solamente comprendido. Ahora es el momento de comprender más, para que '
           'podamos temer menos.»',
  'crisis_previa': 'Los elementos químicos se consideraban especies eternas e inmutables, y la emisión espontánea e '
                   'inagotable de energía por las sales de uranio (observada por Becquerel en 1896) parecía violar '
                   'frontalmente la ley de conservación de la energía.',
  'summary': 'Acuñación del concepto de **radiactividad** y descubrimiento del Polonio y el Radio. Mediante mediciones '
             'electrómetricas de precisión extrema con una balanza de cuarzo piezoeléctrico inventada por Pierre '
             'Curie, Marie demuestra que la emisión de radiación es una **propiedad atómica intrínseca** '
             '(estrictamente proporcional al número de átomos e inmune a la temperatura, presión o estado químico), '
             'revelando que el núcleo atómico encierra una reserva colosal de energía y puede transmutarse '
             'espontáneamente.',
  'experimento_clave': 'Fraccionamiento químico de toneladas de pechblenda de Joachimsthal guiado por el electrómetro '
                       'piezoeléctrico de cuarzo compensado, detectando una actividad radiactiva 400 veces superior a '
                       'la del uranio puro.',
  'equation': '\\frac{dN(t)}{dt} = -\\lambda N(t) \\implies N(t) = N_0 e^{-\\lambda t}, \\qquad t_{1/2} = \\frac{\\ln '
              '2}{\\lambda}',
  'equation_secondary': 'Q_{\\alpha} = \\left(m_X - m_Y - m_{\\text{He}}\\right)c^2, \\qquad P_{\\text{túnel}} '
                        '\\propto \\exp\\left(-2 \\int_{r_1}^{r_2} \\sqrt{\\frac{2m}{\\hbar^2}\\big(V(r) - '
                        'E\\big)}\\,dr\\right)',
  'eq_terms': ['λ: Constante de desintegración probabilística por unidad de tiempo (proceso de Poisson sin memoria)',
               't_{1/2}: Periodo de semidesintegración nuclear característico del isótopo',
               'Q_α = Δm c²: Energía liberada a partir del defecto de masa relativista por efecto túnel cuántico'],
  'eq_notes': 'La ley exponencial de desintegración radiactiva fue la primera manifestación experimental de un proceso '
              'físico gobernado por azar cuántico puro y no por causalidad determinista.',
  'legacy': 'Fundó la física y química nuclear, la radioterapia oncológica, la geocronología radiométrica para datar '
            'la edad de la Tierra y preparó el descubrimiento del núcleo atómico de Rutherford.',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Efecto Piezoeléctrico de los Curie) →',
                     'reason': 'El efecto piezoeléctrico descubierto por Pierre y Jacques Curie y empleado por Marie '
                               'en su electrómetro es el principio físico de los sensores ultrasónicos de cavitación '
                               'de la División 2.'},
  'sort_year': 1898.0},
 {'id': '1900',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1900 · Planck',
  'year': '1900',
  'author': 'Max Karl Ernst Ludwig Planck',
  'work': 'Ueber das Gesetz der Energieverteilung im Normalspektrum',
  'category': 'CUANTIZACIÓN DE LA ACCIÓN, CUERPO NEGRO & ESCALA DE PLANCK',
  'institution': 'Universidad Friedrich-Wilhelms de Berlín & Physikalisch-Technische Reichsanstalt',
  'collaborators': 'Heinrich Rubens, Ferdinand Kurlbaum, Wilhelm Wien, Albert Einstein',
  'image_url': 'assets/milestones/1900.jpg',
  'image_caption': 'Max Planck (1858–1947), padre de la teoría cuántica y descubridor de la constante fundamental h.',
  'primary_url': 'https://onlinelibrary.wiley.com/doi/abs/10.1002/andp.19013090310',
  'primary_label': 'Consultar Paper Fundacional en Annalen der Physik (Vol. 309, 1901) ↗',
  'quote': '«En resumen, puedo caracterizar todo el procedimiento como un acto de desesperación, ya que por naturaleza '
           'soy pacífico y contrario a toda aventura dudosa... pero había que encontrar una interpretación teórica a '
           'cualquier precio, por alto que fuera, salvo la inviolabilidad de las dos leyes de la termodinámica.»',
  'crisis_previa': 'La física clásica (teorema de equipartición de Rayleigh-Jeans: $u(\\nu,T) \\propto \\nu^2 k_B T$) '
                   'predecía que cualquier cavidad en equilibrio térmico debía emitir una potencia infinita en las '
                   'altas frecuencias: la **Catástrofe Ultravioleta**.',
  'summary': 'El nacimiento de la física cuántica (14 de diciembre de 1900). Para calcular la entropía $S = k_B \\ln '
             '\\Omega$ de los resonadores electromagnéticos de una cavidad, Planck se ve obligado a postular que la '
             'energía radiante no puede emitirse ni absorberse de forma continua, sino exclusivamente en paquetes '
             'discretos o **cuantos** de magnitud $\\epsilon = h\\nu$. Además, al combinar las constantes universales '
             '$(h, c, G, k_B)$, define las unidades naturales absolutas de longitud, tiempo y masa de Planck.',
  'experimento_clave': 'Mediciones bolométricas de precisión en el infrarrojo lejano por Rubens y Kurlbaum en Berlín '
                       '(octubre de 1900), que refutaron la ley exponencial de Wien a bajas frecuencias y encajaron '
                       'con exactitud milimétrica en la fórmula de interpolación de Planck.',
  'equation': '\\epsilon = h\\nu = \\hbar\\omega, \\qquad u(\\nu, T) = \\frac{8\\pi h \\nu^3}{c^3} '
              '\\frac{1}{\\exp\\left(\\frac{h\\nu}{k_B T}\\right) - 1}',
  'equation_secondary': '\\ell_P = \\sqrt{\\frac{\\hbar G}{c^3}} \\approx 1.616 \\times 10^{-35}\\text{ m}, \\qquad '
                        't_P = \\sqrt{\\frac{\\hbar G}{c^5}} \\approx 5.391 \\times 10^{-44}\\text{ s}',
  'eq_terms': ['h = 6.62607015 × 10⁻³⁴ J·s: Cuanto elemental de acción de Planck (ħ = h / 2π)',
               '1 / (e^(hν/k_B T) - 1): Factor estadístico de ocupación bosónica que suprime los modos UV',
               'ℓ_P, t_P: Longitud y tiempo de Planck donde gravitación relativista y mecánica cuántica convergen'],
  'eq_notes': 'Cuando hν ≪ k_B T la ley de Planck recupera Rayleigh-Jeans; cuando hν ≫ k_B T recupera la caída '
              'exponencial de Wien, integrando una energía total finita (ley de Stefan-Boltzmann u = aT⁴).',
  'legacy': 'Inauguró la revolución cuántica, explicó la estabilidad de la materia, la radiación cósmica de fondo de '
            'microondas (CMB, cuerpo negro perfecto a 2.725 K) y fijó la frontera de la gravedad cuántica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 2: Escala de Planck & GUP) →',
                     'reason': 'En el Capítulo 2 de la División 4 dispones del simulador interactivo en vivo del '
                               'Microscopio de Planck y la curva GUP.'},
  'sort_year': 1900.0},
 {'id': '1904',
  'sort_year': 1904,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1904 · Lorentz & Poincaré',
  'year': '1904',
  'author': 'Hendrik Antoon Lorentz & Jules Henri Poincaré',
  'work': 'Electromagnetic phenomena in a system moving with any velocity smaller than that of light (1904) & Sur la '
          "dynamique de l'électron (1905)",
  'category': 'TRANSFORMACIONES DE LORENTZ, GRUPO DE POINCARÉ & ELECTRODINÁMICA',
  'institution': 'Universidad de Leiden · Países Bajos & Universidad de la Sorbona, París · Francia',
  'collaborators': 'Pieter Zeeman (efecto Zeeman, Nobel 1902 con Lorentz), Albert Einstein, Hermann Minkowski',
  'wiki_title': 'Hendrik_Lorentz',
  'image_url': 'assets/milestones/1904.jpg',
  'image_caption': 'Hendrik Antoon Lorentz (1853–1928, Premio Nobel 1902), figura venerada de la física teórica y '
                   'presidente de las Conferencias Solvay.',
  'primary_url': 'https://dwc.knaw.nl/DL/publications/PU00014148.pdf',
  'primary_label': 'Leer Artículo Original de H. A. Lorentz en Proceedings KNAW Amsterdam (1904) ↗',
  'quote': '«El principio de relatividad, según el cual las leyes de los fenómenos físicos deben ser las mismas tanto '
           'para un observador fijo como para uno arrastrado en un movimiento de traslación uniforme.» — Henri '
           'Poincaré (1904).',
  'crisis_previa': 'Las ecuaciones de Maxwell cambiaban de forma al aplicar las transformaciones clásicas de Galileo '
                   "($x' = x - vt$, $t' = t$), y era urgente encontrar el grupo exacto de transformaciones "
                   'espaciotemporales que dejara invariante la electrodinámica y explicara el experimento de '
                   'Michelson-Morley.',
  'summary': 'El puente matemático directo hacia la Relatividad Especial. Lorentz descubre las transformaciones '
             "exactas de coordenadas espaciales y de 'tiempo local' ($t' = \\gamma(t - vx/c^2)$) bajo las cuales las "
             'ecuaciones de Maxwell en el vacío mantienen exactamente su forma para todas las velocidades $v < c$, '
             'además de explicar el desdoblamiento magnético de líneas espectrales (**Efecto Zeeman**). Henri Poincaré '
             'bautiza estas ecuaciones como **Transformaciones de Lorentz**, demuestra que forman un grupo de simetría '
             'matemático (**Grupo de Poincaré** $ISO(1,3)$) y formula explícitamente el Principio de Relatividad y el '
             'límite causal de la velocidad de la luz.',
  'experimento_clave': 'Descubrimiento del efecto Zeeman (1896) —que permitió a Lorentz medir que la luz atómica era '
                       'emitida por electrones oscilantes con relación $e/m$ idéntica a la de Thomson— y los '
                       'experimentos de Kaufmann sobre el aumento relativista de la masa del electrón $m(v) = \\gamma '
                       'm_0$.',
  'equation': "x'^\\mu = \\Lambda^\\mu_{\\ \\nu} x^\\nu \\iff \\begin{cases} ct' = \\gamma(ct - \\beta x) \\\\ x' = "
              '\\gamma(x - \\beta ct) \\end{cases}, \\qquad \\Lambda^T \\eta \\Lambda = \\eta',
  'equation_secondary': '\\mathbf{F} = q(\\mathbf{E} + \\mathbf{v}\\times\\mathbf{B}), \\qquad \\gamma = '
                        '\\frac{1}{\\sqrt{1 - \\beta^2}}, \\quad \\beta = \\frac{v}{c}',
  'eq_terms': ['Λ^μ_ν ∈ SO⁺(1,3): Matriz de transformación de Lorentz que preserva la métrica de Minkowski η_μν',
               "t' = γ(t - vx/c²): 'Tiempo local' de Lorentz que mezcla espacio y tiempo (ruptura de la simultaneidad)",
               'ISO(1,3): Grupo inhomogéneo de Poincaré (10 generadores: 4 traslaciones, 3 rotaciones, 3 boosts)'],
  'eq_notes': 'Eugene Wigner demostró en 1939 que toda partícula elemental del universo se define matemáticamente como '
              'una representación unitaria irreducible del Grupo de Poincaré de masa m y espín s.',
  'legacy': 'Estructura algebraica de la Relatividad Especial, la Teoría Cuántica de Campos relativista y la física de '
            'partículas elementales. Poincaré también fundó la topología algebraica y la teoría del caos determinista '
            '(problema de los tres cuerpos).',
  'lab_connection': {'div': 'latente',
                     'label': 'Ir a División 5 · Dinámica Latente (Retratos de Fase & Secciones de Poincaré) →',
                     'reason': 'Los métodos geométricos cualitativos en el espacio de fases inventados por Henri '
                               'Poincaré son la base de la reconstrucción topológica de atractores de la División 5.'}},
 {'id': '1905',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1905 · Einstein (RE)',
  'year': '1905',
  'author': 'Albert Einstein',
  'work': 'Zur Elektrodynamik bewegter Körper & Annus Mirabilis Papers',
  'category': 'RELATIVIDAD ESPECIAL, CUANTO DE LUZ & ESPACIOTIEMPO DE MINKOWSKI',
  'institution': 'Oficina Federal de la Propiedad Intelectual, Berna · Suiza',
  'collaborators': 'Hendrik Antoon Lorentz, Henri Poincaré, Hermann Minkowski, Michele Besso',
  'image_url': 'assets/milestones/1905.jpg',
  'image_caption': 'Albert Einstein en Berna durante su Annus Mirabilis (1905), cuando publicó cuatro artículos que '
                   'refundaron la física.',
  'primary_url': 'https://einsteinpapers.press.princeton.edu/vol2-doc/311',
  'primary_label': 'Ver Manuscrito en Digital Einstein Papers (Princeton University Press) ↗',
  'quote': "«La introducción de un 'éter luminífero' resultará superflua, en la medida en que la concepción que aquí "
           "se desarrollará no requerirá un 'espacio absolutamente en reposo' dotado de propiedades especiales.»",
  'crisis_previa': 'Existía una incompatibilidad radical entre la mecánica de Newton (invariante bajo transformaciones '
                   "de Galileo, donde las velocidades se suman $c' = c + v$) y la electrodinámica de Maxwell (donde la "
                   'velocidad de la luz $c$ es una constante universal fija), agravada por el resultado nulo del '
                   'interferómetro de Michelson-Morley (1887).',
  'summary': 'En un solo año (*Annus Mirabilis*), Einstein: 1) Explica el efecto fotoeléctrico postulando que la '
             'propia luz está compuesta por cuantos corpusculares de energía $E=h\\nu$ (fotones); 2) Demuestra la '
             'realidad física de los átomos mediante la difusión estocástica del movimiento browniano; 3) Formula la '
             '**Relatividad Especial** a partir de dos axiomas (relatividad inercial e invarianza de $c$), demoliendo '
             'la simultaneidad absoluta; y 4) Deduce la equivalencia universal entre masa inercial y energía $E = '
             'mc^2$.',
  'experimento_clave': 'Interferómetro de Michelson-Morley, efecto fotoeléctrico con potencial de frenado lineal en '
                       'frecuencia $eV_0 = h\\nu - \\Phi$ (confirmado por Millikan en 1915) y dilatación temporal del '
                       'tiempo de vida de muones relativistas.',
  'equation': 'ds^2 = \\eta_{\\mu\\nu} dx^\\mu dx^\\nu = -c^2 dt^2 + dx^2 + dy^2 + dz^2, \\qquad E^2 = (pc)^2 + (m_0 '
              'c^2)^2',
  'equation_secondary': "t' = \\gamma\\left(t - \\frac{vx}{c^2}\\right), \\quad \\gamma = \\frac{1}{\\sqrt{1 - "
                        'v^2/c^2}}, \\qquad E_{\\text{kin}}^{\\text{foto}} = h\\nu - \\Phi_{\\text{trabajo}}',
  'eq_terms': ['ds² = -c²dτ²: Intervalo espaciotemporal invariante de Lorentz en la variedad de Minkowski',
               'γ: Factor relativista de Lorentz que gobierna la dilatación del tiempo y contracción de longitudes',
               'E² = (pc)² + (m_0 c²)²: Relación de dispersión relativista energía-momento en el cono de luz'],
  'eq_notes': 'Hermann Minkowski reformuló en 1908 la teoría de Einstein como la geometría de un espacio-tiempo '
              'cuadridimensional pseudo-euclídeo con métrica η_μν = diag(-1, +1, +1, +1).',
  'legacy': 'Cimiento de toda la física de altas energías, aceleradores de partículas, energía nuclear, células '
            'fotovoltaicas, láseres y sincronización de relojes atómicos GPS.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Fotoquímica Cuántica & SIF) →',
                     'reason': 'La absorción de cuantos de luz (fotones de Einstein) por el centro de reacción del '
                               'Fotosistema II es el punto de partida de la División 1.'},
  'sort_year': 1905.0},
 {'id': '1911',
  'sort_year': 1911,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1911 · Rutherford',
  'year': '1911',
  'author': 'Ernest Rutherford (con Hans Geiger & Ernest Marsden)',
  'work': 'The Scattering of α and β Particles by Matter and the Structure of the Atom',
  'category': 'DESCUBRIMIENTO DEL NÚCLEO ATÓMICO, DISPERSIÓN DE RUTHERFORD & FÍSICA NUCLEAR',
  'institution': 'Universidad de Mánchester & Laboratorio Cavendish, Cambridge · Reino Unido',
  'collaborators': 'Hans Geiger, Ernest Marsden, Frederick Soddy, Niels Bohr, James Chadwick',
  'wiki_title': 'Ernest_Rutherford',
  'image_url': 'assets/milestones/1911.jpg',
  'image_caption': 'Ernest Rutherford (1871–1937, Premio Nobel 1908), padre de la física nuclear y descubridor del '
                   'núcleo atómico y del protón.',
  'primary_url': 'https://web.lemoyne.edu/~giunta/rutherford.html',
  'primary_label': "Leer 'The Scattering of α and β Particles by Matter' en Philosophical Magazine 21 (1911) ↗",
  'quote': '«Fue casi tan increíble como si dispararas un proyectil de 15 pulgadas contra un trozo de papel de seda y '
           'volviera rebotado para golpearte a ti.» — Ernest Rutherford.',
  'crisis_previa': "Tras el descubrimiento del electrón por Thomson, el modelo aceptado del átomo era el 'budín de "
                   "pasas' (*plum pudding*): una esfera difusa de carga positiva de $10^{-10}\\text{ m}$ con "
                   'electrones incrustados, la cual jamás podría desviar partículas alfa de alta energía en más de una '
                   'fracción de grado.',
  'summary': 'Descubrimiento de la arquitectura nuclear de la materia. Cuando Hans Geiger y el joven estudiante Ernest '
             'Marsden bombardean una finísima lámina de oro ($400\\text{ nm}$) con partículas $\\alpha$ '
             '($\\text{He}^{2+}$), descubren que 1 de cada 8000 partículas rebota hacia atrás ($\\theta > 90^\\circ$). '
             'Rutherford calcula en 1911 que este rebote colosal solo es posible si prácticamente **el 99.97% de la '
             'masa del átomo y toda su carga positiva $+Ze$ están concentradas en un núcleo central diminuto** de '
             'radio $R_N \\sim 10^{-15}\\text{ m}$ ($100.000$ veces menor que el átomo), siendo el resto del átomo '
             'espacio vacío recorrido por electrones.',
  'experimento_clave': 'Experimento de la lámina de oro de Geiger-Marsden (1909) con pantalla giratoria de centelleo '
                       'de sulfuro de zinc ($\\text{ZnS}$) observada al microscopio en la oscuridad, verificando la '
                       'dependencia $\\sin^{-4}(\\theta/2)$.',
  'equation': '\\frac{d\\sigma}{d\\Omega} = \\left(\\frac{Z_1 Z_2 e^2}{16\\pi\\varepsilon_0 E_{\\text{kin}}}\\right)^2 '
              '\\frac{1}{\\sin^4(\\theta / 2)}, \\qquad b(\\theta) = \\frac{Z_1 Z_2 e^2}{8\\pi\\varepsilon_0 '
              'E_{\\text{kin}}}\\cot\\left(\\frac{\\theta}{2}\\right)',
  'equation_secondary': 'r_{\\text{mín}} = \\frac{Z_1 Z_2 e^2}{4\\pi\\varepsilon_0 E_{\\text{kin}}} \\sim '
                        '10^{-14}\\text{ m}, \\qquad R_{\\text{núcleo}} \\approx r_0 A^{1/3} \\quad (r_0 \\approx '
                        '1.2\\text{ fm})',
  'eq_terms': ['dσ/dΩ: Sección eficaz diferencial de dispersión coulombiana elástica por unidad de ángulo sólido',
               '1 / sin⁴(θ/2): Firma angular hiperbólica universal de una fuerza puntual 1/r² (electrostática o '
               'gravitatoria)',
               'b(θ): Parámetro de impacto que vincula la distancia de aproximación con el ángulo de deflexión θ'],
  'eq_notes': 'El paradigma del experimento de dispersión de Rutherford (bombardear un blanco y medir dσ/dΩ) se '
              'convirtió en el método universal de toda la física de altas energías, desde el descubrimiento de los '
              'quarks en SLAC hasta el LHC.',
  'legacy': 'Abrió la física nuclear, el descubrimiento del protón (1919, primera reacción nuclear artificial '
            '$^{14}\\text{N} + \\alpha \\to \\,^{17}\\text{O} + p$) y planteó la inestabilidad radiativa del átomo '
            'planetario que obligó a Niels Bohr a cuantizar las órbitas en 1913.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Escala Femtométrica del Protón a Planck) →',
                     'reason': 'La escala nuclear de Rutherford (10⁻¹⁵ m, radio del protón) es exactamente el punto de '
                               'partida superior del deslizador del Microscopio Cuántico-Gravitacional en el Capítulo '
                               '2 de la División 4.'}},
 {'id': '1913',
  'sort_year': 1913,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1913 · Niels Bohr',
  'year': '1913',
  'author': 'Niels Henrik David Bohr',
  'work': 'On the Constitution of Atoms and Molecules (Philosophical Magazine, Trilogía de 1913)',
  'category': 'MODELO CUÁNTICO DEL ÁTOMO, SALTOS CUÁNTICOS & ESPECTROSCOPÍA ATÓMICA',
  'institution': 'Universidad de Mánchester & Instituto Niels Bohr, Universidad de Copenhague · Dinamarca',
  'collaborators': 'Ernest Rutherford, Arnold Sommerfeld, James Franck & Gustav Hertz (experimento Franck-Hertz, 1914)',
  'wiki_title': 'Niels_Bohr',
  'image_url': 'assets/milestones/1913.jpg',
  'image_caption': 'Niels Bohr (1885–1962, Premio Nobel 1922), arquitecto del átomo cuántico y mentor de toda la '
                   'generación fundadora de la mecánica cuántica en Copenhague.',
  'primary_url': 'https://web.lemoyne.edu/~giunta/bohr.html',
  'primary_label': "Leer 'On the Constitution of Atoms and Molecules' de Niels Bohr (1913) ↗",
  'quote': '«Aquellos que no quedan conmocionados cuando se encuentran por primera vez con la teoría cuántica no '
           'pueden haberla entendido.» — Niels Bohr.',
  'crisis_previa': 'Según la electrodinámica clásica de Maxwell-Larmor, un electrón orbitando alrededor del núcleo de '
                   'Rutherford está acelerado centrípetamente, por lo que debía irradiar su energía de forma continua '
                   'y caer en espiral hacia el núcleo en apenas $\\sim 10^{-11}\\text{ segundos}$ (colapso radiativo '
                   'de la materia), además de no poder explicar las líneas discretas de la fórmula empírica de '
                   'Balmer-Rydberg.',
  'summary': 'Aplicación audaz de la constante $h$ de Planck a la estructura de la materia. Bohr postula que: 1) El '
             'electrón solo puede habitar un conjunto discreto de **estados estacionarios** donde su momento angular '
             'orbital está cuantizado en múltiplos enteros de $\\hbar$ ($L = n\\hbar$) sin emitir radiación; y 2) La '
             'emisión o absorción de un fotón ocurre únicamente mediante una transición discontinua (**salto '
             'cuántico**) entre dos niveles estacionarios con frecuencia $\\nu = (E_i - E_f)/h$. Con ello calcula '
             'desde primeros principios la **Constante de Rydberg** $R_\\infty$ con un acuerdo experimental de 4 '
             'cifras significativas.',
  'experimento_clave': 'Deducción teórica exacta de las series espectrales de Lyman, Balmer y Paschen del hidrógeno, '
                       'la predicción del espectro del helio ionizado $\\text{He}^+$ y el experimento de colisión '
                       'inelástica de electrones en vapor de mercurio de Franck y Hertz (1914).',
  'equation': 'L_n = m_e v_n r_n = n\\hbar, \\qquad E_n = -\\frac{m_e e^4}{2(4\\pi\\varepsilon_0)^2 '
              '\\hbar^2}\\frac{1}{n^2} = -\\frac{13.6057\\text{ eV}}{n^2} \\quad (n = 1, 2, 3, \\dots)',
  'equation_secondary': 'h\\nu = E_i - E_f \\implies \\frac{1}{\\lambda} = R_\\infty \\left(\\frac{1}{n_f^2} - '
                        '\\frac{1}{n_i^2}\\right), \\qquad a_0 = \\frac{4\\pi\\varepsilon_0 \\hbar^2}{m_e e^2} '
                        '\\approx 0.529177\\text{ \\AA}',
  'eq_terms': ['L_n = nħ: Condición de cuantización del momento angular orbital (equivalente a 2πr = nλ_dB)',
               'a_0 ≈ 0.529 Å: Radio de Bohr del estado fundamental del átomo de hidrógeno (n = 1)',
               'R_∞ = m_e e⁴ / (8 ε_0² h³ c) ≈ 1.097373 × 10⁷ m⁻¹: Constante espectroscópica universal de Rydberg'],
  'eq_notes': 'Cuando Einstein conoció la deducción de Bohr del espectro del helio ionizado, exclamó: «Entonces éste '
              'es uno de los mayores descubrimientos de todos los tiempos».',
  'legacy': 'Explicó el origen cuántico de los espectros atómicos, la estructura de capas electrónicas de la tabla '
            'periódica de Mendeléyev, el Principio de Correspondencia ($n \\gg 1$) y el láser (emisión estimulada de '
            'Einstein de 1917 entre niveles de Bohr).',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Transiciones Electrónicas & Fluorescencia SIF) →',
                     'reason': 'Los saltos cuánticos radiativos entre estados electrónicos excitados y el estado '
                               'fundamental postulados por Bohr explican las líneas de Fraunhofer y la fluorescencia '
                               'de la clorofila en la División 1.'}},
 {'id': '1915',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1915 · Einstein (RG)',
  'year': '1915',
  'author': 'Albert Einstein',
  'work': 'Die Feldgleichungen der Gravitation',
  'category': 'RELATIVIDAD GENERAL, GEOMETRÍA DE RIEMANN & GRAVITACIÓN',
  'institution': 'Academia Prusiana de Ciencias & Instituto Kaiser Wilhelm, Berlín',
  'collaborators': 'Marcel Grossmann, David Hilbert, Karl Schwarzschild, Arthur Eddington',
  'image_url': 'assets/milestones/1915.jpg',
  'image_caption': 'Albert Einstein retratado en 1921 por Ferdinand Schmutzer tras la confirmación de la deflexión '
                   'estelar en el eclipse de 1919.',
  'primary_url': 'https://einsteinpapers.press.princeton.edu/vol6-doc/244',
  'primary_label': "Consultar 'Las Ecuaciones de Campo' en Princeton Einstein Papers (Doc. 25, 1915) ↗",
  'quote': '«El espacio-tiempo le dice a la materia cómo moverse; la materia le dice al espacio-tiempo cómo curvarse.» '
           '(Síntesis geometrodinámica de John A. Wheeler)',
  'crisis_previa': 'La ley gravitatoria de Newton postulaba acción instantánea a distancia ($c \\to \\infty$), '
                   "violando la causalidad relativista, y era incapaz de explicar la anomalía secular de $43''$ de "
                   'arco por siglo en la precesión del perihelio de Mercurio.',
  'summary': "La culminación de ocho años de lucha intelectual a partir del **Principio de Equivalencia** ('el "
             "pensamiento más feliz de mi vida': un observador en caída libre no siente su propio peso). Einstein "
             'identifica el campo gravitatorio con el tensor métrico $g_{\\mu\\nu}(x)$ de una variedad '
             'pseudoriemanniana curva: las partículas libres siguen geodésicas de curvatura y el tensor de Einstein '
             '$G_{\\mu\\nu}$ se acopla proporcionalmente al tensor de energía-momento $T_{\\mu\\nu}$.',
  'experimento_clave': "Cálculo exacto de los $43''$/siglo del perihelio de Mercurio (18 de noviembre de 1915) y la "
                       'expedición de Arthur Eddington al eclipse solar del 29 de mayo de 1919 en la isla de Príncipe '
                       'y Sobral, que midió la deflexión de la luz estelar $\\Delta \\theta = 4GM/(c^2 R_\\odot) '
                       "\\approx 1.75''$ (el doble del valor newtoniano).",
  'equation': 'G_{\\mu\\nu} + \\Lambda g_{\\mu\\nu} \\equiv R_{\\mu\\nu} - \\frac{1}{2} R g_{\\mu\\nu} + \\Lambda '
              'g_{\\mu\\nu} = \\frac{8\\pi G}{c^4} T_{\\mu\\nu}',
  'equation_secondary': '\\frac{d^2 x^\\mu}{d\\tau^2} + \\Gamma^\\mu_{\\alpha\\beta} \\frac{dx^\\alpha}{d\\tau} '
                        '\\frac{dx^\\beta}{d\\tau} = 0, \\qquad R_S = \\frac{2GM}{c^2}',
  'eq_terms': ['g_μν: Tensor métrico dinámico de 10 componentes independientes que define distancias y tiempos',
               'G_μν = R_μν - ½ R g_μν: Tensor de curvatura de Einstein con divergencia covariante nula (∇^μ G_μν = 0)',
               'T_μν: Tensor de energía-momento-tensiones de toda la materia y campos no gravitatorios'],
  'eq_notes': 'Un sistema acoplado de 10 ecuaciones en derivadas parciales hiperbólicas no lineales para la geometría '
              'dinámica del cosmos.',
  'legacy': 'Predijo los agujeros negros (solución de Schwarzschild y Kerr), la expansión del universo '
            '(Friedmann-Lemaître), las lentes gravitacionales, el corrimiento al rojo gravitatorio y las ondas '
            'gravitacionales.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Horizonte de Schwarzschild & GUP) →',
                     'reason': 'El radio de Schwarzschild R_S = 2GM/c² deducido de las ecuaciones de Einstein de 1915 '
                               'gobierna el colapso de la sonda en el simulador de Planck de la División 4.'},
  'sort_year': 1915.0},
 {'id': '1918',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1918 · Noether',
  'year': '1918',
  'author': 'Amalie Emmy Noether',
  'work': 'Invariante Variationsprobleme (Nachrichten von der Gesellschaft der Wissenschaften zu Göttingen)',
  'category': 'SIMETRÍAS CONTINUAS, GRUPOS DE LIE & LEYES DE CONSERVACIÓN',
  'institution': 'Universidad de Gotinga · Alemania (invitada por David Hilbert y Felix Klein)',
  'collaborators': 'David Hilbert, Felix Klein, Hermann Weyl, Albert Einstein',
  'image_url': 'assets/milestones/1918.jpg',
  'image_caption': 'Emmy Noether (1882–1935), calificada por Albert Einstein como «el genio matemático creativo más '
                   'significativo desde que comenzó la educación superior de las mujeres».',
  'primary_url': 'https://eudml.org/doc/59024',
  'primary_label': "Leer 'Invariante Variationsprobleme' en Göttinger Nachrichten (1918) ↗",
  'quote': '«Mis métodos son realmente métodos de trabajo y de pensamiento; por eso se han infiltrado en todas partes '
           'de forma anónima.»',
  'crisis_previa': 'Al formular la Relatividad General en 1915, Hilbert y Einstein descubrieron con desconcierto que '
                   'la conservación local ordinaria de la energía parecía fallar en un espaciotiempo curvo general, '
                   'sin comprender por qué se conservan la energía, el momento o la carga.',
  'summary': 'Uno de los teoremas más profundos y bellos de toda la ciencia. Emmy Noether demuestra dos teoremas '
             'fundamentales: **Primer Teorema** — A toda simetría diferenciable continua (grupo de Lie global de '
             'dimensión finita) de la Acción $\\mathcal{S}$ le corresponde biunívocamente una corriente conservada '
             '$\\partial_\\mu j^\\mu = 0$ y una carga constante en el tiempo; **Segundo Teorema** — Las simetrías '
             'locales de dimensión infinita (invarianza gauge y difeomorfismos) imponen identidades diferenciales '
             'exactas entre las ecuaciones de campo (identidades de Bianchi).',
  'experimento_clave': 'Resolución matemática definitiva de la conservación de la energía en Relatividad General y '
                       'unificación de todas las leyes de conservación de la física clásica y cuántica bajo la teoría '
                       'de invariantes variacionales.',
  'equation': '\\delta \\mathcal{S} = 0 \\iff \\partial_\\mu j^\\mu = 0, \\qquad j^\\mu = \\frac{\\partial '
              '\\mathcal{L}}{\\partial(\\partial_\\mu \\phi_a)} \\delta \\phi_a - \\mathcal{T}^\\mu_{\\ \\nu} \\delta '
              'x^\\nu',
  'equation_secondary': '\\text{Traslación } t \\implies E, \\quad \\text{Traslación } \\mathbf{x} \\implies '
                        '\\mathbf{p}, \\quad \\text{Rotación } SO(3) \\implies \\mathbf{L}, \\quad \\text{Fase } U(1) '
                        '\\implies Q',
  'eq_terms': ['j^μ: Cuadricorriente de Noether cuya divergencia cuadridimensional se anula sobre las soluciones '
               '(on-shell)',
               'T^μ_ν: Tensor canónico de energía-momento generado por invariancia bajo traslaciones espaciotemporales',
               'Fase U(1) → Q: La invariancia bajo rotación compleja del campo ψ → e^(iα)ψ conserva la carga '
               'eléctrica'],
  'eq_notes': 'El Teorema de Noether reveló que las leyes de conservación no son axiomas empíricos fortuitos, sino '
              'consecuencias geométricas necesarias de las simetrías del universo.',
  'legacy': 'Pilar arquitectónico del Modelo Estándar de física de partículas ($SU(3)_C \\times SU(2)_L \\times '
            'U(1)_Y$), la gravitación y el diseño de arquitecturas de inteligencia artificial con sesgos inductivos '
            'físicos.',
  'lab_connection': {'div': 'latente',
                     'label': 'Ir a División 5 · Dinámica Latente (Conservación de Noether en IA) →',
                     'reason': 'En la División 5 demostramos experimentalmente cómo una red neuronal estándar viola la '
                               'simetría temporal de Noether (derivando la energía), mientras que una red simpléctica '
                               'la conserva.'},
  'sort_year': 1918.0},
 {'id': '1923',
  'sort_year': 1923,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1923 · Compton',
  'year': '1923',
  'author': 'Arthur Holly Compton',
  'work': 'A Quantum Theory of the Scattering of X-Rays by Light Elements',
  'category': 'EFECTO COMPTON, MOMENTO LINEAL DEL FOTÓN & COLISIÓN RELATIVISTA',
  'institution': 'Universidad Washington en San Luis & Universidad de Chicago · EE. UU.',
  'collaborators': 'Peter Debye (quien dedujo independientemente la cinemática relativista en 1923), Charles T. R. '
                   'Wilson',
  'wiki_title': 'Arthur_Compton',
  'image_url': 'assets/milestones/1923.jpg',
  'image_caption': 'Arthur Holly Compton (1892–1962, Premio Nobel 1927), quien demostró de forma irrefutable que los '
                   'cuantos de luz portan momento lineal p = h/λ.',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.21.483',
  'primary_label': "Leer 'A Quantum Theory of the Scattering of X-Rays' en Physical Review 21, 483 (1923) ↗",
  'quote': '«La dispersión de rayos X por electrones individuales obedece exactamente a las leyes de conservación de '
           'la energía y del momento lineal de una colisión elástica entre dos bolas de billar relativistas.»',
  'crisis_previa': 'Incluso dieciocho años después del artículo de Einstein de 1905 sobre el efecto fotoeléctrico, la '
                   'mayoría de los físicos (incluido Niels Bohr hasta 1923) se resistían a aceptar que la luz '
                   "estuviera compuesta por partículas reales ('fotones'), pues la dispersión clásica de Thomson "
                   'predecía que la radiación dispersada debía tener exactamente la misma longitud de onda que la '
                   'incidente.',
  'summary': 'La prueba definitiva de la realidad corpuscular del **fotón**. Al dispersar rayos X monocromáticos de '
             'molibdeno sobre un blanco de grafito, Compton mide con un espectrómetro cristalino de Bragg que la '
             "radiación dispersada a un ángulo $\\theta$ presenta una longitud de onda mayor ($\\lambda' > \\lambda$). "
             "Demuestra que el corrimiento $\\Delta \\lambda = \\lambda' - \\lambda$ se deduce exactamente tratando al "
             'cuanto de luz como una partícula relativista de masa cero con energía $E = h\\nu$ y **momento lineal** '
             '$p = h/\\lambda$ que choca elásticamente contra un electrón en reposo.',
  'experimento_clave': 'Medición espectrométrica de rayos X $K_\\alpha$ del molibdeno ($\\lambda = 0.709\\text{ '
                       '\\AA}$) dispersados a $45^\\circ$, $90^\\circ$ y $135^\\circ$, y observación simultánea del '
                       'electrón de retroceso en cámaras de niebla de Wilson (experimento de Bothe y Geiger, 1925, que '
                       'confirmó la conservación evento a evento).',
  'equation': "\\Delta \\lambda = \\lambda' - \\lambda = \\frac{h}{m_e c}(1 - \\cos\\theta) = \\lambda_C (1 - "
              '\\cos\\theta), \\qquad p_{\\gamma} = \\frac{E_{\\gamma}}{c} = \\frac{h}{\\lambda} = \\hbar k',
  'equation_secondary': '\\lambda_C \\equiv \\frac{h}{m_e c} \\approx 2.42631 \\times 10^{-12}\\text{ m} \\ '
                        "(0.02426\\text{ \\AA}), \\qquad k_\\mu^{\\gamma} + p_\\mu^{e} = k'^{\\gamma}_\\mu + "
                        "p'^{e}_\\mu",
  'eq_terms': ['λ_C = h / (m_e c): Longitud de onda de Compton del electrón (escala donde emergen pares e⁻e⁺)',
               'p_γ = h / λ = ħk: Momento lineal corpuscular transportado por un fotón individual',
               '1 - cos θ: Dependencia geométrica cinemática derivada de la conservación del 4-momento relativista'],
  'eq_notes': 'A distancias menores que la longitud de onda reducida de Compton ƛ_C = ħ/(m_e c) ≈ 386 fm, la '
              'localización de un electrón requiere energías E > 2m_e c² que crean pares electrón-positrón del vacío.',
  'legacy': 'Venció las últimas resistencias contra el fotón (bautizado así por Gilbert N. Lewis en 1926), inspiró '
            'directamente a Louis de Broglie a invertir la relación ($\\lambda = h/p$) para los electrones un año '
            'después y es un proceso central en astrofísica de altas energías (efecto Compton inverso y efecto '
            'Sunyaev-Zeldovich en el CMB).',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cinemática Relativista QED & Escala Compton) →',
                     'reason': 'La dispersión Compton γ + e⁻ → γ + e⁻ es el proceso fundamental de árbol calculado '
                               'mediante el propagador fermiónico S_F(p) de Feynman en el Capítulo 4 de la División '
                               '4.'}},
 {'id': '1924',
  'sort_year': 1924,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1924 · De Broglie',
  'year': '1924',
  'author': 'Louis Victor Pierre Raymond, Duque de Broglie',
  'work': 'Recherches sur la théorie des quanta (Tesis Doctoral, Universidad de la Sorbona)',
  'category': 'ONDAS DE MATERIA, DUALIDAD ONDA-CORPÚSCULO UNIVERSAL & DIFRACCIÓN ELECTRÓNICA',
  'institution': 'Universidad de París (Sorbona) · Francia',
  'collaborators': 'Paul Langevin, Albert Einstein, Clinton Davisson & Lester Germer, George Paget Thomson',
  'wiki_title': 'Louis_de_Broglie',
  'image_url': 'assets/milestones/1924.jpg',
  'image_caption': 'Louis de Broglie (1892–1987, Premio Nobel 1929), cuya tesis doctoral de 1924 descubrió la '
                   'naturaleza ondulatoria de toda la materia.',
  'primary_url': 'https://theses.hal.science/tel-00006807',
  'primary_label': 'Descargar Tesis Doctoral Original de Louis de Broglie (1924, HAL Archives) ↗',
  'quote': '«Ha levantado una esquina del gran velo.» — Carta de Albert Einstein a Paul Langevin tras leer la tesis '
           'doctoral de Louis de Broglie en 1924.',
  'crisis_previa': 'Mientras que la luz mostraba una desconcertante dualidad entre onda (Maxwell, Young) y partícula '
                   '(Einstein, Compton), la materia ordinaria (electrones, protones, átomos) seguía considerándose '
                   'compuesta exclusivamente por corpúsculos puntuales, y la regla de cuantización de Bohr ($L = '
                   'n\\hbar$) parecía un postulado ad hoc sin explicación física.',
  'summary': 'Unificación simétrica de la materia y la radiación bajo la **Dualidad Onda-Corpúsculo Universal**. En su '
             'tesis doctoral de 1924, Louis de Broglie propone que si los fotones de luz tienen momento corpuscular $p '
             '= h/\\lambda$, entonces inversamente **toda partícula material de momento $p = \\gamma m v$ lleva '
             'asociada una onda física de longitud de onda $\\lambda_{\\text{dB}} = h/p$** y frecuencia $\\nu = E/h$. '
             'Demuestra de inmediato que las órbitas estacionarias de Bohr en el átomo son simplemente aquellas '
             'circunferencias donde la onda del electrón encaja un número entero de longitudes de onda sin interferir '
             'destructivamente consigo misma ($2\\pi r = n\\lambda$).',
  'experimento_clave': 'En 1927, Clinton Davisson y Lester Germer en Bell Labs (por difracción en un monocristal de '
                       'níquel) y George Paget Thomson en Aberdeen —el hijo de J.J. Thomson, quien había probado en '
                       '1897 que el electrón es una partícula— demostraron que los haces de electrones producen '
                       'anillos de difracción idénticos a los de los rayos X.',
  'equation': '\\lambda_{\\text{dB}} = \\frac{h}{p} = \\frac{h}{\\gamma m v}, \\qquad \\mathbf{p} = \\hbar\\mathbf{k}, '
              '\\qquad E = \\hbar\\omega, \\qquad 2\\pi r_n = n\\lambda_{\\text{dB}} \\implies L_n = n\\hbar',
  'equation_secondary': 'v_{\\text{grupo}} = \\frac{\\partial \\omega}{\\partial k} = \\frac{\\partial E}{\\partial p} '
                        '= v_{\\text{partícula}}, \\qquad v_{\\text{fase}} = \\frac{\\omega}{k} = \\frac{E}{p} = '
                        '\\frac{c^2}{v}',
  'eq_terms': ['λ_dB = h / p: Longitud de onda cuántica de De Broglie asociada a cualquier partícula con momento p',
               '2πr_n = nλ_dB: Condición de onda estacionaria resonante que explica geométricamente el átomo de Bohr',
               'v_grupo = ∂E/∂p = v: Igualdad exacta entre la velocidad de grupo del paquete de ondas y la velocidad '
               'mecánica'],
  'eq_notes': 'Cuando a Erwin Schrödinger le preguntaron en Zúrich a finales de 1925: «Si los electrones son ondas de '
              'De Broglie, ¿cuál es su ecuación de onda?», su respuesta dos semanas después fue la Ecuación de '
              'Schrödinger.',
  'legacy': 'Hizo posible el microscopio electrónico (resolución sub-atómica mil veces superior a la óptica), la '
            'interferometría de átomos fríos, la difracción de neutrones y la mecánica ondulatoria.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 2 y 3: Ondas de Materia & Fase de Dirac) →',
                     'reason': 'Tanto la relación λ = h/p en el Microscopio de Planck (Cap. 2) como la evolución de la '
                               'fase de onda e^(-i(Et - p·x)/ħ) en el simulador de Dirac (Cap. 3) provienen de Louis '
                               'de Broglie.'}},
 {'id': '1924b',
  'sort_year': 1924.5,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1924 · Bose-Einstein',
  'year': '1924',
  'author': 'Satyendra Nath Bose & Albert Einstein',
  'work': 'Plancks Gesetz und Lichtquantenhypothese (1924) & Quantentheorie des einatomigen idealen Gases (1925)',
  'category': 'INDISTINGUIBILIDAD CUÁNTICA, ESTADÍSTICA DE BOSE-EINSTEIN & CONDENSADO BEC',
  'institution': 'Universidad de Daca (Bengala) & Academia Prusiana de Ciencias, Berlín',
  'collaborators': "Paul Dirac (quien bautizó a las partículas de espín entero como 'bosones' en honor a Bose), Eric "
                   'Cornell, Carl Wieman & Wolfgang Ketterle (primer BEC experimental, 1995)',
  'wiki_title': 'Satyendra_Nath_Bose',
  'image_url': 'assets/milestones/1924b.jpg',
  'image_caption': 'Satyendra Nath Bose (1894–1974), padre de la estadística cuántica de partículas indistinguibles de '
                   'espín entero (bosones).',
  'primary_url': 'https://link.springer.com/article/10.1007/BF01327326',
  'primary_label': 'Consultar Artículo Fundacional de S. N. Bose en Zeitschrift für Physik 26, 178 (1924) ↗',
  'quote': '«Respetado Maestro: Me he atrevido a enviarle el artículo adjunto para su apreciación... He intentado '
           'deducir el coeficiente de la ley de Planck independientemente de la electrodinámica clásica.» — Carta de '
           'S. N. Bose a Einstein (4 de junio de 1924).',
  'crisis_previa': 'Todas las deducciones previas de la ley del cuerpo negro de Planck (incluidas las del propio '
                   'Planck y Einstein) contenían una contradicción lógica interna: utilizaban la electrodinámica '
                   'clásica de ondas continuas para contar la densidad de modos $(8\\pi\\nu^2/c^3)$ y luego la '
                   'multiplicaban por la energía cuantizada de partículas discretas.',
  'summary': 'El descubrimiento de la **Indistinguibilidad Cuántica**. Un joven físico indio desconocido en Daca, '
             'Satyendra Nath Bose, envía a Einstein un manuscrito rechazado por *Philosophical Magazine* donde deduce '
             'la ley de Planck tratando a la radiación como un gas puro de fotones **rigurosamente indistinguibles**, '
             'cambiando la regla combinatoria clásica de Maxwell-Boltzmann por una nueva estadística de celdas de '
             'espacio de fases de volumen $h^3$. Einstein traduce personalmente el artículo al alemán, lo extiende a '
             'átomos masivos y descubre que por debajo de una temperatura crítica $T_c$, una fracción macroscópica de '
             'átomos colapsa en el mismo estado cuántico fundamental: el **Condensado de Bose-Einstein (BEC)**.',
  'experimento_clave': 'Enfriamiento por láser y evaporación magnética de átomos de Rubidio-87 a $170\\text{ '
                       'nanokelvin}$ por Eric Cornell y Carl Wieman (JILA) y de Sodio-23 por Wolfgang Ketterle (MIT) '
                       'en 1995 (Premio Nobel 2001), creando el quinto estado de la materia: una onda cuántica '
                       'macroscópica coherente.',
  'equation': '\\langle n_i \\rangle_{\\text{BE}} = \\frac{g_i}{\\exp\\!\\left(\\frac{\\varepsilon_i - \\mu}{k_B '
              'T}\\right) - 1}, \\qquad T_c = \\frac{2\\pi\\hbar^2}{m k_B}\\left(\\frac{n}{\\zeta(3/2)}\\right)^{2/3}, '
              '\\qquad \\frac{N_0}{N} = 1 - \\left(\\frac{T}{T_c}\\right)^{3/2}',
  'equation_secondary': '\\Psi_{\\text{sim}}(x_1, x_2) = +\\Psi_{\\text{sim}}(x_2, x_1), \\qquad [\\hat{a}_k, '
                        "\\hat{a}_{k'}^\\dagger] = \\delta_{kk'}",
  'eq_terms': ['⟨n_i⟩_BE: Número medio de ocupación bosónica sin límite de partículas por estado cuántico (μ ≤ 0)',
               'T_c: Temperatura crítica de condensación de Bose-Einstein (ζ(3/2) ≈ 2.612)',
               'Ψ(x₁,x₂) = +Ψ(x₂,x₁): Simetría total de la función de onda de muchos cuerpos bajo intercambio de '
               'bosones'],
  'eq_notes': "La estadística de Bose-Einstein reveló que las partículas cuánticas idénticas no tienen 'etiqueta de "
              "identidad individual': permutar dos partículas no genera un nuevo microestado físico.",
  'legacy': 'Explicó el láser (condensación coherente de fotones en un modo), la superfluidez del Helio-4, la '
            'superconductividad por pares de Cooper, los átomos ultrafríos y dio nombre a todas las partículas '
            'mediadoras de fuerza del universo y al bosón de Higgs.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Indistinguibilidad Cuántica de Partículas) →',
                     'reason': 'La indistinguibilidad absoluta descubierta por Bose en 1924 es la respuesta profunda '
                               'de la Teoría Cuántica de Campos al misterio que motivó el Universo de un Solo Electrón '
                               'de Wheeler.'}},
 {'id': '1925',
  'sort_year': 1925,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1925 · Pauli',
  'year': '1925',
  'author': 'Wolfgang Ernst Pauli (y Estadística de Fermi-Dirac)',
  'work': 'Über den Zusammenhang des Abschlusses der Elektronengruppen im Atom mit der Komplexstruktur der Spektren',
  'category': 'PRINCIPIO DE EXCLUSIÓN DE PAULI, ESPÍN FERMIÓNICO, ESTABILIDAD DE LA MATERIA & NEUTRINO',
  'institution': 'Universidad de Hamburgo & ETH Zúrich · Alemania / Suiza',
  'collaborators': 'Enrico Fermi & Paul Dirac (estadística de Fermi-Dirac, 1926), George Uhlenbeck & Samuel Goudsmit, '
                   'Freeman Dyson & Elliott Lieb',
  'wiki_title': 'Wolfgang_Pauli',
  'image_url': 'assets/milestones/1925.jpg',
  'image_caption': "Wolfgang Pauli (1900–1958, Premio Nobel 1945), la 'conciencia crítica de la física cuántica', "
                   'descubridor del Principio de Exclusión y del neutrino.',
  'primary_url': 'https://link.springer.com/article/10.1007/BF02980631',
  'primary_label': 'Leer Artículo Original sobre el Principio de Exclusión en Zeitschrift für Physik 31, 765 (1925) ↗',
  'quote': '«He hecho algo terrible: he postulado una partícula que no puede ser detectada.» — Wolfgang Pauli al '
           'proponer el neutrino en 1930 para salvar la conservación de la energía en la desintegración beta.',
  'crisis_previa': 'En el modelo atómico de Bohr no había ninguna razón por la cual todos los electrones de un átomo '
                   'pesado (como el carbono, el hierro o el uranio) no cayeran juntos al nivel fundamental más bajo '
                   '$n=1$, lo que habría anulado toda la diversidad de la química y la tabla periódica.',
  'summary': 'El principio que sostiene la arquitectura de la materia y la química en el universo. Pauli introduce un '
             'cuarto número cuántico de dos valores posibles (*Zweideutigkeit*, identificado poco después como la '
             'proyección de **espín** $m_s = \\pm 1/2$ representado por las **Matrices de Pauli** '
             '$\\boldsymbol{\\sigma}$) y formula el **Principio de Exclusión**: dos fermiones idénticos jamás pueden '
             'ocupar simultáneamente el mismo estado cuántico ($n, \\ell, m_\\ell, m_s$). En lenguaje de función de '
             'onda (Fermi-Dirac, 1926), el estado de muchos fermiones debe ser **totalmente antisimétrico** bajo el '
             'intercambio de dos partículas ($\\Psi(x_1, x_2) = -\\Psi(x_2, x_1)$).',
  'experimento_clave': 'Explicación exacta de las longitudes de los periodos de la Tabla Periódica ($2, 8, 18, 32 = '
                       '2n^2$), el experimento de Stern-Gerlach (cuantización espacial del espín en un campo magnético '
                       'inhomogéneo) y la detección del neutrino de Pauli por Cowan y Reines en 1956.',
  'equation': '\\Psi_{\\text{fermión}}(x_1, x_2) = -\\Psi_{\\text{fermión}}(x_2, x_1) \\implies \\Psi(x, x) = 0, '
              '\\qquad \\{\\hat{c}_i, \\hat{c}_j^\\dagger\\} = \\delta_{ij}, \\quad \\{\\hat{c}_i, \\hat{c}_j\\} = 0',
  'equation_secondary': '\\langle n_i \\rangle_{\\text{FD}} = \\frac{1}{\\exp\\!\\left(\\frac{\\varepsilon_i - '
                        'E_F}{k_B T}\\right) + 1}, \\qquad [\\sigma_a, \\sigma_b] = 2i\\varepsilon_{abc}\\sigma_c, '
                        '\\qquad P_{\\text{deg}} = \\frac{(3\\pi^2)^{2/3}\\hbar^2}{5 m_e} n_e^{5/3}',
  'eq_terms': ['Ψ(x₁,x₂) = -Ψ(x₂,x₁): Antisimetría fermiónica (determinante de Slater) que anula la amplitud cuando x₁ '
               '= x₂',
               '{ĉ_i, ĉ_j†} = δ_ij: Álgebra de anticonmutación de operadores de creación y aniquilación fermiónicos '
               '(c†² = 0)',
               'P_deg ∝ n^(5/3): Presión cuántica de degeneración de Fermi que sostiene a los sólidos, enanas blancas '
               'y estrellas de neutrones'],
  'eq_notes': 'En 1940 Pauli demostró el Teorema Espín-Estadística en TCC relativista: la causalidad microscópica y la '
              'positividad de la energía exigen que las partículas de espín entero sean bosones y las de espín '
              'semientero (1/2, 3/2...) sean fermiones.',
  'legacy': 'Explica por qué la materia sólida es extensa e incompresible (teorema de Dyson-Lenard de estabilidad de '
            'la materia), toda la química periódica, las bandas electrónicas de conductores y semiconductores y la '
            'estructura estelar.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Espinores Fermiónicos & Mar de Dirac) →',
                     'reason': 'Las matrices de espín σ_i de Pauli y el principio de exclusión fermiónico construyen '
                               'los espinores de 4 componentes de Dirac y el vacío fermiónico en los Capítulos 3 y 4 '
                               'de la División 4.'}},
 {'id': '1926',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1926 · Schrödinger & Heisenberg',
  'year': '1926',
  'author': 'Werner Heisenberg, Erwin Schrödinger & Max Born',
  'work': 'Mecánica Matricial (1925) & Quantisierung als Eigenwertproblem (1926)',
  'category': 'MECÁNICA CUÁNTICA NO RELATIVISTA, ÁLGEBRA DE OPERADORES & FUNCIÓN DE ONDA',
  'institution': 'Universidad de Gotinga, Universidad de Zúrich & Instituto Niels Bohr, Copenhague',
  'collaborators': 'Niels Bohr, Pascual Jordan, Wolfgang Pauli, Louis de Broglie',
  'image_url': 'assets/milestones/1926.jpg',
  'image_caption': 'Erwin Schrödinger (1887–1961), autor de la ecuación de evolución cuántica para la función de onda '
                   'Ψ.',
  'primary_url': 'https://onlinelibrary.wiley.com/doi/10.1002/andp.19263840404',
  'primary_label': "Consultar 'Quantisierung als Eigenwertproblem' de Schrödinger en Annalen der Physik (1926) ↗",
  'quote': '«Si vamos a tener que seguir soportando estos malditos saltos cuánticos, lamento haberme metido siquiera '
           'en la teoría cuántica.» — Erwin Schrödinger a Niels Bohr.',
  'crisis_previa': 'El antiguo modelo atómico semiclásico de Bohr-Sommerfeld (1913) era un híbrido inconsistente que '
                   'solo funcionaba para el átomo de hidrógeno, fracasando al predecir las intensidades espectrales, '
                   'el átomo de helio o la dispersión aperiódica.',
  'summary': 'En menos de doce meses nacen dos formulaciones aparentemente opuestas pero matemáticamente isomorfas de '
             'la nueva Mecánica Cuántica: Heisenberg, Born y Jordan reemplazan las coordenadas clásicas por matrices '
             'de observables no conmutativos ($[\\hat{x}, \\hat{p}] = i\\hbar$), mientras que Schrödinger —inspirado '
             'en las ondas de materia de Louis de Broglie ($\\lambda = h/p$)— deduce la ecuación diferencial en '
             'derivadas parciales para la función de onda $\\Psi(\\mathbf{r},t)$ en el espacio de Hilbert. Max Born '
             'aporta la regla probabilística $|\\Psi|^2$.',
  'experimento_clave': 'Difracción de electrones en cristales de níquel por Davisson y Germer (1927) —que probó que '
                       'las partículas materiales interfieren como ondas— y la deducción exacta del espectro discreto '
                       'de autovalores del átomo de hidrógeno $E_n = -13.6\\text{ eV}/n^2$.',
  'equation': 'i\\hbar \\frac{\\partial}{\\partial t}\\Psi(\\mathbf{r}, t) = \\hat{H}\\Psi(\\mathbf{r}, t) = '
              '\\left(-\\frac{\\hbar^2}{2m}\\nabla^2 + V(\\mathbf{r})\\right)\\Psi(\\mathbf{r}, t)',
  'equation_secondary': '[\\hat{x}_j, \\hat{p}_k] = i\\hbar \\delta_{jk}, \\qquad \\Delta x \\, \\Delta p_x \\ge '
                        '\\frac{\\hbar}{2}, \\qquad \\rho_{\\text{prob}}(\\mathbf{r}, t) = |\\Psi(\\mathbf{r}, t)|^2',
  'eq_terms': ['Ψ(r,t): Amplitud de probabilidad compleja (vector de estado |Ψ⟩ en espacio de Hilbert L²)',
               'Ĥ = -ħ²/2m ∇² + V: Operador hamiltoniano autoadjunto cuyos autovalores son las energías cuantizadas',
               '[x̂, p̂] = iħ: Relación de conmutación canónica que impone el Principio de Incertidumbre de '
               'Heisenberg'],
  'eq_notes': 'La ecuación de Schrödinger es unitaria y determinista en la evolución de Ψ, pero intrínsecamente '
              'probabilística en el colapso proyectivo de la medición (regla de Born).',
  'legacy': 'Explicó toda la tabla periódica de los elementos, el enlace químico covalente (Heitler-London, Pauling), '
            'el efecto túnel, los láseres, los transistores y la resonancia magnética.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Ecología (Excitones Cuánticos en Clorofila) →',
                     'reason': 'La transferencia coherente de excitones en las antenas de clorofila y los rendimientos '
                               'cuánticos Φ_PSII y Φ_SIF se rigen por la ecuación de Schrödinger.'},
  'sort_year': 1926.0},
 {'id': '1927',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1927 · Solvay',
  'year': '1927',
  'author': 'Quinta Conferencia Solvay (Bohr, Einstein, Curie, Dirac, Heisenberg)',
  'work': 'Électrons et Photons: La Consagración de la Mecánica Cuántica',
  'category': 'FUNDAMENTOS CUÁNTICOS, COMPLEMENTARIEDAD & DEBATE BOHR-EINSTEIN',
  'institution': 'Instituto Internacional de Física Solvay, Bruselas · Bélgica',
  'collaborators': '29 participantes (17 Premios Nobel): Lorentz, Planck, Einstein, Bohr, Marie Curie, Dirac, Pauli, '
                   'Born, Heisenberg, Schrödinger, De Broglie, Compton...',
  'image_url': 'assets/milestones/1927.jpg',
  'image_caption': 'La Quinta Conferencia Solvay en Bruselas (octubre de 1927), la fotografía científica más célebre '
                   'de la historia (17 Premios Nobel).',
  'primary_url': 'https://www.lorentz.leidenuniv.nl/history/solvay/solvay.html',
  'primary_label': 'Ver Actas y Archivo Histórico de las Conferencias Solvay (Lorentz Institute) ↗',
  'quote': '«Dios no juega a los dados con el universo.» — Albert Einstein. «¡Einstein, deja de decirle a Dios lo que '
           'tiene que hacer con sus dados!» — Niels Bohr.',
  'crisis_previa': 'Aunque el formalismo matemático cuántico ya predecía los espectros atómicos con éxito arrollador, '
                   'existía una guerra epistemológica sobre su ontología: ¿es la función de onda $\\Psi$ una onda '
                   'física real (Schrödinger), una guía piloto determinista (De Broglie) o una descripción '
                   'probabilística completa e irreductible de la naturaleza (Bohr, Heisenberg)?',
  'summary': 'El duelo intelectual más trascendental del siglo XX, presidido por H. A. Lorentz en Bruselas. Niels Bohr '
             'y Werner Heisenberg presentan la **Interpretación de Copenhague** (Principio de Complementariedad '
             'onda-corpúsculo e Incertidumbre $\\Delta x \\Delta p \\ge \\hbar/2$). Durante los desayunos y cenas en '
             'el Hotel Métropole, Einstein propone ingeniosos experimentos mentales de doble rendija con retroceso '
             'para violar la incertidumbre de Heisenberg, y Bohr los refuta cada noche utilizando la propia dilatación '
             'temporal gravitatoria de Einstein.',
  'experimento_clave': "El experimento mental de la doble rendija con obturador móvil y la 'caja de fotones' de "
                       'Einstein colgada de una balanza de resorte: Bohr demostró que la incertidumbre en la posición '
                       'dentro del campo gravitatorio induce una incertidumbre en el ritmo del reloj ($\\Delta T / T = '
                       'g \\Delta x / c^2$) que restaura exactamente $\\Delta E \\Delta t \\ge \\hbar/2$.',
  'equation': '\\Delta x \\, \\Delta p_x \\ge \\frac{\\hbar}{2}, \\qquad \\Delta E \\, \\Delta t \\ge '
              '\\frac{\\hbar}{2}, \\qquad \\mathcal{V}^2 + \\mathcal{D}^2 \\le 1',
  'equation_secondary': '\\langle A \\rangle = \\operatorname{Tr}(\\hat{\\rho} \\hat{A}), \\qquad \\sigma_A \\sigma_B '
                        '\\ge \\frac{1}{2}\\big|\\langle [\\hat{A}, \\hat{B}] \\rangle\\big|',
  'eq_terms': ['Δx Δp ≥ ħ/2: Límite cuántico fundamental de preparación y medición simultánea de variables conjugadas',
               'V² + D² ≤ 1: Dualidad de Englert-Greenberger entre visibilidad de interferencia (onda) y '
               'distinguibilidad de camino (partícula)',
               'ρ̂: Operador matriz de densidad introducido por Von Neumann y Landau en 1927'],
  'eq_notes': 'El debate Bohr-Einstein en Solvay 1927 sembró directamente la semilla de la paradoja EPR (1935), el '
              'teorema de Bell (1964) y la información cuántica moderna.',
  'legacy': 'Consagró el marco operacional de la física cuántica moderna e impulsó el nacimiento de la óptica '
            'cuántica, la criptografía cuántica y los ordenadores cuánticos.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Incertidumbre de Heisenberg a Planck) →',
                     'reason': 'El Principio de Incertidumbre debatido en Solvay 1927 se extiende con correcciones '
                               'gravitacionales (GUP) en el Capítulo 2 de la División 4.'},
  'sort_year': 1927.0},
 {'id': '1928',
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1928 · Dirac',
  'year': '1928',
  'author': 'Paul Adrien Maurice Dirac',
  'work': 'The Quantum Theory of the Electron',
  'category': 'MECÁNICA CUÁNTICA RELATIVISTA, ESPINORES & ANTIMATERIA',
  'institution': "St. John's College, Universidad de Cambridge · Reino Unido",
  'collaborators': 'Wolfgang Pauli, Hermann Weyl, Carl David Anderson (descubrimiento experimental del positrón, 1932)',
  'image_url': 'assets/milestones/1928.jpg',
  'image_caption': 'Paul Dirac (Premio Nobel 1933 a los 31 años), titular de la Cátedra Lucasiana de Matemáticas en '
                   'Cambridge (la misma de Newton).',
  'primary_url': 'https://royalsocietypublishing.org/doi/10.1098/rspa.1928.0023',
  'primary_label': 'Leer Artículo Original en Proceedings of the Royal Society A (1928) ↗',
  'quote': '«Mi ecuación era más inteligente que yo. Una ecuación hermosa que sea matemática y lógicamente coherente '
           'es más probable que sea correcta que una fea que encaje con datos experimentales preliminares.»',
  'crisis_previa': 'La ecuación de Schrödinger no era invariante de Lorentz (derivada primera en $t$, derivada segunda '
                   'en $\\mathbf{x}$), mientras que la ecuación relativista escalar de Klein-Gordon ($(\\Box + '
                   'm^2)\\phi = 0$) producía densidades de probabilidad negativas y no explicaba el espín $1/2$ del '
                   'electrón ni su factor giromagnético $g=2$.',
  'summary': 'Triunfo supremo de la belleza matemática en la física. Buscando una ecuación de onda relativista lineal '
             "de primer orden tanto en tiempo como en espacio, Dirac factoriza el operador de d'Alembert introduciendo "
             'un álgebra de matrices $4\\times 4$ anticonmutativas ($\\gamma^\\mu$, álgebra de Clifford) que actúan '
             'sobre un **espinor de cuatro componentes** $\\psi(x)$. Sin haberlo introducido a mano, de la ecuación '
             'emergen automáticamente: 1) El espín intrínseco $S = \\hbar/2$; 2) El momento magnético anómalo $g=2$; '
             '3) La estructura fina del hidrógeno; y 4) Dos componentes adicionales de frecuencia negativa que '
             'conducen a la predicción teórica de la **antimateria** (el positrón $e^+$).',
  'experimento_clave': 'Descubrimiento experimental del positrón ($e^+$) en 1932 por Carl D. Anderson en una cámara de '
                       'niebla de rayos cósmicos con campo magnético: una traza con idéntica relación masa-carga que '
                       'el electrón pero curvándose en sentido opuesto.',
  'equation': '(i\\hbar \\gamma^\\mu \\partial_\\mu - m_e c)\\psi(x) = 0, \\qquad \\{\\gamma^\\mu, \\gamma^\\nu\\} = '
              '\\gamma^\\mu \\gamma^\\nu + \\gamma^\\nu \\gamma^\\mu = 2\\eta^{\\mu\\nu}\\mathbf{I}_4',
  'equation_secondary': 'j^\\mu = \\bar{\\psi}\\gamma^\\mu \\psi = (\\psi^\\dagger \\psi, \\, c\\psi^\\dagger '
                        '\\boldsymbol{\\alpha}\\psi), \\qquad \\partial_\\mu j^\\mu = 0, \\qquad E = \\pm '
                        '\\sqrt{(pc)^2 + (m_e c^2)^2}',
  'eq_terms': ['ψ(x) = (ψ_1, ψ_2, ψ_3, ψ_4)^T: Campo espinorial bispinor de Dirac (partícula spin ↑↓ y antipartícula '
               'spin ↑↓)',
               'γ^μ: Matrices de Dirac 4×4 que satisfacen el álgebra de Clifford del espaciotiempo de Minkowski',
               'j^μ = ψ̄γ^μψ: Cuadricorriente de probabilidad y carga con densidad j⁰ = ψ†ψ ≥ 0 estrictamente definida '
               'positiva'],
  'eq_notes': 'La existencia de las soluciones de energía negativa (-E_p) obligó a abandonar la mecánica cuántica de '
              'una sola partícula y fundar la Teoría Cuántica de Campos con creación y aniquilación de pares.',
  'legacy': 'Predijo por primera vez en la historia la existencia de todo un espejo de materia (antimateria), '
            'fundamentó la tomografía médica por emisión de positrones (PET), los materiales de Dirac (grafeno) y todo '
            'el sector fermiónico del Modelo Estándar.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 3: Simulador de Dirac) →',
                     'reason': 'El Capítulo 3 de la División 4 incluye el simulador interactivo de fase espinorial de '
                               'Dirac y la inversión temporal de la 4-corriente.'},
  'sort_year': 1928.0},
 {'id': '1929',
  'sort_year': 1929,
  'era_id': 'era3',
  'era_name': 'ERA III · RELATIVIDAD, SIMETRÍAS & CUÁNTICA',
  'short_title': '1929 · Hubble & Lemaître',
  'year': '1929',
  'author': 'Georges Lemaître & Edwin Powell Hubble',
  'work': 'Un Univers homogène de masse constante et de rayon croissant (1927) & A Relation between Distance and '
          'Radial Velocity among Extra-Galactic Nebulae (1929)',
  'category': 'EXPANSIÓN DEL UNIVERSO, LEY DE HUBBLE-LEMAÎTRE & COSMOLOGÍA DEL BIG BANG',
  'institution': 'Universidad Católica de Lovaina · Bélgica & Observatorio del Monte Wilson, Pasadena · EE. UU.',
  'collaborators': 'Alexander Friedmann (1922), Vesto Slipher, Henrietta Swan Leavitt (relación periodo-luminosidad de '
                   'las Cefeidas), Milton Humason',
  'wiki_title': 'Edwin_Hubble',
  'image_url': 'assets/milestones/1929.jpg',
  'image_caption': 'Edwin Hubble (1889–1953) en el telescopio Hooker de 100 pulgadas del Monte Wilson, con el que '
                   'descubrió las galaxias externas y la expansión cósmica.',
  'primary_url': 'https://www.pnas.org/doi/10.1073/pnas.15.3.168',
  'primary_label': 'Leer Artículo Original de Edwin Hubble en PNAS 15, 168 (1929) ↗',
  'quote': '«Podríamos concebir el comienzo del universo en la forma de un átomo único cuyo peso atómico es la masa '
           'total del universo.» — Georges Lemaître (1931).',
  'crisis_previa': 'Desde Aristóteles hasta el propio Einstein en 1917 (quien introdujo artificialmente la constante '
                   'cosmológica $\\Lambda$ para forzar un universo estático), toda la física asumía como '
                   'incuestionable que el cosmos a gran escala era eterno, inmóvil e invariable en tamaño.',
  'summary': 'El descubrimiento de que el universo tiene una historia dinámica y está en **expansión métrica**. En '
             '1927, el físico y sacerdote belga Georges Lemaître resuelve las ecuaciones de campo de Einstein '
             '(independientemente de Friedmann, 1922) y deduce teóricamente que el espacio se expande y que las '
             'galaxias deben alejarse con velocidad proporcional a su distancia ($v = H_0 d$), proponiendo en 1931 el '
             "origen cósmico a partir de un 'Átomo Primigenio' (**Big Bang**). En 1929, Edwin Hubble —usando las "
             'estrellas variables Cefeidas de Henrietta Leavitt en el telescopio del Monte Wilson junto a los '
             'corrimientos al rojo de Slipher— confirma observacionalmente la ley lineal de expansión.',
  'experimento_clave': 'Calibración de distancias extragalácticas mediante estrellas Cefeidas en Andrómeda (M31) y 24 '
                       'galaxias cercanas combinada con la medición espectroscópica del corrimiento al rojo '
                       'Doppler-cosmológico $z = \\Delta \\lambda / \\lambda_0$.',
  'equation': 'v_{\\text{rec}} = H_0 \\, d, \\qquad 1 + z = \\frac{\\lambda_{\\text{obs}}}{\\lambda_{\\text{emit}}} = '
              '\\frac{a(t_0)}{a(t_{\\text{emit}})}, \\qquad H(t) \\equiv \\frac{\\dot{a}(t)}{a(t)}',
  'equation_secondary': 'H^2 = \\left(\\frac{\\dot{a}}{a}\\right)^2 = \\frac{8\\pi G}{3}\\rho - \\frac{k c^2}{a^2} + '
                        '\\frac{\\Lambda c^2}{3} \\quad (\\text{Ecuación de Friedmann-Lemaître})',
  'eq_terms': ['a(t): Factor de escala cósmico adimensional de la métrica de Friedmann-Lemaître-Robertson-Walker '
               '(FLRW)',
               'H_0 ≈ 70 (km/s)/Mpc: Parámetro de Hubble-Lemaître que mide la tasa actual de expansión del espacio',
               'z = a(t_0)/a(t) - 1: Corrimiento al rojo cosmológico provocado por el estiramiento métrico de la '
               'longitud de onda'],
  'eq_notes': 'Cuando Einstein visitó a Hubble en el Monte Wilson en 1931, reconoció que la expansión cósmica era real '
              'y abandonó su modelo de universo estático.',
  'legacy': 'Transformó la cosmología de una especulación filosófica en una ciencia física observacional de precisión, '
            'permitiendo calcular la edad del universo ($13.800$ millones de años) y su historia térmica desde la '
            'época de Planck.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cosmología Primordial & Asimetría Bariónica) →',
                     'reason': 'La expansión y enfriamiento del universo temprano de Friedmann-Lemaître-Hubble '
                               'proporciona la tercera condición de Sájarov (salida del equilibrio térmico) analizada '
                               'en el Capítulo 4 de la División 4.'}},
 {'id': '1931',
  'sort_year': 1931,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1931 · Chandrasekhar & Oppenheimer',
  'year': '1931',
  'author': 'Subrahmanyan Chandrasekhar & J. Robert Oppenheimer',
  'work': 'The Highly Collapsed Configurations of a Stellar Mass (1931) & On Continued Gravitational Contraction '
          '(1939)',
  'category': 'LÍMITE DE CHANDRASEKHAR, COLAPSO GRAVITACIONAL & AGUJEROS NEGROS ASTROFÍSICOS',
  'institution': 'Universidad de Cambridge (Trinity College) & Universidad de California, Berkeley',
  'collaborators': 'Ralph Fowler, Hartland Snyder, George Volkoff, Lev Landau, Roger Penrose',
  'wiki_title': 'Subrahmanyan_Chandrasekhar',
  'image_url': 'assets/milestones/1931.jpg',
  'image_caption': 'Subrahmanyan Chandrasekhar (1910–1995, Premio Nobel 1983), quien a los 19 años calculó la masa '
                   'límite de las estrellas enanas blancas en su viaje en barco de la India a Inglaterra.',
  'primary_url': 'https://iopscience.iop.org/article/10.1086/143324',
  'primary_label': "Leer 'The Maximum Mass of Ideal White Dwarfs' de S. Chandrasekhar en Astrophysical Journal 74 "
                   '(1931) ↗',
  'quote': '«Las estrellas de una masa superior a este límite no pueden alcanzar el estado final de enana blanca... '
           'queda abierta la especulación hacia un colapso continuo.» — Subrahmanyan Chandrasekhar (1935).',
  'crisis_previa': 'Arthur Eddington y la comunidad astrofísica creían que todas las estrellas, al agotar su '
                   'combustible nuclear, debían enfriarse pacíficamente hasta formar una enana blanca sostenida por la '
                   'presión de degeneración electrónica de Pauli ($P \\propto n_e^{5/3}$), considerando absurdo que '
                   'una estrella pudiera colapsar indefinidamente.',
  'summary': 'El descubrimiento del destino final de las estrellas masivas y del nacimiento físico de los **agujeros '
             'negros**. Durante su travesía marítima hacia Cambridge en 1930, el joven Chandrasekhar combina la '
             'estadística cuántica de Fermi-Dirac con la **Relatividad Especial**: cuando la densidad estelar es tan '
             'alta que los electrones degenerados se vuelven ultrarrelativistas ($E \\approx pc$), la ecuación de '
             'estado se ablanda de $P \\propto \\rho^{5/3}$ a $P \\propto \\rho^{4/3}$, incapaz de detener a la '
             'gravedad por encima de la **Masa Límite de Chandrasekhar** ($M_{\\text{Ch}} \\approx 1.44\\,M_\\odot$). '
             'En 1939, J. Robert Oppenheimer y Hartland Snyder resuelven en Relatividad General el colapso de una '
             'estrella que supera el límite de neutrones (Tolman-Oppenheimer-Volkoff), demostrando por primera vez que '
             'la estrella cruza su radio de Schwarzschild y forma un **agujero negro**.',
  'experimento_clave': 'Uniformidad luminosa de las Supernovas Tipo Ia (explosiones termonucleares de enanas blancas '
                       'que alcanzan exactamente la masa de Chandrasekhar $1.44\\,M_\\odot$, utilizadas hoy como '
                       'candelas estándar cosmológicas) y la detección de agujeros negros estelares desde Cygnus X-1 '
                       'hasta LIGO.',
  'equation': 'M_{\\text{Ch}} = \\frac{\\omega_3^0 \\sqrt{3\\pi}}{2}\\left(\\frac{\\hbar c}{G}\\right)^{3/2} '
              '\\frac{1}{(\\mu_e m_H)^2} \\approx \\frac{5.83}{\\mu_e^2}\\,M_\\odot \\approx 1.44\\,M_\\odot',
  'equation_secondary': 'P_{\\text{NR}} \\propto \\rho^{5/3} \\xrightarrow{v \\to c} P_{\\text{UR}} = '
                        '\\frac{(3\\pi^2)^{1/3}}{4}\\hbar c \\, n_e^{4/3}, \\qquad M_{\\text{Planck}} = '
                        '\\sqrt{\\frac{\\hbar c}{G}} \\implies M_{\\text{Ch}} \\sim '
                        '\\frac{M_{\\text{Planck}}^3}{m_p^2}',
  'eq_terms': ['M_Ch ≈ 1.44 M_☉: Masa máxima absoluta de una estrella degenerada de electrones (μ_e ≈ 2)',
               '(ħc / G)^(3/2) = M_Planck³: Combinación magistral de relatividad (c), cuántica (ħ) y gravitación (G)',
               'P_UR ∝ n^(4/3): Ablandamiento relativista de la presión de Fermi que desencadena la inestabilidad '
               'gravitacional'],
  'eq_notes': 'Observe que la masa de Chandrasekhar depende únicamente de las tres constantes fundamentales de la '
              'naturaleza (ħ, c, G) y de la masa del protón m_p.',
  'legacy': 'Abrió la astrofísica relativista moderna: supernovas, púlsares (estrellas de neutrones), agujeros negros '
            'de Oppenheimer-Snyder y los teoremas de singularidad de Roger Penrose y Stephen Hawking.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 2: Colapso Gravitacional & Horizonte R_S) →',
                     'reason': 'El colapso gravitacional por debajo del radio de Schwarzschild demostrado por '
                               'Chandrasekhar y Oppenheimer es la base física de la formación de horizontes en la '
                               'División 4.'}},
 {'id': '1932',
  'sort_year': 1932,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1932 · Chadwick & Fermi',
  'year': '1932',
  'author': 'Sir James Chadwick & Enrico Fermi',
  'work': 'Possible Existence of a Neutron (1932) & Tentativo di una teoria dei raggi β (1934)',
  'category': 'DESCUBRIMIENTO DEL NEUTRÓN, INTERACCIÓN NUCLEAR DÉBIL & ENERGÍA NUCLEAR',
  'institution': "Laboratorio Cavendish, Cambridge & Universidad de Roma 'La Sapienza' / Universidad de Chicago",
  'collaborators': 'Ernest Rutherford, Irène & Frédéric Joliot-Curie, Werner Heisenberg, Lise Meitner & Otto Hahn '
                   '(fisión nuclear, 1938)',
  'wiki_title': 'Enrico_Fermi',
  'image_url': 'assets/milestones/1932.jpg',
  'image_caption': 'Enrico Fermi (1901–1954, Premio Nobel 1938), el último físico universal maestro tanto de la teoría '
                   'cuántica como del experimento nuclear.',
  'primary_url': 'https://www.nature.com/articles/129312a0',
  'primary_label': "Consultar 'Possible Existence of a Neutron' de James Chadwick en Nature 129, 312 (1932) ↗",
  'quote': '«El navegador italiano acaba de aterrizar en el Nuevo Mundo.» — Mensaje cifrado de Arthur Compton tras '
           'lograr Enrico Fermi la primera reacción nuclear en cadena autosostenida en Chicago (2 de diciembre de '
           '1942).',
  'crisis_previa': "Antes de 1932 se creía que el núcleo atómico estaba compuesto por protones y 'electrones "
                   "nucleares' (por ejemplo, el $^{14}\\text{N}$ tendría 14 protones y 7 electrones), pero eso violaba "
                   'la relación de incertidumbre $\\Delta x \\Delta p \\ge \\hbar/2$ y daba un espín nuclear erróneo '
                   '(semientero en vez del espín entero $I=1$ medido para el $^{14}\\text{N}$).',
  'summary': 'Completitud de los ladrillos del núcleo atómico y descubrimiento de una nueva fuerza fundamental de la '
             'naturaleza. En febrero de 1932, James Chadwick demuestra que la radiación penetrante emitida al '
             'bombardear berilio con partículas $\\alpha$ no son rayos gamma, sino una partícula neutra de masa casi '
             'idéntica a la del protón: el **Neutrón** ($n$). Dos años después (1934), Enrico Fermi formula la primera '
             'teoría cuántica de campos donde las partículas se crean y destruyen fuera de la electrodinámica: la '
             '**Interacción Nuclear Débil** ($n \\to p + e^- + \\bar{\\nu}_e$), acoplando cuatro corrientes '
             'fermiónicas de Dirac en un vértice puntual con la constante de acoplamiento de Fermi $G_F$.',
  'experimento_clave': 'Bombardeo de $^{9}\\text{Be} + \\alpha \\to \\,^{12}\\text{C} + n$ midiendo el retroceso de '
                       'protones en parafina por Chadwick (1932), el descubrimiento de las reacciones nucleares '
                       'inducidas por neutrones lentos de Fermi (1934) y la fisión nuclear del Uranio-235 explicada '
                       'por Lise Meitner y Otto Frisch (1938).',
  'equation': 'n \\longrightarrow p + e^- + \\bar{\\nu}_e, \\qquad \\mathcal{L}_{\\text{Fermi}} = '
              '-\\frac{G_F}{\\sqrt{2}}\\big(\\bar{\\psi}_p \\gamma^\\mu (1 - '
              'g_A\\gamma^5)\\psi_n\\big)\\big(\\bar{\\psi}_e \\gamma_\\mu (1 - \\gamma^5)\\psi_\\nu\\big)',
  'equation_secondary': 'G_F \\equiv \\frac{\\sqrt{2} g^2}{8 m_W^2 (\\hbar c)^3} \\approx 1.166378 \\times '
                        '10^{-5}\\text{ GeV}^{-2}, \\qquad \\Gamma_{\\beta} \\propto G_F^2 \\, m_e^5',
  'eq_terms': ['n → p + e⁻ + ν̄_e: Desintegración beta donde un neutrón se transmuta creando un par '
               'electrón-antineutrino',
               'G_F: Constante de acoplamiento débil de Fermi (límite de baja energía q² ≪ m_W² del intercambio del '
               'bosón W⁻)',
               'L_Fermi: Interacción de contacto de cuatro fermiones de Dirac (corriente cargada V - A)'],
  'eq_notes': 'La teoría de Fermi de 1934 demostró por primera vez que el electrón emitido en la radiactividad beta no '
              'preexistía dentro del núcleo: es creado instantáneamente en el vértice cuántico de interacción.',
  'legacy': 'Abrió la física de neutrones, la fisión y energía nuclear, la nucleosíntesis estelar (ciclo pp del Sol '
            'impulsado por la fuerza débil de Fermi) y el camino hacia la teoría electrodébil del Modelo Estándar.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Creación de Fermiones en TCC) →',
                     'reason': 'La creación y aniquilación de fermiones mediante operadores de campo cuántico '
                               'introducida por Fermi en 1934 es la base de la Segunda Cuantización en el Capítulo 4 '
                               'de la División 4.'}},
 {'id': '1935',
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1935 · Paradoja EPR',
  'year': '1935',
  'author': 'Albert Einstein, Boris Podolsky & Nathan Rosen',
  'work': 'Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?',
  'category': 'ENTRELAZAMIENTO CUÁNTICO, NO-SEPARABILIDAD & INFORMACIÓN CUÁNTICA',
  'institution': 'Institute for Advanced Study (IAS), Princeton · Nueva Jersey, EE. UU.',
  'collaborators': "Erwin Schrödinger (quien acuñó el término 'Verschränkung' / Entrelazamiento en respuesta a EPR), "
                   'Niels Bohr, David Bohm',
  'image_url': 'assets/milestones/1935.jpg',
  'image_caption': 'Albert Einstein en el Institute for Advanced Study de Princeton, donde formuló el argumento EPR en '
                   'mayo de 1935.',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.47.777',
  'primary_label': 'Leer Artículo Original EPR en Physical Review 47, 777 (1935) ↗',
  'quote': '«Ninguna definición razonable de la realidad podría permitir que la realidad física en un sistema segundo '
           'dependa del proceso de medición llevado a cabo sobre el primer sistema, que no perturba al segundo de '
           'ninguna manera.»',
  'crisis_previa': 'Einstein aceptaba la exactitud predictiva de la mecánica cuántica, pero rechazaba que la '
                   "naturaleza fuera intrínsecamente aleatoria o no local ('acción fantasmal a distancia' / *spukhafte "
                   'Fernwirkung*), buscando demostrar que la función de onda $\\Psi$ era una descripción estadística '
                   "incompleta a la que le faltaban 'variables ocultas locales'.",
  'summary': 'El artículo más citado y fecundo sobre los fundamentos de la realidad física. Einstein, Podolsky y Rosen '
             'consideran un par de partículas que han interactuado y se separan a distancias arbitrariamente grandes '
             'en un estado conjunto cuya función de onda no puede factorizarse ($|\\Psi_{AB}\\rangle \\neq '
             '|\\psi_A\\rangle \\otimes |\\psi_B\\rangle$). Demuestran que medir la posición (o el momento) de la '
             'partícula $A$ colapsa instantáneamente el estado de la partícula distante $B$, planteando una disyuntiva '
             'histórica: o bien existe **no-localidad cuántica** (no-separabilidad del estado), o bien la mecánica '
             'cuántica es incompleta.',
  'experimento_clave': 'Reformulación de espín singlete de David Bohm (1951): $|\\Psi^-\\rangle = '
                       '\\frac{1}{\\sqrt{2}}(|\\uparrow_A \\downarrow_B\\rangle - |\\downarrow_A '
                       '\\uparrow_B\\rangle)$, donde la correlación cuántica de espines $E(\\mathbf{a},\\mathbf{b}) = '
                       '-\\mathbf{a}\\cdot\\mathbf{b} = -\\cos\\theta_{ab}$ desafía toda explicación clásica.',
  'equation': '|\\Psi_{AB}\\rangle = \\frac{1}{\\sqrt{2}}\\Big(|\\uparrow\\rangle_A \\otimes |\\downarrow\\rangle_B - '
              '|\\downarrow\\rangle_A \\otimes |\\uparrow\\rangle_B\\Big) \\neq |\\psi\\rangle_A \\otimes '
              '|\\phi\\rangle_B',
  'equation_secondary': '\\hat{\\rho}_A = \\operatorname{Tr}_B\\big(|\\Psi_{AB}\\rangle\\langle\\Psi_{AB}|\\big) = '
                        '\\frac{1}{2}\\mathbf{I}_2, \\qquad S_{\\text{vN}}(\\hat{\\rho}_A) = '
                        '-\\operatorname{Tr}(\\hat{\\rho}_A \\ln \\hat{\\rho}_A) = \\ln 2',
  'eq_terms': ['|Ψ_AB⟩: Estado puro máximamente entrelazado de Bell-EPR en el espacio producto tensorial H_A ⊗ H_B',
               'ρ̂_A = Tr_B(|Ψ⟩⟨Ψ|): Matriz densidad reducida local completamente mixta a pesar de que el estado '
               'global es puro',
               'S_vN(ρ̂_A): Entropía de entrelazamiento de von Neumann que mide la información cuántica no local '
               'compartida'],
  'eq_notes': 'Lo que Einstein concibió como una reducción al absurdo contra la mecánica cuántica terminó descubriendo '
              'su recurso físico más poderoso: el Entrelazamiento Cuántico.',
  'legacy': 'Piedra angular de la computación cuántica, la teleportación cuántica, la criptografía cuántica inmune a '
            'espionaje (QKD) y la correspondencia moderna entre entrelazamiento y geometría del espaciotiempo ($ER = '
            'EPR$).',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Coherencia & Correlaciones No Locales) →',
                     'reason': 'La entropía de información mutua y la coherencia de red estudiadas en la División 3 '
                               'son el análogo estadístico de la estructura de correlaciones EPR.'},
  'sort_year': 1935.0},
 {'id': '1937',
  'sort_year': 1937,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1937 · Lev Landau',
  'year': '1937',
  'author': 'Lev Davidovich Landau (con Pyotr Kapitsa & Vitaly Ginzburg)',
  'work': 'Zur Theorie der Phasenumwandlungen (1937), Theory of the Superfluidity of Helium II (1941) & '
          'Ginzburg-Landau Theory (1950)',
  'category': 'TRANSICIONES DE FASE, RUPTURA DE SIMETRÍA, SUPERFLUIDEZ & CUASIPARTÍCULAS',
  'institution': 'Instituto de Problemas Físicos de la Academia de Ciencias, Moscú · URSS',
  'collaborators': 'Pyotr Kapitsa (descubridor experimental de la superfluidez, 1937), Evgeny Lifshitz (*Curso de '
                   'Física Teórica*), Vitaly Ginzburg, Alexei Abrikosov',
  'wiki_title': 'Lev_Landau',
  'image_url': 'assets/milestones/1937.jpg',
  'image_caption': 'Lev Davidovich Landau (1908–1968, Premio Nobel 1962), fundador de la teoría moderna de la materia '
                   'condensada, las transiciones de fase y los líquidos cuánticos.',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.60.356',
  'primary_label': "Leer 'The Theory of Superfluidity of Helium II' de L. D. Landau en Physical Review 60, 356 (1941) "
                   '↗',
  'quote': '«Los cosmólogos a menudo se equivocan, pero nunca dudan.» — Aforismo célebre de Lev Landau.',
  'crisis_previa': 'La física carecía de un marco unificado para entender por qué sistemas tan dispares como un imán '
                   'ferromagnético en su punto de Curie, una aleación binaria, un cristal líquido o el Helio-4 líquido '
                   'enfriado por debajo del punto $\\lambda$ ($2.17\\text{ K}$, donde fluye por capilares sin '
                   'viscosidad alguna: **superfluidez**) cambian abruptamente sus propiedades macroscópicas.',
  'summary': 'El paradigma universal del **Parámetro de Orden y la Ruptura Espontánea de Simetría** y el concepto de '
             '**Cuasipartículas** (fonones y rotones). En 1937, Landau demuestra que toda transición de fase continua '
             '(de segundo orden) corresponde a la ruptura de una simetría del sistema caracterizada por un **parámetro '
             'de orden** $\\psi$ cuyo funcional de energía libre $F[\\psi]$ se expande analíticamente en potencias '
             'invariantes por simetría. En 1941 explica la superfluidez del Helio-4 mediante el espectro de '
             'excitaciones elementales colectivas (fonones acústicos $\\varepsilon = c_s p$ y rotones), y en 1950 '
             'formula con Vitaly Ginzburg la teoría de campo efectiva de la superconductividad.',
  'experimento_clave': 'Experimentos de Pyotr Kapitsa (1937) del flujo sin fricción del Helio II y el efecto fuente '
                       'termomecánico, la medición del espectro de fonones-rotones mediante dispersión inelástica de '
                       'neutrones y la red de vórtices cuantizados de Abrikosov.',
  'equation': '\\mathcal{F}[\\psi] = \\mathcal{F}_0 + \\int d^3r \\left[ \\frac{\\hbar^2}{2m^*}|\\nabla\\psi|^2 + '
              '\\alpha(T - T_c)|\\psi|^2 + \\frac{\\beta}{2}|\\psi|^4 \\right], \\qquad |\\psi_0| = \\begin{cases} 0 & '
              '(T > T_c) \\\\ \\sqrt{\\frac{\\alpha(T_c - T)}{\\beta}} & (T < T_c) \\end{cases}',
  'equation_secondary': 'v_{\\text{crit}}^{\\text{Landau}} = \\min_{p}\\left(\\frac{\\varepsilon(p)}{p}\\right) > 0, '
                        '\\qquad \\varepsilon_{\\text{fonón}}(p) = c_s p',
  'eq_terms': ['ψ(r): Parámetro de orden complejo macroscópico que cuantifica la simetría rota de la fase ordenada',
               'F[ψ]: Funcional de energía libre de Ginzburg-Landau (cuyo potencial para T < T_c inspiró directamente '
               'el potencial de Higgs)',
               'v_crit = min(ε(p)/p) > 0: Criterio de superfluidez de Landau (imposibilidad energética de disipar '
               'fonones por debajo de v_crit)'],
  'eq_notes': 'El funcional de Ginzburg-Landau de 1950 con campo magnético acoplado |(∇ - ie*A)ψ|² contenía ya '
              'exactamente el mecanismo de masa de Anderson-Higgs 14 años antes de su aplicación a partículas '
              'elementales.',
  'legacy': 'Piedra angular de toda la física de la materia condensada, la teoría de líquidos de Fermi, la física de '
            'plasmas (amortiguamiento de Landau), las transiciones de fase cosmológicas y el famoso *Curso de Física '
            'Teórica* en 10 volúmenes de Landau y Lifshitz.',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 y 3 · Fonones Acústicos & Energía Libre Variacional →',
                     'reason': 'Tanto la cuantización de ondas elásticas como fonones (División 2) como la '
                               'minimización de funcionales de energía libre con ruptura de simetría (División 3) '
                               'provienen directamente de Lev Landau.'}},
 {'id': '1940',
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1940 · Wheeler',
  'year': '1940',
  'author': 'John Archibald Wheeler & Ernst C. G. Stückelberg',
  'work': 'The One-Electron Universe Hypothesis & Retrograde Worldlines',
  'category': 'TOPOLOGÍA ESPACIOTEMPORAL, LÍNEAS DE MUNDO & POSITRONES RETRÓGRADOS',
  'institution': 'Universidad de Princeton · Nueva Jersey, EE. UU. & Universidad de Ginebra · Suiza',
  'collaborators': 'Richard P. Feynman (entonces estudiante doctoral de Wheeler en Princeton)',
  'image_url': 'assets/milestones/1940.jpg',
  'image_caption': 'John Archibald Wheeler (1911–2008), maestro de Feynman y Kip Thorne, acuñador de los términos '
                   "'agujero negro', 'agujero de gusano' y 'espuma cuántica'.",
  'primary_url': 'https://www.nobelprize.org/prizes/physics/1965/feynman/lecture/',
  'primary_label': 'Ver Feynman Nobel Lecture (1965): Relato Histórico de la Llamada de Wheeler ↗',
  'quote': '«Recibí una llamada telefónica de mi profesor Wheeler en la escuela de posgrado de Princeton en la que '
           "dijo: '¡Feynman, ya sé por qué todos los electrones tienen la misma carga y la misma masa! ¡Porque todos "
           "son el mismo electrón!'» — Richard Feynman.",
  'crisis_previa': 'En física clásica, dos cuerpos jamás tienen exactamente la misma masa hasta el infinito decimal. '
                   '¿Por qué cada electrón del cosmos observable —ya provenga de una estrella lejana o de una '
                   'desintegración beta en un laboratorio— tiene rigurosamente la misma masa $m_e$ y carga $-e$, y '
                   'cómo interpretar geométricamente la creación y aniquilación de pares $e^- e^+$?',
  'summary': 'En una célebre llamada telefónica nocturna en la primavera de 1940, Wheeler propone a su doctorando '
             'Richard Feynman una hipótesis geométrica deslumbrante: en todo el universo existe **un único electrón** '
             'cuya línea de mundo $x^\\mu(\\tau)$ teje un colosal nudo continuo adelante y atrás en el tiempo de '
             'Minkowski. Al intersecar el plano del presente (hipersuperficie espacial de Cauchy $\\Sigma_t$), los '
             'tramos con $dt/d\\tau > 0$ aparecen como millones de electrones $e^-$, y los tramos que regresan hacia '
             'el pasado ($dt/d\\tau < 0$) se observan exactamente como **positrones** $e^+$.',
  'experimento_clave': "Objeción inmediata de Feynman en la misma llamada ('Pero profesor Wheeler, ¡entonces debería "
                       "haber tantos positrones como electrones en el universo!') y rescate de la segunda mitad de la "
                       'idea: la reinterpretación de Stückelberg-Feynman del positrón como un electrón que viaja hacia '
                       'atrás en el tiempo.',
  'equation': '\\Sigma_t \\cap \\mathcal{W} = \\{e^-_1, e^-_2, \\dots, e^+_1, e^+_2, \\dots\\}, \\qquad '
              'q_{\\text{eff}} = q \\cdot \\operatorname{sgn}\\left(\\frac{dt}{d\\tau}\\right)',
  'equation_secondary': 'j^\\mu(x) = q \\int_{-\\infty}^{\\infty} d\\tau \\, '
                        '\\frac{dx^\\mu(\\tau)}{d\\tau}\\,\\delta^{(4)}\\!\\big(x - x(\\tau)\\big) \\implies '
                        '\\partial_\\mu j^\\mu(x) = 0',
  'eq_terms': ['W = {x^μ(τ)}: Línea de mundo diferenciable cerrada única en el espaciotiempo de Minkowski M⁴',
               'Σ_t: Hipersuperficie espacial de simultaneidad de Cauchy a tiempo coordenado constante t',
               'dt/dτ < 0: Tramo retrógrado en tiempo propio cuya carga efectiva observada se invierte a +e '
               '(positrón)'],
  'eq_notes': 'En los vértices donde la curva gira de dt/dτ > 0 a dt/dτ < 0 ocurre la aniquilación e⁻ + e⁺ → 2γ; donde '
              'gira de dt/dτ < 0 a dt/dτ > 0 ocurre la creación del par.',
  'legacy': 'Aunque la igualdad global $N(e^-) = N(e^+)$ obligó a reemplazar la hebra única por el campo cuántico '
            '$\\hat{\\psi}(x)$, la interpretación de positrones retrógrados de Wheeler dio a Feynman la llave maestra '
            'para construir los diagramas de Feynman y la QED.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 1: Simulador de Wheeler en Vivo) →',
                     'reason': 'El Capítulo 1 de la División 4 es nuestra monografía dedicada al Universo de un Solo '
                               'Electrón con el simulador interactivo de corte de Cauchy.'},
  'sort_year': 1940.0},
 {'id': '1947',
  'sort_year': 1947,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1947 · Bardeen (Transistor & BCS)',
  'year': '1947',
  'author': 'John Bardeen (con Brattain & Shockley en 1947, y Cooper & Schrieffer en 1957)',
  'work': 'The Point-Contact Transistor (1947) & Theory of Superconductivity (BCS, 1957)',
  'category': 'FÍSICA DE SEMICONDUCTORES, EL TRANSISTOR & TEORÍA MICROSCÓPICA BCS DE LA SUPERCONDUCTIVIDAD',
  'institution': 'Bell Telephone Laboratories, Murray Hill & Universidad de Illinois en Urbana-Champaign',
  'collaborators': 'Walter H. Brattain, William B. Shockley (Nobel 1956); Leon N. Cooper, J. Robert Schrieffer (Nobel '
                   '1972)',
  'wiki_title': 'John_Bardeen',
  'image_url': 'assets/milestones/1947.jpg',
  'image_caption': 'John Bardeen (1908–1991), la única persona en la historia laureada con dos Premios Nobel de Física '
                   '(1956 por el transistor y 1972 por la superconductividad BCS).',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.108.1175',
  'primary_label': "Leer 'Theory of Superconductivity' (BCS) en Physical Review 108, 1175 (1957) ↗",
  'quote': '«La ciencia es un esfuerzo colaborativo. El resultado combinado del trabajo de varias personas suele ser '
           'mucho más que la simple suma de lo que cada una podría aportar por separado.» — John Bardeen.',
  'crisis_previa': 'Por un lado, la electrónica de tubos de vacío era frágil, lenta y consumía kilovatios de calor; '
                   'por otro, desde que Heike Kamerlingh Onnes descubrió la superconductividad en 1911 (resistencia '
                   'eléctrica exactamente cero $R=0$ y expulsión del flujo magnético o efecto Meissner), los mayores '
                   'genios teóricos (Einstein, Bohr, Heisenberg, Feynman, Landau) habían fracasado durante 46 años al '
                   'intentar explicarla desde la mecánica cuántica microscópica.',
  'summary': 'Dos de los mayores triunfos de la física cuántica del estado sólido logrados por el mismo físico: 1) En '
             'diciembre de 1947, Bardeen y Brattain comprensionan los estados superficiales cuánticos de bandas en un '
             'cristal de germanio y construyen el primer **Transistor** amplificador de estado sólido, iniciando la '
             'Era Digital; 2) En 1957, Bardeen, Cooper y Schrieffer resuelven el enigma de la superconductividad '
             '(**Teoría BCS**): a bajas temperaturas, el intercambio virtual de **fonones** de la red cristalina '
             'genera una atracción efectiva entre electrones de espín y momento opuestos ($\\mathbf{k}\\uparrow, '
             '-\\mathbf{k}\\downarrow$), ligándolos en **Pares de Cooper** bosónicos que se condensan en un único '
             'estado cuántico macroscópico coherente con una brecha energética $\\Delta$.',
  'experimento_clave': 'Primer transistor de contacto puntual en germanio (23 de diciembre de 1947 en Bell Labs) y la '
                       'confirmación del efecto isotópico ($T_c \\propto M^{-1/2}$, probando el papel de los fonones), '
                       'la brecha energética $\\Delta(0) = 1.764\\,k_B T_c$ y el efecto túnel Josephson de pares de '
                       'Cooper.',
  'equation': 'k_B T_c = 1.13\\,\\hbar\\omega_D \\exp\\!\\left(-\\frac{1}{N(E_F) V_{\\text{fonón}}}\\right), \\qquad '
              '\\Delta(0) = 1.764\\,k_B T_c, \\qquad E_{\\mathbf{k}} = \\sqrt{\\xi_{\\mathbf{k}}^2 + |\\Delta|^2}',
  'equation_secondary': '|\\Psi_{\\text{BCS}}\\rangle = \\prod_{\\mathbf{k}}\\Big(u_{\\mathbf{k}} + '
                        'v_{\\mathbf{k}}\\,\\hat{c}_{\\mathbf{k}\\uparrow}^\\dagger '
                        '\\hat{c}_{-\\mathbf{k}\\downarrow}^\\dagger\\Big)|0\\rangle, \\qquad \\Phi_0 = \\frac{h}{2e} '
                        '\\approx 2.0678 \\times 10^{-15}\\text{ Wb}',
  'eq_terms': ['ω_D, V_fonón: Frecuencia de Debye de los fonones de la red cristalina y potencial atractivo '
               'electrón-fonón',
               'Δ(0): Brecha de energía superconductora (energy gap) que protege al condensado de toda dispersión '
               'resistiva',
               'Φ_0 = h / (2e): Cuanto elemental de flujo magnético cuya carga 2e confirma directamente los pares de '
               'Cooper'],
  'eq_notes': 'La dependencia no perturbativa exp(-1 / N(0)V) de la fórmula BCS explica por qué todos los cálculos '
              'perturbativos ordinarios de Feynman habían fracasado: la función tiene una singularidad esencial en V = '
              '0.',
  'legacy': 'El transistor es el ladrillo fundamental de todos los microprocesadores, ordenadores, teléfonos e '
            'inteligencia artificial del planeta; la teoría BCS fundamenta los imanes superconductores del LHC, la '
            'resonancia magnética (MRI), los SQUIDs, los qubits superconductores y la ruptura quiral en física de '
            'partículas (Nambu).',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Acoplamiento con Fonones de Red) →',
                     'reason': 'La propagación y acoplamiento de fonones acústicos en redes sólidas que media los '
                               'pares de Cooper en BCS es la contraparte cuántica de la dinámica fonónica estudiada en '
                               'la División 2.'}},
 {'id': '1948',
  'sort_year': 1948,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1948 · Shannon',
  'year': '1948',
  'author': 'Claude Elwood Shannon',
  'work': 'A Mathematical Theory of Communication (Bell System Technical Journal)',
  'category': 'TEORÍA DE LA INFORMACIÓN, ENTROPÍA DE SHANNON (BITS) & CAPACIDAD DE CANAL',
  'institution': 'Bell Telephone Laboratories & MIT · Estados Unidos',
  'collaborators': "John von Neumann (quien le sugirió llamar 'Entropía' a su función H), Norbert Wiener, Alan Turing, "
                   'Rolf Landauer',
  'wiki_title': 'Claude_Shannon',
  'image_url': 'assets/milestones/1948.jpg',
  'image_caption': 'Claude Elwood Shannon (1916–2001), padre de la teoría matemática de la información y la '
                   'arquitectura lógica de circuitos digitales.',
  'primary_url': 'https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf',
  'primary_label': "Descargar 'A Mathematical Theory of Communication' de Claude Shannon (1948) ↗",
  'quote': "«Mi mayor preocupación era cómo llamarla. Pensé en llamarla 'información', pero la palabra estaba "
           "demasiado gastada. Entonces John von Neumann me dijo: 'Deberías llamarla Entropía, por dos razones: "
           'primero, tu función de incertidumbre ya se usa en mecánica estadística con ese nombre; y segundo, ¡nadie '
           "sabe realmente qué es la entropía, así que en un debate siempre tendrás la ventaja!'»",
  'crisis_previa': "Antes de 1948, la 'información' se consideraba una noción semántica subjetiva carente de "
                   'definición matemática precisa, y se creía que para reducir la probabilidad de error de transmisión '
                   'en un canal con ruido a cero había que reducir la velocidad de transmisión a cero.',
  'summary': 'La Carta Magna de la Era de la Información y su unificación profunda con la física estadística. Claude '
             'Shannon demuestra que la información es una magnitud física medible en unidades binarias (**bits**). '
             'Deduce que la única función continua y aditiva que mide la incertidumbre o sorpresa media de una fuente '
             'estocástica es la **Entropía de Shannon** $H(X) = -\\sum p_i \\log_2 p_i$ (isomorfa a la entropía de '
             'Boltzmann-Gibbs), y demuestra su segundo teorema fundamental: todo canal ruidoso posee una **Capacidad '
             'máxima** $C = B \\log_2(1 + S/N)$ por debajo de la cual es posible transmitir información con una '
             'probabilidad de error arbitrariamente cercana a cero mediante códigos correctores.',
  'experimento_clave': 'Teorema de muestreo de Nyquist-Shannon ($f_s > 2 f_{\\text{máx}}$), codificación óptima de '
                       'fuente (Huffman/Shannon-Fano) y el principio físico de Rolf Landauer (1961): borrar $1\\text{ '
                       'bit}$ de información lógica disipa inevitablemente al menos $k_B T \\ln 2$ julios de calor '
                       'termodinámico.',
  'equation': 'H(X) = -\\sum_{i} p(x_i) \\log_2 p(x_i) \\ \\ [\\text{bits}], \\qquad I(X; Y) = H(X) + H(Y) - H(X, Y) = '
              'D_{\\text{KL}}\\big(p(x,y)\\,\\|\\,p(x)p(y)\\big)',
  'equation_secondary': 'C = B \\log_2\\!\\left(1 + \\frac{\\text{S}}{\\text{N}}\\right) \\ \\ [\\text{bits/s}], '
                        '\\qquad \\Delta E_{\\text{Landauer}} \\ge k_B T \\ln 2 \\cdot \\Delta H_{\\text{borrada}}',
  'eq_terms': ['H(X): Entropía informacional de Shannon en bits (sorpresa media por símbolo emitido)',
               'I(X; Y): Información mutua simétrica que cuantifica la reducción de incertidumbre sobre X al observar '
               'Y',
               'C = B log₂(1 + S/N): Límite de capacidad de canal de Shannon-Hartley en función del ancho de banda B y '
               'la relación señal-ruido'],
  'eq_notes': 'El principio de Landauer y la entropía de Bekenstein-Hawking revelaron el lema moderno de John A. '
              "Wheeler ('It from Bit'): la información no es solo una abstracción matemática, sino un ingrediente "
              'físico fundamental del universo.',
  'legacy': 'Fundamentó todas las telecomunicaciones digitales, Internet, compresión de datos, aprendizaje profundo '
            '(pérdida de entropía cruzada y divergencia KL), bioinformática y teoría cuántica de la información '
            '(qubits y entropía de von Neumann).',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Entropía de Shannon & Transfer Entropy) →',
                     'reason': 'La Entropía de Shannon H(X), la divergencia de Kullback-Leibler y su extensión '
                               'direccional dinámica (Entropía de Transferencia de Schreiber) constituyen el corazón '
                               'matemático de la División 3.'}},
 {'id': '1948b',
  'sort_year': 1948.5,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1948 · Gabor (Holografía)',
  'year': '1948',
  'author': 'Dennis Gabor (con desarrollos láser de Leith & Upatnieks, 1962)',
  'work': 'A New Microscopic Principle (Nature, 1948)',
  'category': 'HOLOGRAFÍA ÓPTICA, RECONSTRUCCIÓN DE FRENTE DE ONDA & FASE NO LOCAL',
  'institution': 'British Thomson-Houston Research Lab & Imperial College London · Reino Unido',
  'collaborators': 'Emmett Leith, Juris Upatnieks, Yuri Denisyuk',
  'wiki_title': 'Dennis_Gabor',
  'image_url': 'assets/milestones/1948b.jpg',
  'image_caption': 'Dennis Gabor (1900–1979, Premio Nobel de Física 1971), inventor del método holográfico y la '
                   'codificación completa de frente de onda en fase.',
  'primary_url': 'https://www.nature.com/articles/161777a0',
  'primary_label': 'Ver Publicación Fundacional en Nature 161, 777 (1948) ↗',
  'quote': '«Lo llamo holograma (del griego holos, el todo, y gramma, mensaje) porque contiene la totalidad de la '
           'información óptica, tanto amplitud como fase.»',
  'crisis_previa': 'La fotografía convencional registraba únicamente la intensidad cuadrática media $|O|^2$ de la luz, '
                   'perdiendo irreversiblemente toda la información de fase $\\phi(\\mathbf{x})$ necesaria para '
                   'reconstruir la profundidad tridimensional del campo.',
  'summary': 'Invención de la **Holografía** y descubrimiento de la codificación espacial distribuida en fase. '
             'Buscando mejorar la resolución del microscopio electrónico, Dennis Gabor demuestra que al hacer '
             'interferir el frente de onda dispersado por un objeto tridimensional $O(\\mathbf{x}) = '
             'A(\\mathbf{x})e^{i\\phi(\\mathbf{x})}$ con un haz coherente de referencia $R(\\mathbf{x})$, la placa '
             'bidimensional registra la fase relativa en los términos cruzados $R^*O + RO^*$. Como cada punto del '
             'objeto ilumina toda la placa, **cada fragmento de la superficie 2D almacena información no local de la '
             'escena 3D completa**.',
  'experimento_clave': 'Holograma en línea de Gabor (1948) con lámpara de mercurio filtrada y su explosión '
                       'experimental tras la invención del láser con los hologramas tridimensionales fuera de eje de '
                       'Leith y Upatnieks (1962).',
  'equation': 'I(\\mathbf{x}) = |R(\\mathbf{x}) + O(\\mathbf{x})|^2 = |R|^2 + |O|^2 + R^*(\\mathbf{x})O(\\mathbf{x}) + '
              'R(\\mathbf{x})O^*(\\mathbf{x})',
  'equation_secondary': 'R(\\mathbf{x}) \\cdot I(\\mathbf{x}) = (|R|^2 + |O|^2)R + \\underbrace{|R|^2 '
                        'O(\\mathbf{x})}_{\\text{Frente 3D virtual}} + \\underbrace{R^2 '
                        'O^*(\\mathbf{x})}_{\\text{Imagen conjugada real}}',
  'eq_terms': ['I(x) = |R + O|²: Intensidad interferométrica registrada sobre la hipersuperficie bidimensional',
               'R*(x)O(x): Término cruzado que preserva intacta la fase espacial φ(x) del volumen 3D',
               '|R|² O(x): Reconstrucción íntegra del campo tridimensional al iluminar la placa con el haz de '
               'referencia'],
  'eq_notes': 'Propiedad distributiva fundamental: dividir un holograma a la mitad no recorta la mitad del objeto, '
              'sino que reconstruye el objeto entero con menor apertura angular (resolución).',
  'legacy': 'Revolucionó la interferometría óptica, la microscopía electrónica de fase, el almacenamiento óptico '
            'volumétrico y sirvió de inspiración conceptual directa para el Principio Holográfico gravitacional de los '
            'años noventa.',
  'lab_connection': {'div': 'optica',
                     'label': 'Ir a División 1 · Óptica Cuántica & Transferencia Radiativa →',
                     'reason': 'La coherencia de fase e interferencia de frentes de onda fundamentan los métodos '
                               'ópticos y espectrales de alta resolución.'}},
 {'id': '1949',
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1949 · Feynman (QED)',
  'year': '1949',
  'author': 'Richard P. Feynman, Julian Schwinger & Sin-Itiro Tomonaga',
  'work': 'The Theory of Positrons & Space-Time Approach to Quantum Electrodynamics',
  'category': 'ELECTRODINÁMICA CUÁNTICA (QED), INTEGRALES DE CAMINO & PROPAGADOR CAUSAL',
  'institution': 'Universidad de Cornell & Caltech · Estados Unidos',
  'collaborators': 'Freeman Dyson (quien demostró la equivalencia matemática entre Feynman, Schwinger y Tomonaga), '
                   'Hans Bethe',
  'image_url': 'assets/milestones/1949.jpg',
  'image_caption': 'Richard Phillips Feynman (1918–1988, Premio Nobel 1965), arquitecto de las integrales de camino y '
                   'los diagramas de Feynman.',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.76.749',
  'primary_label': "Descargar 'The Theory of Positrons' en Physical Review 76, 749 (1949) ↗",
  'quote': '«Lo que no puedo crear, no lo entiendo. Sepan cómo resolver cada problema que ya ha sido resuelto.» '
           '(Última inscripción en la pizarra de Feynman en Caltech, 1988).',
  'crisis_previa': 'Al intentar calcular correcciones radiativas de segundo orden en electrodinámica cuántica durante '
                   'los años 1930 (autoenergía del electrón y polarización del vacío), todas las integrales divergían '
                   'hacia el infinito ($\\infty$), mientras que el experimento de Willis Lamb (1947) midió un '
                   'desplazamiento finito minúsculo en el hidrógeno (*Lamb shift* de $1057\\text{ MHz}$).',
  'summary': 'Refundación completa de la mecánica cuántica y la teoría de campos. Feynman demuestra que una partícula '
             'cuántica explora simultáneamente **todas las trayectorias posibles** entre dos puntos espaciotemporales, '
             'pesadas por la fase exponencial de la acción clásica $\\exp(i\\mathcal{S}/\\hbar)$. Introduce el '
             '**Propagador Causal de Feynman** $S_F(p)$ con la prescripción de polos $i\\varepsilon$ (que propaga '
             'electrones hacia el futuro y positrones hacia el pasado) y codifica la serie perturbativa de la matriz '
             '$S$ mediante los **Diagramas de Feynman** renormalizados.',
  'experimento_clave': 'Cálculo y medición del desplazamiento de Lamb ($2S_{1/2} - 2P_{1/2}$) y del momento magnético '
                       'anómalo del electrón $a_e = (g-2)/2 = \\alpha/(2\\pi) - 0.328 (\\alpha/\\pi)^2 + \\dots$, '
                       'verificado experimentalmente hasta 12 cifras decimales significativas.',
  'equation': '\\mathcal{K}(b, a) = \\int_{x(t_a)=x_a}^{x(t_b)=x_b} \\mathcal{D}[x(t)] \\, '
              '\\exp\\left(\\frac{i}{\\hbar}\\mathcal{S}[x(t)]\\right), \\qquad S_F(p) = \\frac{i(\\not{p} + m)}{p^2 - '
              'm^2 + i\\varepsilon}',
  'equation_secondary': '\\mathcal{L}_{\\text{QED}} = \\bar{\\psi}(i\\gamma^\\mu D_\\mu - m)\\psi - '
                        '\\frac{1}{4}F_{\\mu\\nu}F^{\\mu\\nu}, \\qquad D_\\mu = \\partial_\\mu + ieA_\\mu, \\qquad a_e '
                        '\\approx \\frac{\\alpha}{2\\pi} \\approx 0.0011614',
  'eq_terms': ['∫ D[x(t)] e^(iS/ħ): Integral funcional de caminos de Feynman sobre todas las historias posibles',
               'S_F(p): Propagador fermiónico de Green con desplazamiento infinitesimal +iε en los polos de energía',
               'L_QED: Densidad lagrangiana invariante gauge U(1) que acopla el espinor ψ con el campo fotónico A_μ'],
  'eq_notes': 'En el límite clásico ħ → 0, la fase oscila violentamente salvo donde δS = 0 (fase estacionaria), '
              'recuperando el Principio de Mínima Acción de Lagrange-Hamilton.',
  'legacy': 'Consagró la teoría científica más precisa jamás concebida por la humanidad y estableció el lenguaje '
            'universal de diagramas, propagadores y grupo de renormalización de toda la física moderna.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 4: Simulador del Propagador S_F) →',
                     'reason': 'En el Capítulo 4 de la División 4 puedes interactuar directamente con el plano '
                               'complejo de momentos p⁰ y los contornos de Jordan del propagador S_F(p) de Feynman.'},
  'sort_year': 1949.0},
 {'id': '1954',
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1954 · Yang-Mills',
  'year': '1954',
  'author': 'Chen-Ning Yang & Robert L. Mills',
  'work': 'Conservation of Isotopic Spin and Isotopic Gauge Invariance',
  'category': 'TEORÍAS GAUGE NO ABELIANAS, FIBRADOS PRINCIPALES & INTERACCIONES NUCLEARES',
  'institution': 'Brookhaven National Laboratory & Institute for Advanced Study, Princeton · EE. UU.',
  'collaborators': "Wolfgang Pauli, Ronald Shaw, Ryoyu Utiyama, Gerard 't Hooft & Martinus Veltman "
                   '(renormalizabilidad, 1971)',
  'image_url': 'assets/milestones/1954.jpg',
  'image_caption': 'Chen-Ning Yang (nacido en 1922, Premio Nobel 1957), coautor con Robert Mills de las teorías de '
                   'campos gauge no abelianos.',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.96.191',
  'primary_label': 'Leer Artículo Fundacional de Yang & Mills en Physical Review 96, 191 (1954) ↗',
  'quote': '«La simetría dicta la interacción.» — Principio rector de Chen-Ning Yang.',
  'crisis_previa': 'El electromagnetismo (QED) se basaba en una simetría de fase local abeliana simple $U(1)$ (donde '
                   'las transformaciones conmutan). Nadie sabía cómo formular una teoría de campos fundamental para '
                   'las fuerzas nucleares fuerte y débil que unían protones y neutrones bajo rotaciones internas no '
                   'conmutativas.',
  'summary': 'Generalización maestra del principio de invarianza gauge del grupo abeliano $U(1)$ a grupos de Lie '
             'compactos **no abelianos** $SU(N)$. Yang y Mills exigen que la orientación del espín isotópico pueda '
             'elegirse independientemente en cada punto del espaciotiempo. Para preservar la covarianza de la derivada '
             '$D_\\mu$, se ven obligados a introducir un triplete de campos vectoriales de conexión $A_\\mu^a$ cuyos '
             'cuantos mediadores —a diferencia del fotón— **transportan carga gauge y autointeractúan directamente '
             'entre sí** a través del conmutador $[A_\\mu, A_\\nu]$.',
  'experimento_clave': 'Descubrimiento en colisionadores de los chorros (*jets*) de tres gluones en DESY (1979) y de '
                       'los bosones vectoriales autointeractuantes $W^\\pm$ y $Z^0$ en el CERN por Carlo Rubbia y '
                       'Simon van der Meer (1983), además del descubrimiento de Yang y Lee de la violación de paridad '
                       '(experimento de Chien-Shiung Wu, 1956).',
  'equation': 'D_\\mu = \\partial_\\mu - ig A_\\mu^a T^a, \\qquad F_{\\mu\\nu}^a = \\partial_\\mu A_\\nu^a - '
              '\\partial_\\nu A_\\mu^a + g f^{abc} A_\\mu^b A_\\nu^c',
  'equation_secondary': '\\mathcal{L}_{\\text{YM}} = -\\frac{1}{4} F_{\\mu\\nu}^a F^{a\\mu\\nu} + '
                        '\\bar{\\psi}(i\\gamma^\\mu D_\\mu - m)\\psi, \\qquad [T^a, T^b] = i f^{abc} T^c',
  'eq_terms': ['T^a: Generadores matriciales del álgebra de Lie su(N) con constantes de estructura f^(abc)',
               'g f^(abc) A_μ^b A_ν^c: Término no lineal no abeliano que genera vértices de autointeracción cúbicos y '
               'cuárticos entre bosones gauge',
               'F_μν^a: Tensor de curvatura (intensidad de campo) de la conexión sobre el fibrado principal'],
  'eq_notes': 'La geometría de Yang-Mills reveló que las fuerzas fundamentales de la naturaleza son literalmente la '
              'curvatura de conexiones en fibrados matemáticos sobre el espaciotiempo.',
  'legacy': 'Arquitectura matemática exacta de la Cromodinámica Cuántica ($SU(3)_C$ de quarks y gluones con libertad '
            'asintótica de Gross-Politzer-Wilczek) y de la unificación Electrodébil ($SU(2)_L \\times U(1)_Y$ de '
            'Glashow-Weinberg-Salam). Uno de los 7 Problemas del Milenio del Instituto Clay.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Lagrangianos Gauge & QFT) →',
                     'reason': 'La estructura gauge de la derivada covariante D_μ vista en el Capítulo 4 de la '
                               'División 4 encuentra en Yang-Mills su generalización a todas las fuerzas nucleares.'},
  'sort_year': 1954.0},
 {'id': '1956',
  'sort_year': 1956,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1956 · Chien-Shiung Wu',
  'year': '1956',
  'author': 'Chien-Shiung Wu (con Tsung-Dao Lee & Chen-Ning Yang)',
  'work': 'Question of Parity Conservation in Weak Interactions (1956) & Experimental Test of Parity Conservation in '
          'Beta Decay (1957)',
  'category': 'VIOLACIÓN DE LA SIMETRÍA DE PARIDAD (P), QUIRALIDAD DÉBIL & SIMETRÍA CPT',
  'institution': 'Universidad de Columbia, Nueva York & National Bureau of Standards (NBS), Washington · EE. UU.',
  'collaborators': 'Tsung-Dao Lee, Chen-Ning Yang, Ernest Ambler, Raymond Hayward, Dale Hoppes, Ralph Hudson',
  'wiki_title': 'Chien-Shiung_Wu',
  'image_url': 'assets/milestones/1956.jpg',
  'image_caption': "Chien-Shiung Wu (1912–1997), la 'Primera Dama de la Física', cuyo experimento de Cobalto-60 "
                   'polarizado demolió la conservación de la simetría de paridad.',
  'primary_url': 'https://journals.aps.org/pr/abstract/10.1103/PhysRev.105.1413',
  'primary_label': "Leer 'Experimental Test of Parity Conservation in Beta Decay' de C. S. Wu en Physical Review 105 "
                   '(1957) ↗',
  'quote': '«Estos son momentos de exaltación y éxtasis: vislumbrar cómo la Naturaleza viola una simetría que toda la '
           'humanidad daba por sagrada.» — Chien-Shiung Wu.',
  'crisis_previa': "El 'Enigma $\\tau - \\theta$' desconcertaba a la física de partículas: dos mesones K ($\\tau^+$ y "
                   '$\\theta^+$) tenían exactamente la misma masa y vida media, pero uno decaía en dos piones (paridad '
                   '$+1$) y el otro en tres piones (paridad $-1$). Nadie se atrevía a dudar de la **Conservación de la '
                   'Paridad** ($P$: que las leyes de la naturaleza son idénticas a su imagen reflejada en un espejo, '
                   '$\\mathbf{x} \\to -\\mathbf{x}$); Wolfgang Pauli llegó a apostar que «Dios no puede ser zurdo».',
  'summary': 'Uno de los mayores impactos conceptuales del siglo XX: **el universo distingue de forma absoluta entre '
             'la izquierda y la derecha**. En 1956, T. D. Lee y C. N. Yang advierten que la conservación de la paridad '
             'jamás se había puesto a prueba en la interacción nuclear débil y proponen medir un pseudoescalar '
             '$\\langle \\mathbf{J} \\rangle \\cdot \\mathbf{p}_e$. Chien-Shiung Wu diseña y ejecuta el experimento '
             'decisivo enfriando núcleos de **Cobalto-60** a $0.003\\text{ K}$ mediante desmagnetización adiabática '
             'para alinear sus espines nucleares $\\mathbf{J}$. Descubre que los electrones de la desintegración beta '
             'se emiten abrumadoramente en dirección opuesta al espín nuclear: la interacción débil **viola la paridad '
             'al máximo posible**, acoplándose exclusivamente a fermiones **levógiros** (zurdos, quiralidad izquierda '
             '$P_L = \\frac{1}{2}(1-\\gamma^5)$).',
  'experimento_clave': 'Polarización magnética de núcleos de $^{60}\\text{Co} \\to \\,^{60}\\text{Ni}^* + e^- + '
                       '\\bar{\\nu}_e$ en sal de nitrato de cerio y magnesio a $3\\text{ milikelvin}$ en diciembre de '
                       '1956: al invertir el campo magnético (invirtiendo la imagen especular del espín '
                       '$\\mathbf{J}$), la tasa de conteo de electrones no se invirtió simétricamente.',
  'equation': 'W(\\theta) = 1 + \\alpha_{\\text{asim}}\\,\\frac{\\langle \\mathbf{J} '
              '\\rangle}{J}\\cdot\\frac{\\mathbf{p}_e}{E_e} = 1 + \\alpha_{\\text{asim}}\\frac{v_e}{c}\\cos\\theta, '
              '\\qquad \\hat{P}\\big(\\mathbf{J}\\cdot\\mathbf{p}_e\\big)\\hat{P}^{-1} = '
              '-\\mathbf{J}\\cdot\\mathbf{p}_e',
  'equation_secondary': '\\psi_L = P_L \\psi = \\frac{1 - \\gamma^5}{2}\\psi, \\qquad J_\\mu^{\\text{débil}} = '
                        '\\bar{\\psi}\\gamma_\\mu(1 - \\gamma^5)\\psi = 2\\,\\bar{\\psi}_L \\gamma_\\mu \\psi_L',
  'eq_terms': ['J · p_e: Producto pseudoescalar entre el vector axial de espín nuclear J y el vector polar de momento '
               'p_e (cambia de signo en un espejo)',
               'P_L = (1 - γ⁵)/2: Proyector de quiralidad izquierda de Weyl-Feynman-Gell-Mann-Sudarshan (estructura V '
               '- A)',
               'α_asim ≈ -1: Asimetría angular máxima medida por C. S. Wu que demostró que todos los neutrinos son '
               'zurdos'],
  'eq_notes': 'El descubrimiento de la violación de P (y de CP por Cronin y Fitch en 1964 en kaones neutros) reveló '
              'por qué la naturaleza puede distinguir la materia de la antimateria y cumplir la segunda condición de '
              'Sájarov para nuestra existencia.',
  'legacy': 'Fijó la estructura quiral $SU(2)_L \\times U(1)_Y$ del Modelo Estándar (donde solo los dobletes levógiros '
            'sienten la fuerza débil) y condujo al descubrimiento de la violación CP y la bariogénesis cósmica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 4: Simetrías C, P, CP y Condiciones de '
                              'Sájarov) →',
                     'reason': 'La violación de las simetrías discretas C y CP descubierta a partir del experimento de '
                               'Wu es la condición clave de Sájarov que explica en el Capítulo 4 de la División 4 por '
                               'qué sobrevivió la materia frente a la antimateria.'}},
 {'id': '1964',
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1964 · Higgs',
  'year': '1964',
  'author': 'Peter Higgs, François Englert & Robert Brout',
  'work': 'Broken Symmetries and the Masses of Gauge Bosons',
  'category': 'RUPTURA ESPONTÁNEA DE SIMETRÍA, MECANISMO BEH & ORIGEN DE LA MASA',
  'institution': 'Universidad de Edimburgo · Escocia & Universidad Libre de Bruselas · Bélgica',
  'collaborators': 'Gerald Guralnik, C. R. Hagen, Tom Kibble, Philip W. Anderson, Steven Weinberg, Abdus Salam',
  'image_url': 'assets/milestones/1964.jpg',
  'image_caption': 'Peter Higgs (1929–2024) frente a la pizarra con el lagrangiano de ruptura espontánea de simetría '
                   '(Premio Nobel 2013 junto a François Englert).',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.13.508',
  'primary_label': 'Leer Publicación Original en Physical Review Letters 13, 508 (1964) ↗',
  'quote': '«Es muy agradable tener razón de vez en cuando... Es un triunfo para la capacidad humana de deducir la '
           'estructura oculta del vacío a partir de principios de simetría.» — Peter Higgs.',
  'crisis_previa': 'La invarianza gauge exacta de Yang-Mills prohibía terminantemente añadir términos de masa $m^2 '
                   'A_\\mu A^\\mu$ para los bosones mediadores (exigiendo partículas de masa cero y alcance infinito '
                   'como el fotón), mientras que la fuerza nuclear débil tenía un alcance subatómico cortísimo ($\\sim '
                   '10^{-18}\\text{ m}$) que exigía bosones mediadores enormemente masivos ($W^\\pm, Z^0$).',
  'summary': 'Resolución del enigma del origen de la masa en el universo. Brout, Englert y Higgs demuestran que las '
             'ecuaciones del lagrangiano pueden poseer una simetría gauge exacta que el **estado fundamental de '
             'vacío** rompe espontáneamente. Al introducir un campo escalar complejo $\\phi$ con un potencial en forma '
             "de 'sombrero mexicano' ($V(\\phi) = -\\mu^2 |\\phi|^2 + \\lambda |\\phi|^4$), el vacío adquiere un valor "
             'esperado no nulo $\\langle \\phi \\rangle = v/\\sqrt{2} \\approx 246\\text{ GeV}$. Los modos de '
             'Goldstone son absorbidos como polarizaciones longitudinales por los bosones gauge, dotándolos de masa '
             'sin violar la renormalizabilidad, y emerge una excitación escalar masiva: el **Bosón de Higgs**.',
  'experimento_clave': 'Descubrimiento experimental del bosón de Higgs ($m_H \\approx 125.1\\text{ GeV}/c^2$) '
                       'anunciado el 4 de julio de 2012 por las colaboraciones ATLAS y CMS en el Gran Colisionador de '
                       'Hadrones (LHC) del CERN tras analizar billones de colisiones protón-protón en los canales $H '
                       '\\to \\gamma\\gamma$ y $H \\to ZZ^* \\to 4\\ell$.',
  'equation': 'V(\\phi) = -\\mu^2 \\phi^\\dagger \\phi + \\lambda (\\phi^\\dagger \\phi)^2, \\qquad \\langle 0 | \\phi '
              '| 0 \\rangle = \\frac{v}{\\sqrt{2}} = \\sqrt{\\frac{\\mu^2}{2\\lambda}} \\approx 246\\text{ GeV}',
  'equation_secondary': "m_W = \\frac{1}{2} g v, \\qquad m_Z = \\frac{1}{2}\\sqrt{g^2 + g'^2}\\,v, \\qquad m_f = "
                        '\\frac{y_f v}{\\sqrt{2}}, \\qquad m_H = \\sqrt{2\\lambda}\\,v \\approx 125.1\\text{ GeV}',
  'eq_terms': ['V(φ): Potencial escalar cuártico con mínimo degenerado fuera del origen (ruptura espontánea de '
               'simetría)',
               'v ≈ 246 GeV: Valor esperado de vacío (VEV) del condensado de Higgs que permea todo el cosmos',
               'm_f = y_f v / √2: Masa de quarks y leptones (como el electrón) generada por su acoplamiento de Yukawa '
               'y_f con el vacío'],
  'eq_notes': 'Sin el condensado de vacío del campo de Higgs, los electrones tendrían masa cero, viajarían a la '
              'velocidad de la luz y no existirían átomos, química ni vida en el universo.',
  'legacy': 'Coronó y cerró el Modelo Estándar de la física de partículas, conectando la física de la materia '
            'condensada (superconductividad de Ginzburg-Landau-BCS) con la cosmología primordial.',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Transiciones de Fase & Atractores) →',
                     'reason': 'La bifurcación del mínimo del potencial de Higgs es el arquetipo de las transiciones '
                               'de fase de ruptura de simetría y atractores estudiados en la División 3.'},
  'sort_year': 1964.0},
 {'id': '1964b',
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1964 · Bell',
  'year': '1964',
  'author': 'John Stewart Bell (y Experimentos de Clauser, Aspect & Zeilinger)',
  'work': 'On the Einstein Podolsky Rosen Paradox',
  'category': 'TEOREMA DE BELL, NO-LOCALIDAD EXPERIMENTAL & TECNOLOGÍAS CUÁNTICAS',
  'institution': 'CERN, Ginebra · Suiza (en estancia en la Universidad de Wisconsin y SLAC)',
  'collaborators': 'John F. Clauser (1972), Alain Aspect (1982), Anton Zeilinger (1998) — Premios Nobel de Física 2022',
  'image_url': 'assets/milestones/1964b.jpg',
  'image_caption': 'John Stewart Bell (1928–1990) en el CERN frente a una pizarra con la derivación de su histórica '
                   'desigualdad.',
  'primary_url': 'https://journals.aps.org/ppf/abstract/10.1103/PhysicsPhysiqueFizika.1.195',
  'primary_label': "Leer 'On the Einstein Podolsky Rosen Paradox' en Physics 1, 195 (1964) ↗",
  'quote': '«En una teoría en la que se añaden parámetros a la mecánica cuántica para determinar los resultados de '
           'mediciones individuales sin cambiar las predicciones estadísticas, debe existir un mecanismo por el cual '
           'la disposición de un aparato de medición influya en la lectura de otro instrumento, por muy remoto que '
           'sea.»',
  'crisis_previa': 'Durante casi 30 años desde el artículo EPR de 1935, la disputa entre el realismo local de Einstein '
                   "('variables ocultas locales' $\\lambda$) y el entrelazamiento no local de Bohr se consideraba una "
                   'cuestión puramente metafísica o filosófica imposible de decidir mediante un experimento de '
                   'laboratorio.',
  'summary': 'La transformación de la metafísica experimental en ciencia exacta. John Bell demuestra matemáticamente '
             'que **cualquier teoría física que obedezca simultáneamente el Realismo y la Localidad relativista** '
             '($A(\\mathbf{a},\\lambda) = \\pm 1$, $B(\\mathbf{b},\\lambda) = \\pm 1$ con distribución de probabilidad '
             '$\\rho(\\lambda)$) debe satisfacer necesariamente una cota algebraica lineal en sus correlaciones '
             'cruzadas ($|S_{\\text{CHSH}}| \\le 2$). En cambio, el estado singlete entrelazado de la mecánica '
             'cuántica predice $|S_{\\text{QM}}| = 2\\sqrt{2} \\approx 2.828 > 2$, violando la desigualdad.',
  'experimento_clave': 'Cascadas de fotones entrelazados en calcio de John Clauser (1972) y el experimento decisivo de '
                       'Alain Aspect en Orsay (1982) con conmutadores acústico-ópticos ultrarrápidos que cambiaban la '
                       'orientación de los polarizadores mientras los fotones estaban en vuelo (separación '
                       'espaciotemporal tipo espacio), violando la desigualdad de Bell por más de 40 desviaciones '
                       'estándar.',
  'equation': "|S_{\\text{CHSH}}| = \\big|E(\\mathbf{a}, \\mathbf{b}) - E(\\mathbf{a}, \\mathbf{b}') + E(\\mathbf{a}', "
              "\\mathbf{b}) + E(\\mathbf{a}', \\mathbf{b}')\\big| \\le 2 \\quad (\\text{Realismo Local})",
  'equation_secondary': 'E_{\\text{QM}}(\\mathbf{a}, \\mathbf{b}) = -\\mathbf{a}\\cdot\\mathbf{b} = -\\cos\\theta_{ab} '
                        '\\implies |S_{\\text{QM}}^{\\text{máx}}| = 2\\sqrt{2} \\approx 2.8284 > 2',
  'eq_terms': ['E(a,b) = ⟨A(a) B(b)⟩: Función de correlación estadística de espín o polarización entre observadores '
               'distantes',
               'S_CHSH ≤ 2: Cota superior infranqueable de Clauser-Horne-Shimony-Holt para cualquier teoría de '
               'variables ocultas locales',
               '2√2 (Cota de Tsirelson): Violación cuántica máxima alcanzada con ángulos relativos de 22.5° / 45°'],
  'eq_notes': 'Los experimentos de Bell libres de lagunas (loophole-free tests de 2015 y Premio Nobel 2022) probaron '
              'que la naturaleza viola el realismo local: el universo está entrelazado no localmente.',
  'legacy': 'Inauguró la Segunda Revolución Cuántica: redes cuánticas seguras basadas en tests de Bell independientes '
            'del dispositivo, generadores cuánticos de números aleatorios certificados y supremacía cuántica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (No-Localidad & Causalidad) →',
                     'reason': 'La estructura causal del espaciotiempo de Minkowski y las correlaciones cuánticas '
                               'analizadas por Bell conectan directamente con los capítulos de Wheeler y Feynman en la '
                               'División 4.'},
  'sort_year': 1964.1},
 {'id': '1964c',
  'sort_year': 1964.2,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1964 · Gell-Mann (Quarks)',
  'year': '1964',
  'author': 'Murray Gell-Mann & George Zweig',
  'work': 'A Schematic Model of Baryons and Mesons (Physics Letters, 1964)',
  'category': 'MODELO DE QUARKS, VÍA ÓCTUPLE SU(3) & ESTRUCTURA SUBNUCLEAR',
  'institution': 'California Institute of Technology (Caltech) & CERN, Ginebra',
  'collaborators': "Yuval Ne'eman, Richard Feynman, Harald Fritzsch, Jerome Friedman, Henry Kendall & Richard Taylor "
                   '(dispersión profunda en SLAC, 1968)',
  'wiki_title': 'Murray_Gell-Mann',
  'image_url': 'assets/milestones/1964c.jpg',
  'image_caption': "Murray Gell-Mann (1929–2019, Premio Nobel 1969), creador de la clasificación SU(3) ('la Vía "
                   "Óctuple') y descubridor teórico de los Quarks.",
  'primary_url': 'https://www.sciencedirect.com/science/article/pii/S0031916364920013',
  'primary_label': "Consultar 'A Schematic Model of Baryons and Mesons' de M. Gell-Mann en Physics Letters 8 (1964) ↗",
  'quote': '«Tres quarks para Muster Mark!» — Frase del *Finnegans Wake* de James Joyce de la que Murray Gell-Mann '
           "tomó el nombre 'Quark' para los tres constituyentes fundamentales del protón y el neutrón.",
  'crisis_previa': 'Durante los años 1950 y 1960, los aceleradores de partículas y cámaras de burbujas descubrieron '
                   'más de cien hadrones distintos (piones, kaones, hiperones $\\Lambda, \\Sigma, \\Xi, \\Delta$): un '
                   "caótico 'zoológico de partículas' que hacía dudar de que el protón y el neutrón fueran realmente "
                   'partículas elementales.',
  'summary': 'El descubrimiento del nivel más profundo de la estructura de la materia nuclear. Tras clasificar los '
             'hadrones en octetes y decupletes de simetría de sabor $SU(3)$ (**La Vía Óctuple**, 1961), Murray '
             'Gell-Mann y George Zweig proponen independientemente en 1964 que ningún hadrón es elemental: todos los '
             'bariones ($qqq$, como el protón $uud$ y el neutrón $udd$) y mesones ($q\\bar{q}$) son estados ligados de '
             'partículas fermiónicas más fundamentales de espín $1/2$ y **cargas eléctricas fraccionarias** '
             '($+2/3\\,e$ y $-1/3\\,e$) a las que Gell-Mann bautiza como **Quarks** (*up, down, strange*, completados '
             'luego con *charm, bottom, top*).',
  'experimento_clave': 'Predicción teórica de Gell-Mann en 1962 del barión $\\Omega^-$ ($sss$, carga $-1$, extrañeza '
                       '$-3$, masa $1672\\text{ MeV}$), descubierto exactamente con esas propiedades en Brookhaven en '
                       '1964, seguido en 1968 por los experimentos de dispersión inelástica profunda electrón-protón '
                       "en SLAC (Friedman, Kendall, Taylor — el 'Rutherford de los quarks').",
  'equation': '|p\\rangle = |uud\\rangle \\ \\left(Q = \\frac{2}{3} + \\frac{2}{3} - \\frac{1}{3} = +1e\\right), '
              '\\qquad |n\\rangle = |udd\\rangle \\ \\left(Q = \\frac{2}{3} - \\frac{1}{3} - \\frac{1}{3} = 0\\right)',
  'equation_secondary': '\\mathbf{3} \\otimes \\mathbf{3} \\otimes \\mathbf{3} = \\mathbf{10}_S \\oplus '
                        '\\mathbf{8}_{M_1} \\oplus \\mathbf{8}_{M_2} \\oplus \\mathbf{1}_A, \\qquad Q = I_3 + '
                        '\\frac{Y}{2} = I_3 + \\frac{B + S}{2}',
  'eq_terms': ['u (+2/3 e), d (-1/3 e), s (-1/3 e): Triplete fundamental de quarks en la representación 3 del grupo '
               'SU(3)',
               '3 ⊗ 3 ⊗ 3 = 10 ⊕ 8 ⊕ 8 ⊕ 1: Descomposición de representaciones irreducibles que genera el octete '
               'nucleónico y el decuplete Δ-Ω⁻',
               'Q = I₃ + Y/2: Fórmula de Gell-Mann-Nishijima que vincula carga eléctrica, isoespín e hipercarga '
               '(número bariónico + extrañeza)'],
  'eq_notes': 'Para explicar cómo tres quarks idénticos (sss en la partícula Ω⁻ con espín 3/2) podían coexistir sin '
              'violar el Principio de Exclusión de Pauli, se descubrió un nuevo número cuántico exacto: la Carga de '
              'Color SU(3)_C.',
  'legacy': 'Redujo cientos de hadrones a combinaciones de 6 sabores de quarks, condujo directamente a la '
            'Cromodinámica Cuántica (QCD) y más tarde Gell-Mann cofundó el **Santa Fe Institute** para el estudio de '
            'sistemas complejos adaptativos.',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Sistemas Complejos del Santa Fe Institute) →',
                     'reason': 'Además de descubrir los quarks, Murray Gell-Mann cofundó el Santa Fe Institute de '
                               'sistemas complejos que inspira directamente la División 3.'}},
 {'id': '1965',
  'sort_year': 1965,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1965 · Penzias & Wilson (CMB)',
  'year': '1965',
  'author': 'Arno Penzias & Robert Woodrow Wilson (con Robert Dicke, Jim Peebles & George Gamow)',
  'work': 'A Measurement of Excess Antenna Temperature at 4080 Mc/s (Astrophysical Journal, 1965)',
  'category': 'FONDO CÓSMICO DE MICROONDAS (CMB), TERMOMETRÍA DEL BIG BANG & COSMOLOGÍA DE PRECISIÓN',
  'institution': 'Bell Telephone Laboratories, Crawford Hill (Holmdel) & Universidad de Princeton · Nueva Jersey, EE. '
                 'UU.',
  'collaborators': 'George Gamow, Ralph Alpher & Robert Herman (predicción teórica en 1948), Robert H. Dicke, P. J. E. '
                   'Peebles (Nobel 2019), John Mather & George Smoot (COBE, Nobel 2006)',
  'wiki_title': 'Cosmic_microwave_background',
  'image_url': 'assets/milestones/1965.jpg',
  'image_caption': 'La antena de cuerno de Bell Labs en Holmdel, Nueva Jersey, con la que Arno Penzias y Robert Wilson '
                   'descubrieron el Fondo Cósmico de Microondas (Premio Nobel 1978).',
  'primary_url': 'https://iopscience.iop.org/article/10.1086/148307',
  'primary_label': 'Leer Artículo del Descubrimiento en Astrophysical Journal 142, 419 (1965) ↗',
  'quote': '«Chicos, nos han ganado de mano.» — Robert Dicke a su equipo en la Universidad de Princeton tras colgar el '
           'teléfono con Arno Penzias, que estaba a solo 50 km de distancia.',
  'crisis_previa': 'La cosmología estaba dividida en una disputa irresoluble entre dos modelos rivales: la teoría del '
                   '**Estado Estacionario** (Hoyle, Bondi, Gold — un universo eterno sin principio donde se crea '
                   'materia continuamente) y la teoría evolutiva caliente del **Big Bang** de Lemaître y Gamow.',
  'summary': 'La fotografía térmica del nacimiento del universo. Calibrando la antena de cuerno ultrasensible de Bell '
             'Labs en Holmdel a $\\lambda = 7.35\\text{ cm}$ ($4.08\\text{ GHz}$), Penzias y Wilson encuentran un '
             'persistente ruido de fondo isótropo equivalente a una temperatura de $T \\approx 3.5\\text{ K}$ que no '
             'provenía del Sol, ni de la Vía Láctea, ni de las palomas que anidaban en la antena. Al contactar a '
             'Robert Dicke y Jim Peebles en Princeton, comprenden que han descubierto el **Fondo Cósmico de Microondas '
             '(CMB)**: los fotones primordiales emitidos $380.000$ años después del Big Bang cuando el plasma cósmico '
             'se enfrió a $3000\\text{ K}$ (época de recombinación del hidrógeno) y cuya longitud de onda se ha '
             'estirado $1100$ veces por la expansión del espacio hasta $T_0 = 2.7255\\text{ K}$.',
  'experimento_clave': 'Radiómetro de antena de cuerno de Holmdel con referencia fría de helio líquido a $4.2\\text{ '
                       'K}$ (1965), seguido por los satélites **COBE** (que midió el espectro de cuerpo negro de '
                       'Planck más perfecto de la naturaleza y las primeras anisotropías $\\Delta T / T \\sim '
                       '10^{-5}$), **WMAP** y **Planck**.',
  'equation': 'I_\\nu(\\nu, T_0) = \\frac{2h\\nu^3}{c^2}\\frac{1}{\\exp\\!\\left(\\frac{h\\nu}{k_B T_0}\\right) - 1} '
              '\\quad (T_0 = 2.72548 \\pm 0.00057\\text{ K}), \\qquad T(z) = T_0(1 + z)',
  'equation_secondary': '\\frac{\\Delta T}{T}(\\theta, \\phi) = \\sum_{\\ell=2}^{\\infty}\\sum_{m=-\\ell}^{\\ell} '
                        'a_{\\ell m} Y_{\\ell m}(\\theta, \\phi) \\sim 10^{-5}, \\qquad C_\\ell = \\frac{1}{2\\ell + '
                        '1}\\sum_{m} |a_{\\ell m}|^2',
  'eq_terms': ['T_0 = 2.7255 K: Temperatura actual del baño de fotones reliquia del Big Bang (~411 fotones CMB por '
               'cm³)',
               'T(z) = T_0(1 + z): Enfriamiento adiabático del gas de fotones con la expansión métrica (z_rec ≈ 1090 → '
               'T_rec ≈ 3000 K)',
               'C_ℓ: Espectro de potencia angular multipolar de las oscilaciones acústicas bariónicas primordiales'],
  'eq_notes': 'Las diminutas fluctuaciones cuánticas de temperatura ΔT/T ≈ 10⁻⁵ grabadas en el CMB son las semillas '
              'gravitacionales de las que nacieron todas las galaxias, estrellas y planetas del cosmos.',
  'legacy': 'Refutó definitivamente la teoría del Estado Estacionario, consagró el modelo cosmológico estándar '
            '$\\Lambda\\text{CDM}$ y permitió medir con precisión del 1% la geometría plana del universo y su '
            'composición ($68\\%$ energía oscura, $27\\%$ materia oscura, $5\\%$ materia bariónica).',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 2 y 4: Cuerpo Negro de Planck & '
                              'Bariogénesis) →',
                     'reason': 'El cociente entre bariones y fotones del CMB medido a partir del descubrimiento de '
                               'Penzias y Wilson (η_B = n_B / n_γ ≈ 6 × 10⁻¹⁰) es el dato cosmológico central del '
                               'Capítulo 4 de la División 4.'}},
 {'id': '1967',
  'sort_year': 1967,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1967 · Weinberg-Salam-Glashow',
  'year': '1967',
  'author': 'Steven Weinberg, Abdus Salam & Sheldon Lee Glashow',
  'work': 'A Model of Leptons (Weinberg, 1967), Partial-Symmetries of Weak Interactions (Glashow, 1961) & Weak and '
          'Electromagnetic Interactions (Salam, 1968)',
  'category': 'UNIFICACIÓN ELECTRODÉBIL SU(2)_L × U(1)_Y, CORRIENTES NEUTRAS & BOSONES W, Z',
  'institution': 'MIT / Universidad de Harvard · EE. UU. & Imperial College London / ICTP Trieste',
  'collaborators': "Gerard 't Hooft & Martinus Veltman (demostración de renormalizabilidad, 1971), Carlo Rubbia & "
                   'Simon van der Meer (descubrimiento experimental de W y Z en el CERN, 1983)',
  'wiki_title': 'Steven_Weinberg',
  'image_url': 'assets/milestones/1967.jpg',
  'image_caption': 'Steven Weinberg (1933–2021, Premio Nobel 1979 junto a Abdus Salam y Sheldon Glashow), artífice de '
                   'la teoría unificada electrodébil.',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.19.1264',
  'primary_label': "Leer 'A Model of Leptons' de Steven Weinberg en Physical Review Letters 19, 1264 (1967) ↗",
  'quote': '«El esfuerzo por comprender el universo es una de las muy pocas cosas que elevan la vida humana un poco '
           'por encima del nivel de la farsa y le confieren algo de la gracia de la tragedia.» — Steven Weinberg.',
  'crisis_previa': 'La teoría de cuatro fermiones de Fermi (1934) para la fuerza nuclear débil funcionaba a bajas '
                   'energías, pero a altas energías sus secciones eficaces violaban la unitariedad ($\\sigma \\propto '
                   'G_F^2 E^2 \\to \\infty$) y sus diagramas de bucle no eran renormalizables.',
  'summary': 'La mayor unificación de fuerzas fundamentales desde James Clerk Maxwell en 1865. Glashow, Weinberg y '
             'Salam demuestran que el electromagnetismo y la fuerza nuclear débil son dos facetas a baja energía de '
             'una única interacción gauge: la **Fuerza Electrodébil** basada en el grupo de simetría quiral $SU(2)_L '
             '\\times U(1)_Y$. Al incorporar el mecanismo de ruptura espontánea de simetría de Higgs, tres de los '
             'cuatro bosones gauge adquieren grandes masas ($W^+, W^-$ de $80.4\\text{ GeV}$ y un nuevo bosón neutro '
             'predicho por la teoría, el **$Z^0$** de $91.2\\text{ GeV}$), mientras que la combinación ortogonal '
             'lineal permanece exactamente sin masa: el **Fotón** ($\\gamma$).',
  'experimento_clave': 'Descubrimiento de las **Corrientes Neutras Débiles** (mediadas por el bosón $Z^0$) en la '
                       'cámara de burbujas Gargamelle del CERN en 1973, y producción y detección directa de los '
                       'bosones $W^\\pm$ y $Z^0$ en el colisionador protón-antiprotón SPS del CERN en 1983.',
  'equation': '\\begin{pmatrix} \\gamma_\\mu \\\\ Z_\\mu^0 \\end{pmatrix} = \\begin{pmatrix} \\cos\\theta_W & '
              '\\sin\\theta_W \\\\ -\\sin\\theta_W & \\cos\\theta_W \\end{pmatrix}\\begin{pmatrix} B_\\mu \\\\ '
              "W_\\mu^3 \\end{pmatrix}, \\qquad e = g\\sin\\theta_W = g'\\cos\\theta_W, \\qquad \\frac{m_W}{m_Z} = "
              '\\cos\\theta_W',
  'equation_secondary': '\\mathcal{L}_{\\text{EW}} = -\\frac{1}{4}W_{\\mu\\nu}^a W^{a\\mu\\nu} - '
                        '\\frac{1}{4}B_{\\mu\\nu}B^{\\mu\\nu} + \\bar{\\Psi}_L i\\gamma^\\mu D_\\mu \\Psi_L + '
                        '\\bar{\\psi}_R i\\gamma^\\mu D_\\mu \\psi_R + |D_\\mu \\Phi|^2 - V(\\Phi)',
  'eq_terms': ['θ_W (Ángulo de Weinberg, sin²θ_W ≈ 0.231): Ángulo de mezcla electrodébil que rota los campos gauge B_μ '
               'y W_μ³ en el fotón γ y el bosón Z⁰',
               'e = g sin θ_W: Unificación de la carga eléctrica elemental e con el acoplamiento nuclear débil g',
               'm_W / m_Z = cos θ_W: Relación de masas de Weinberg verificada con precisión de milésimas en LEP y LHC'],
  'eq_notes': 'Por encima de la escala de temperatura electrodébil (k_B T > 100 GeV, durante los primeros 10⁻¹¹ '
              'segundos del Big Bang), la simetría se restaura y los bosones W, Z y el fotón son igualmente sin masa.',
  'legacy': 'Pilar central del Modelo Estándar. El artículo de tres páginas de Weinberg de 1967 (*A Model of Leptons*) '
            'es uno de los trabajos más citados de toda la historia de la física teórica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 4: Teoría Cuántica de Campos de Weinberg) →',
                     'reason': 'La formulación de campos cuánticos y propagadores del Capítulo 4 de la División 4 '
                               "sigue el tratado canónico 'The Quantum Theory of Fields' de Steven Weinberg."}},
 {'id': '1971',
  'sort_year': 1971,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1971 · Kenneth Wilson (RG)',
  'year': '1971',
  'author': 'Kenneth Geddes Wilson (con Leo Kadanoff, Michael Fisher & Murray Gell-Mann)',
  'work': 'Renormalization Group and Critical Phenomena I & II (Physical Review B, 1971) & Confinement of Quarks '
          '(1974)',
  'category': 'GRUPO DE RENORMALIZACIÓN, UNIVERSALIDAD, FENÓMENOS CRÍTICOS & RETÍCULO (LATTICE)',
  'institution': 'Universidad de Cornell · Ithaca, Nueva York, EE. UU.',
  'collaborators': 'Leo Kadanoff (bloques de espín), Michael E. Fisher, Murray Gell-Mann & Francis Low, Alexander '
                   'Polyakov',
  'wiki_title': 'Kenneth_G._Wilson',
  'image_url': 'assets/milestones/1971.jpg',
  'image_caption': 'Kenneth G. Wilson (1936–2013, Premio Nobel 1982), creador del Grupo de Renormalización moderno y '
                   'de la teoría gauge en el retículo (Lattice QCD).',
  'primary_url': 'https://journals.aps.org/prb/abstract/10.1103/PhysRevB.4.3174',
  'primary_label': "Leer 'Renormalization Group and Critical Phenomena' de K. G. Wilson en Physical Review B 4 (1971) "
                   '↗',
  'quote': '«El grupo de renormalización no es una teoría descriptiva de un sistema particular, sino un microscopio '
           'matemático para cambiar continuamente la escala de resolución a la que observamos la naturaleza.»',
  'crisis_previa': 'Dos problemas aparentemente inconexos paralizaban la física: en materia condensada, cerca de un '
                   'punto crítico (como el agua en su punto crítico líquido-vapor o un imán en $T_c$), las '
                   'fluctuaciones ocurren en **todas las escalas de longitud simultáneamente** haciendo fallar la '
                   "teoría de campo medio de Landau; en teoría cuántica de campos, la 'renormalización' de infinitos "
                   'parecía un truco formal sospechoso para esconder nuestra ignorancia de la escala ultravioleta.',
  'summary': 'Cambio profundo en la forma de entender las leyes físicas a través de las escalas (**Teoría de Campos '
             'Efectivos**). Kenneth Wilson integra paso a paso los grados de libertad de corta longitud de onda (alta '
             'energía $\\Lambda \\to \\Lambda / b$) y demuestra que las constantes de acoplamiento de un hamiltoniano '
             'o lagrangiano $g_i(\\mu)$ **fluyen como un sistema dinámico a medida que cambia la escala de observación '
             '$\\mu$**. Cuando el flujo del **Grupo de Renormalización (RG)** converge hacia un **Punto Fijo** '
             '($\\beta(g^*) = 0$), el sistema se vuelve invariante de escala (fractal), explicando la '
             '**Universalidad**: por qué fluidos, imanes y aleaciones con microfísicas totalmente distintas tienen '
             'exactamente los mismos exponentes críticos. Además, en 1974 formula la **Teoría Gauge en el Retículo** '
             '(*Lattice QCD*) para explicar el confinamiento de los quarks.',
  'experimento_clave': 'Cálculo de los exponentes críticos no triviales ($\\nu, \\beta, \\gamma, \\eta$) mediante la '
                       'expansión en $\\epsilon = 4 - d$ dimensiones de Wilson-Fisher, verificado con precisión de '
                       'milésimas en experimentos de helio superfluido en microgravedad espacial y transiciones '
                       'magnéticas.',
  'equation': '\\mu \\frac{d g_i(\\mu)}{d\\mu} = \\beta_i\\big(g(\\mu)\\big), \\qquad \\beta_i(g^*) = 0 \\implies \\xi '
              '\\propto |T - T_c|^{-\\nu}, \\qquad G(r) \\sim \\frac{1}{r^{d - 2 + \\eta}}',
  'equation_secondary': 'Z = \\int_{|\\mathbf{k}| < \\Lambda} \\mathcal{D}\\phi \\, e^{-S_\\Lambda[\\phi]} = '
                        '\\int_{|\\mathbf{k}| < \\Lambda/b} \\mathcal{D}\\phi_{<} \\, '
                        'e^{-S_{\\text{eff}}(\\Lambda/b)[\\phi_{<}]}, \\qquad W(C) = \\left\\langle '
                        '\\operatorname{Tr}\\mathcal{P}\\exp\\!\\left(ig\\oint_C A_\\mu dx^\\mu\\right)\\right\\rangle '
                        '\\sim e^{-\\sigma_{\\text{cuerda}}\\,\\text{Área}(C)}',
  'eq_terms': ['β(g) = μ dg/dμ: Función beta del Grupo de Renormalización que gobierna cómo fluyen las constantes '
               'físicas con la escala de energía μ',
               'S_eff(Λ/b): Acción efectiva wilsoniana tras integrar las fluctuaciones cuánticas o térmicas de alta '
               'frecuencia [Λ/b, Λ]',
               'W(C) ∼ e^(-σ·Área): Ley del área del Bucle de Wilson en el retículo que demuestra el confinamiento '
               'lineal de los quarks'],
  'eq_notes': 'Gracias a Kenneth Wilson comprendimos por qué podemos hacer física a escala humana o atómica sin '
              'conocer aún la teoría completa de la gravedad cuántica a la escala de Planck: los operadores no '
              'renormalizables son suprimidos como (E / M_Planck)^n (operadores irrelevantes en el flujo RG).',
  'legacy': 'Unificó la física estadística de transiciones de fase con la teoría cuántica de campos de altas energías, '
            'hizo posible los cálculos por supercomputación de la masa del protón en Lattice QCD e inspiró las '
            'arquitecturas multiescala y redes profundas en IA.',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Invarianza de Escala & Exponente de Hurst) →',
                     'reason': 'La invarianza de escala fractal cerca de puntos fijos críticos demostrada por Kenneth '
                               'Wilson fundamenta las leyes de potencia y el exponente de Hurst H analizados en la '
                               'División 3.'}},
 {'id': '1973',
  'sort_year': 1973,
  'era_id': 'era4',
  'era_name': 'ERA IV · CAMPOS CUÁNTICOS & MODELO ESTÁNDAR',
  'short_title': '1973 · Libertad Asintótica (QCD)',
  'year': '1973',
  'author': 'David J. Gross, Frank Wilczek & H. David Politzer',
  'work': 'Ultraviolet Behavior of Non-Abelian Gauge Theories (Gross & Wilczek, 1973) & Reliable Perturbative Results '
          'for Strong Interactions? (Politzer, 1973)',
  'category': 'CROMODINÁMICA CUÁNTICA (QCD), LIBERTAD ASINTÓTICA & CONFINAMIENTO DE COLOR',
  'institution': 'Universidad de Princeton & Universidad de Harvard · Estados Unidos',
  'collaborators': "Murray Gell-Mann, Harald Fritzsch, Heinrich Leutwyler, Yoichiro Nambu, Gerard 't Hooft",
  'wiki_title': 'Frank_Wilczek',
  'image_url': 'assets/milestones/1973.jpg',
  'image_caption': 'Frank Wilczek (Premio Nobel 2004 junto a David Gross y David Politzer) por el descubrimiento de la '
                   'libertad asintótica en la interacción nuclear fuerte.',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.30.1343',
  'primary_label': "Leer 'Ultraviolet Behavior of Non-Abelian Gauge Theories' en Physical Review Letters 30, 1343 "
                   '(1973) ↗',
  'quote': '«En cromodinámica cuántica, el vacío mismo actúa como un medio paramagnético de color que antapantalla las '
           'cargas, haciendo que los quarks sean libres a cortas distancias y esclavos a largas distancias.»',
  'crisis_previa': 'Los experimentos de dispersión profunda en SLAC (1968) mostraban una paradoja desconcertante: '
                   'cuando un electrón de muy alta energía golpeaba un protón a distancias cortísimas, los quarks en '
                   'su interior se comportaban como partículas **casi completamente libres sin interacción** (el '
                   'modelo de partones de Feynman), pero nadie jamás lograba arrancar y observar un quark libre '
                   'aislado fuera del protón.',
  'summary': 'El descubrimiento que completó la teoría de la fuerza nuclear fuerte: la **Cromodinámica Cuántica '
             '(QCD)**, teoría gauge no abeliana del grupo de color $SU(3)_C$ mediada por un octete de **gluones**. En '
             'la primavera de 1973, David Gross y su estudiante Frank Wilczek en Princeton, y David Politzer en '
             'Harvard, calculan la función beta $\\beta(g_s)$ del Grupo de Renormalización para una teoría de '
             'Yang-Mills y descubren que tiene **signo negativo** ($\\beta(g_s) < 0$): a diferencia de la carga '
             'eléctrica en QED (que es apantallada por el vacío), la autointeracción entre gluones **anti-apantalla** '
             'la carga de color. Por consiguiente, a cortas distancias o altas energías ($Q^2 \\to \\infty$) la '
             'constante de acoplamiento fuerte tiende a cero (**Libertad Asintótica**), mientras que al separar dos '
             'quarks a distancias de $1\\text{ fm}$ la fuerza crece hasta confinarlos permanentemente (**Esclavitud '
             'Infrarroja**).',
  'experimento_clave': 'Evolución logarítmica medida de la constante fuerte $\\alpha_s(Q^2)$ desde la escala del tau '
                       '($\\alpha_s(m_\\tau) \\approx 0.33$) hasta la escala del bosón Z ($\\alpha_s(M_Z) \\approx '
                       '0.1179$) y el TeV en el LHC, confirmando la curva teórica de QCD en tres órdenes de magnitud '
                       'de energía.',
  'equation': '\\mu\\frac{d g_s}{d\\mu} = \\beta(g_s) = -\\left(11 - \\frac{2}{3}n_f\\right)\\frac{g_s^3}{16\\pi^2} < '
              '0 \\quad (n_f \\le 16), \\qquad \\alpha_s(Q^2) = \\frac{4\\pi}{\\left(11 - '
              '\\frac{2}{3}n_f\\right)\\ln(Q^2 / \\Lambda_{\\text{QCD}}^2)}',
  'equation_secondary': '\\mathcal{L}_{\\text{QCD}} = \\sum_{f=1}^{6}\\bar{q}_f\\big(i\\gamma^\\mu(\\partial_\\mu - '
                        'ig_s G_\\mu^a T^a) - m_f\\big)q_f - \\frac{1}{4}G_{\\mu\\nu}^a G^{a\\mu\\nu}, \\qquad '
                        'V_{q\\bar{q}}(r) \\approx -\\frac{4}{3}\\frac{\\alpha_s \\hbar c}{r} + '
                        '\\sigma_{\\text{cuerda}}\\,r',
  'eq_terms': ['-(11 - 2n_f/3) < 0: Coeficiente de un bucle de Gross-Wilczek-Politzer negativo gracias al término -11 '
               'de autointeracción de gluones',
               'α_s(Q²) → 0 cuando Q² → ∞: Libertad Asintótica que permite el cálculo perturbativo de colisiones en el '
               'LHC',
               'Λ_QCD ≈ 210 MeV: Escala dimensional emergente por transmutación dimensional que genera el ~99% de la '
               'masa del protón y de nuestro cuerpo (E = mc² de la energía del campo de gluones)'],
  'eq_notes': 'El 99% de la masa visible de nuestro cuerpo y de la Tierra no proviene del campo de Higgs, sino de la '
              'energía cinética y de campo de los gluones sin masa confinados dentro de nuestros protones y neutrones '
              'por la QCD (m_p ≈ 938 MeV vs suma de masas desnudas de 3 quarks ≈ 9 MeV).',
  'legacy': 'Consagró el Modelo Estándar $SU(3)_C \\times SU(2)_L \\times U(1)_Y$, explicó el origen de la masa '
            'bariónica del universo, el plasma de quarks-gluones primordial y abrió la búsqueda de la Gran Unificación '
            '(GUT) donde $\\alpha_1, \\alpha_2, \\alpha_3$ convergen a $\\sim 10^{16}\\text{ GeV}$.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (De la Escala del Protón en QCD a la Escala de '
                              'Planck) →',
                     'reason': 'La escala de confinamiento de la QCD (radio del protón r_p ≈ 0.84 × 10⁻¹⁵ m) abre el '
                               'recorrido de escalas del simulador cuántico-gravitacional en el Capítulo 2 de la '
                               'División 4.'}},
 {'id': '1974',
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1974 · Hawking',
  'year': '1974',
  'author': 'Stephen W. Hawking & Jacob D. Bekenstein',
  'work': 'Black Hole Explosions? (Nature, 1974) & Particle Creation by Black Holes (1975)',
  'category': 'TERMODINÁMICA DE AGUJEROS NEGROS, RADIACIÓN DE HAWKING & HOLOGRAFÍA',
  'institution': 'DAMTP, Universidad de Cambridge · Reino Unido & Universidad de Princeton',
  'collaborators': "Roger Penrose (teoremas de singularidad), Brandon Carter, James Bardeen, Gerard 't Hooft, Leonard "
                   'Susskind, Juan Maldacena',
  'image_url': 'assets/milestones/1974.jpg',
  'image_caption': 'Stephen William Hawking (1942–2018), quien unificó por primera vez en una sola ecuación la '
                   'relatividad general (G, c), la mecánica cuántica (ħ) y la termodinámica (k_B).',
  'primary_url': 'https://www.nature.com/articles/248030a0',
  'primary_label': "Consultar 'Black hole explosions?' de Stephen Hawking en Nature 248, 30 (1974) ↗",
  'quote': '«Los agujeros negros no son tan negros como los pintan. No son las prisiones eternas que alguna vez se '
           'pensó... Las cosas pueden salir de un agujero negro tanto hacia el exterior como, posiblemente, a otro '
           'universo.»',
  'crisis_previa': 'En Relatividad General clásica, nada puede escapar del horizonte de sucesos de un agujero negro '
                   '(por lo que su temperatura efectiva debía ser el cero absoluto $T=0$), lo que contradecía la '
                   'conjetura de Jacob Bekenstein (1972) de que el área del horizonte $A$ debía poseer una entropía '
                   'física real para no violar la Segunda Ley cuando cae materia caliente al agujero negro.',
  'summary': 'La primera gran síntesis entre la Relatividad General, la Teoría Cuántica de Campos y la Termodinámica. '
             'Al cuantizar campos de materia en el espaciotiempo curvo cercano al horizonte de sucesos, Hawking '
             'descubre para su asombro que las fluctuaciones cuánticas del vacío se separan por fuerzas de marea '
             'gravitatorias, haciendo que el agujero negro emita radiación térmica de cuerpo negro perfecto a la '
             '**Temperatura de Hawking** $T_H$ y posea una entropía proporcional al **área de su superficie** (y no a '
             'su volumen) medida en unidades del área de Planck $\\ell_P^2$.',
  'experimento_clave': 'Experimentos modernos de gravedad análoga con horizontes acústicos en condensados de '
                       'Bose-Einstein (Jeff Steinhauer, Technion, 2016–2019), que observaron la emisión espontánea de '
                       'fonones térmicos de Hawking entrelazados a través de un horizonte sónico.',
  'equation': 'S_{\\text{BH}} = \\frac{k_B c^3 A}{4 G \\hbar} = \\frac{k_B A}{4 \\ell_P^2}, \\qquad T_H = '
              '\\frac{\\hbar c^3}{8\\pi G M k_B} = \\frac{\\hbar \\kappa}{2\\pi k_B c}',
  'equation_secondary': 'dM c^2 = \\frac{\\kappa c^2}{8\\pi G}\\,dA + \\Omega_H\\,dJ + \\Phi_H\\,dQ \\iff dE = '
                        'T_H\\,dS_{\\text{BH}} + \\Omega_H\\,dJ + \\Phi_H\\,dQ',
  'eq_terms': ['S_BH = k_B A / (4 ℓ_P²): Entropía de Bekenstein-Hawking (1 bit de información cuántica por cada 4 '
               'áreas de Planck)',
               'T_H: Temperatura cuántica de radiación de Hawking inversamente proporcional a la masa M del agujero '
               'negro',
               'κ = c⁴ / (4GM): Gravedad superficial del horizonte de sucesos de Schwarzschild'],
  'eq_notes': 'La proporcionalidad de la entropía máxima con el área superficial A (y no con el volumen V) dio origen '
              "al Principio Holográfico ('t Hooft, Susskind) y a la correspondencia AdS/CFT de Maldacena (1997).",
  'legacy': 'Abrió el problema moderno de la paradoja de la pérdida de información en agujeros negros, el principio '
            'holográfico del universo y la termodinámica cuántica del espaciotiempo.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 2: Microagujeros Negros & Escala de Planck) '
                              '→',
                     'reason': 'La formación de horizontes a escala de Planck ℓ_P y la cuantización del área '
                               'estudiadas por Bekenstein y Hawking se simulan en el Capítulo 2 de la División 4.'},
  'sort_year': 1974.0},
 {'id': '1977',
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1977 · Prigogine',
  'year': '1977',
  'author': 'Ilya Romanovich Prigogine (con Lars Onsager, Thomas Schreiber & Karl Friston)',
  'work': 'Time, Structure, and Fluctuations & Self-Organization in Nonequilibrium Systems',
  'category': 'TERMODINÁMICA FUERA DEL EQUILIBRIO, ESTRUCTURAS DISIPATIVAS & BIOFÍSICA DE REDES',
  'institution': 'Universidad Libre de Bruselas · Bélgica & Universidad de Texas en Austin · EE. UU.',
  'collaborators': 'Théophile De Donder, Paul Glansdorff, Isabelle Stengers, Hermann Haken (Sinergética)',
  'image_url': 'assets/milestones/1977.jpg',
  'image_caption': 'Ilya Prigogine (1917–2003, Premio Nobel 1977), creador de la teoría de las estructuras disipativas '
                   'y la autoorganización lejos del equilibrio.',
  'primary_url': 'https://www.nobelprize.org/prizes/chemistry/1977/prigogine/lecture/',
  'primary_label': "Leer Nobel Lecture de Ilya Prigogine: 'Time, Structure, and Fluctuations' (1977) ↗",
  'quote': '«La materia en equilibrio es ciega; lejos del equilibrio comienza a ver... La irreversibilidad no es una '
           'mera ilusión debida a nuestra ignorancia, sino la fuente misma del orden y la coherencia en el universo.»',
  'crisis_previa': 'Existía una contradicción aparente entre la Segunda Ley de la Termodinámica de Clausius-Boltzmann '
                   '(que predice la degradación hacia el desorden térmico y la muerte entrópica en sistemas aislados) '
                   'y la evolución biológica (donde las células, plantas y ecosistemas crean y mantienen estructuras '
                   'de orden espacial y funcional extraordinariamente complejas).',
  'summary': 'Reconciliación física entre la termodinámica y la biología. Prigogine divide la variación total de '
             'entropía en dos flujos: la producción interna irreversible $d_i S \\ge 0$ y el intercambio con el '
             'entorno $d_e S$. Demuestra que los **sistemas abiertos** atravesados por flujos continuos de energía y '
             'materia pueden mantener estados estacionarios de baja entropía exportando calor disipado ($d_e S < -d_i '
             'S$), y que más allá de un umbral crítico de inestabilidad no lineal emergen espontáneamente patrones '
             'macroscópicos coherentes: las **Estructuras Disipativas**.',
  'experimento_clave': 'Celdas convectivas hexagonales de Rayleigh-Bénard, relojes químicos oscilantes de '
                       'Belousov-Zhabotinsky (ondas espirales químicas autoorganizadas) y la regulación homeostática '
                       'transpiratoria en doseles vegetales.',
  'equation': '\\frac{dS}{dt} = \\frac{d_e S}{dt} + \\frac{d_i S}{dt}, \\qquad \\sigma \\equiv \\frac{1}{V}\\frac{d_i '
              'S}{dt} = \\sum_{k} J_k X_k \\ge 0, \\qquad \\frac{d\\sigma}{dt} \\le 0',
  'equation_secondary': '\\frac{dS}{dt} < 0 \\iff -\\frac{d_e S}{dt} > \\frac{d_i S}{dt} \\ge 0, \\qquad '
                        '\\mathcal{F}_{\\text{Friston}} = D_{\\text{KL}}\\big(q(s)\\,\\|\\,p(s\\mid o)\\big) - \\ln '
                        'p(o)',
  'eq_terms': ['σ = Σ J_k X_k ≥ 0: Tasa local de producción entrópica (suma de flujos termodinámicos J_k por fuerzas '
               'generalizadas X_k)',
               'd_e S / dt < 0: Flujo de entropía negativa (neguentropía de Schrödinger) importado desde el medio '
               'ambiente',
               'dσ / dt ≤ 0: Teorema de mínima producción de entropía de Prigogine cerca del estado estacionario '
               'lineal'],
  'eq_notes': 'Los seres vivos no violan la Segunda Ley: son estructuras disipativas abiertas que pagan su orden '
              'interno acelerando la exportación de entropía radiativa y evaporativa al entorno.',
  'legacy': 'Fundó la física de sistemas complejos, la biofísica de redes metabólicas y ecológicas, la teoría de '
            'bifurcaciones dinámicas y el principio moderno de energía libre en neurociencia y biología.',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 · Campos Informacionales (Prigogine, Schreiber & Friston) →',
                     'reason': 'La División 3 implementa directamente el atractor de producción entrópica de Prigogine '
                               '(σ), la causalidad de Schreiber y la energía libre de Friston.'},
  'sort_year': 1977.0},
 {'id': '1980',
  'sort_year': 1980,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1980 · Efecto Hall Cuántico & Topología',
  'year': '1980',
  'author': 'Klaus von Klitzing (con David Thouless, F. Duncan Haldane, Michael Kosterlitz & Robert Laughlin)',
  'work': 'New Method for High-Accuracy Determination of the Fine-Structure Constant Based on Quantized Hall '
          'Resistance (1980) & Quantized Hall Conductance in a Two-Dimensional Periodic Potential (TKNN, 1982)',
  'category': 'FASES TOPOLÓGICAS DE LA MATERIA, INVARIANTE DE CHERN & METROLOGÍA CUÁNTICA EXACTA',
  'institution': 'Laboratorio de Altos Campos Magnéticos de Grenoble & Universidad de Washington',
  'collaborators': 'Klaus von Klitzing (Nobel 1985); Robert Laughlin, Horst Störmer & Daniel Tsui (Efecto Hall '
                   'Cuántico Fraccionario, Nobel 1998); David Thouless, Duncan Haldane & Michael Kosterlitz (Fases '
                   'Topológicas, Nobel 2016)',
  'wiki_title': 'Klaus_von_Klitzing',
  'image_url': 'assets/milestones/1980.jpg',
  'image_caption': 'Klaus von Klitzing (nacido en 1943, Premio Nobel 1985), descubridor de la cuantización topológica '
                   'exacta de la resistencia de Hall.',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.45.494',
  'primary_label': 'Leer Artículo Original del Efecto Hall Cuántico en Physical Review Letters 45, 494 (1980) ↗',
  'quote': '«La ecuación más importante de mi vida cabe en un sello postal: R_H = h / (i e²). No depende de la '
           'geometría, ni de las impurezas del material, sino solo de las constantes fundamentales del universo.» — '
           'Klaus von Klitzing.',
  'crisis_previa': 'Hasta 1980 se creía que todas las fases de la materia se clasificaban exclusivamente por la '
                   'ruptura de simetrías locales de Landau, y que cualquier propiedad de transporte eléctrico en un '
                   'cristal semiconductor sucio con impurezas y defectos debía depender inevitablemente de los '
                   'detalles microscópicos de la muestra.',
  'summary': 'El descubrimiento del **Orden Topológico Cuántico** en la materia condensada. La noche del 4 de febrero '
             'de 1980 en Grenoble, Klaus von Klitzing somete un gas bidimensional de electrones en un MOSFET de '
             'silicio a $1.5\\text{ K}$ y campos magnéticos de $18\\text{ Tesla}$. Descubre que la resistencia '
             'transversal de Hall presenta mesetas planas cuantizadas en submúltiplos enteros de $R_K = h/e^2 \\approx '
             '25\\,812.807\\,\\Omega$ con una exactitud de **una parte en mil millones ($10^{-9}$)**, totalmente '
             'inmune a las impurezas de la muestra, mientras la resistencia longitudinal cae a cero. En 1982, David '
             'Thouless y colaboradores (TKNN) demuestran que el entero $\\nu \\in \\mathbb{Z}$ es un **Invariante '
             'Topológico Global (Primer Número de Chern)** de la curvatura de Berry de las bandas cuánticas.',
  'experimento_clave': 'Medición de las mesetas cuánticas de Hall entero (1980) y del Efecto Hall Cuántico '
                       'Fraccionario ($\n'
                       'u = 1/3$, Tsui, Störmer y Laughlin, 1982, donde emergen cuasipartículas con carga fraccionaria '
                       '$e/3$ y estadística anyónica), que redefinieron en 2019 el Sistema Internacional de Unidades '
                       '(SI) fijando exactamente $h$ y $e$.',
  'equation': '\\sigma_{xy} = \\nu \\frac{e^2}{h}, \\qquad R_{xy} = \\frac{h}{\\nu e^2} = \\frac{R_K}{\\nu}, \\qquad '
              '\\nu = C_1 = \\frac{1}{2\\pi}\\iint_{\\text{BZ}} \\mathcal{F}_{\\text{Berry}}(\\mathbf{k})\\,d^2k \\in '
              '\\mathbb{Z}',
  'equation_secondary': '\\boldsymbol{\\mathcal{A}}(\\mathbf{k}) = i\\langle u_{\\mathbf{k}} | \\nabla_{\\mathbf{k}} | '
                        'u_{\\mathbf{k}}\\rangle, \\qquad \\mathcal{F}_{\\text{Berry}}(\\mathbf{k}) = '
                        '\\nabla_{\\mathbf{k}} \\times \\boldsymbol{\\mathcal{A}}(\\mathbf{k}), \\qquad \\alpha = '
                        '\\frac{\\mu_0 c}{2 R_K} \\approx \\frac{1}{137.035999}',
  'eq_terms': ['R_K = h / e² ≈ 25 812.80745 Ω: Constante de resistencia cuántica universal de von Klitzing',
               'ν = C₁ ∈ ℤ: Número topológico de Chern (integral de la curvatura de Berry sobre la zona de Brillouin '
               'toroidal)',
               'A(k), F_Berry(k): Conexión y curvatura geométrica de Berry del fibrado de estados cuánticos de Bloch'],
  'eq_notes': 'Un invariante topológico entero (como el número de agujeros de un toro) no puede cambiar de forma '
              'continua ante perturbaciones suaves, explicando por qué los estados quirales de borde conducen sin '
              'disipación rodeando cualquier defecto.',
  'legacy': 'Inauguró la era de los **Aislantes Topológicos**, semimetales de Weyl, fases de Majorana para computación '
            'cuántica topológica tolerante a fallos y la metrología cuántica moderna del Sistema Internacional (SI).',
  'lab_connection': {'div': 'informacional',
                     'label': 'Ir a División 3 y 5 · Topología Coherente & Invariantes Geométricos →',
                     'reason': 'La protección de flujos mediante invariantes topológicos y estructuras geométricas de '
                               'fase inspira directamente el análisis de topología coherente (División 3) y variedades '
                               'simplécticas (División 5).'}},
 {'id': '1982',
  'sort_year': 1982,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1982 · Aspect, Clauser & Zeilinger',
  'year': '1982',
  'author': 'Alain Aspect, John F. Clauser & Anton Zeilinger',
  'work': "Experimental Test of Bell's Inequalities Using Time-Varying Analyzers (Aspect, 1982) & Experimental Quantum "
          'Teleportation (Zeilinger, 1997)',
  'category': 'VIOLACIÓN EXPERIMENTAL DE BELL, TELEPORTACIÓN CUÁNTICA & SEGUNDA REVOLUCIÓN CUÁNTICA',
  'institution': "Institut d'Optique (Orsay, París), UC Berkeley & Universidad de Viena",
  'collaborators': 'Philippe Grangier, Jean Dalibard,oger Gérard, Stuart Freedman, Artur Ekert, Charles Bennett, Peter '
                   'Shor',
  'wiki_title': 'Alain_Aspect',
  'image_url': 'assets/milestones/1982.jpg',
  'image_caption': 'Alain Aspect (nacido en 1947, Premio Nobel de Física 2022 junto a John Clauser y Anton Zeilinger) '
                   'por los experimentos con fotones entrelazados y la ciencia de la información cuántica.',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.49.1804',
  'primary_label': "Leer 'Experimental Test of Bell's Inequalities Using Time-Varying Analyzers' en PRL 49, 1804 "
                   '(1982) ↗',
  'quote': '«El entrelazamiento cuántico ya no es una curiosidad filosófica para debatir entre Bohr y Einstein; es un '
           'nuevo recurso físico real de la ingeniería.» — Alain Aspect.',
  'crisis_previa': 'Aunque John Clauser y Stuart Freedman habían realizado el primer test de Bell en 1972, los '
                   'polarizadores estaban fijos estáticamente antes de que se emitieran los fotones, dejando abierta '
                   "la 'laguna de localidad' (*locality loophole*): una hipotética señal sublumínica desconocida "
                   'podría haber comunicado la orientación de un detector al otro o a la fuente.',
  'summary': 'El veredicto experimental definitivo de la naturaleza sobre el debate Einstein-Bohr y el nacimiento de '
             'las **Tecnologías Cuánticas**. En 1982 en Orsay, Alain Aspect, Jean Dalibard y Gérard Roger utilizan '
             'pares de fotones entrelazados procedentes de una cascada radiativa en átomos de calcio y colocan a '
             '$12\\text{ metros}$ de distancia **conmutadores acústico-ópticos** que cambian la dirección de los '
             'polarizadores cada $10\\text{ nanosegundos}$ (mucho menos que los $40\\text{ ns}$ que tarda la luz en '
             'viajar entre ambos detectores). La desigualdad de Bell es violada rotundamente ($S_{\\text{exp}} = 2.70 '
             '\\pm 0.05 > 2$). En 1997–2015, Anton Zeilinger extiende el control de estados entrelazados '
             'multi-partícula (estados GHZ), logra la primera **Teleportación Cuántica** experimental, el intercambio '
             'de entrelazamiento (*entanglement swapping*) y cierra todas las lagunas simultáneamente.',
  'experimento_clave': 'Experimento de Orsay con conmutadores en vuelo en separación espaciotemporal tipo espacio '
                       '($\\Delta s^2 > 0$, 1982), la teleportación cuántica de estados fotónicos en Innsbruck/Viena '
                       '(Zeilinger, 1997) y la distribución cuántica de claves por satélite a $1200\\text{ km}$ '
                       '(Micius).',
  'equation': 'S_{\\text{exp}} = 2.70 \\pm 0.05 > 2 \\quad (\\text{Violación de } 5\\sigma - 40\\sigma), \\qquad '
              '\\Delta x_{\\text{detectores}} > c\\,\\Delta t_{\\text{conmutación}} \\implies \\Delta s^2 > 0',
  'equation_secondary': '|\\psi\\rangle_1 \\otimes |\\Phi^+\\rangle_{23} = '
                        '\\frac{1}{2}\\Big[|\\Phi^+\\rangle_{12}|\\psi\\rangle_3 + '
                        '|\\Phi^-\\rangle_{12}\\sigma_z|\\psi\\rangle_3 + '
                        '|\\Psi^+\\rangle_{12}\\sigma_x|\\psi\\rangle_3 + '
                        '|\\Psi^-\\rangle_{12}(-i\\sigma_y)|\\psi\\rangle_3\\Big]',
  'eq_terms': ['Δs² = Δx² - c²Δt² > 0: Intervalo relativista tipo espacio que impide causalmente cualquier señal a '
               'velocidad ≤ c entre detectores',
               '|ψ⟩₁ ⊗ |Φ⁺⟩₂₃: Protocolo de Teleportación Cuántica que transfiere un qubit desconocido |ψ⟩ mediante '
               'una medición de Bell conjunta y 2 bits clásicos',
               'S_exp > 2: Refutación experimental definitiva de todas las teorías de variables ocultas locales'],
  'eq_notes': 'La teleportación cuántica no viola la relatividad especial (no transmite energía ni información más '
              'rápido que la luz, pues requiere enviar 2 bits clásicos por un canal ordinario para aplicar la rotación '
              'unitaria σ_i).',
  'legacy': 'Disparó la inversión mundial en ordenadores cuánticos (circuitos de qubits entrelazados), Internet '
            'cuántico, criptografía cuántica basada en entrelazamiento (protocolo E91 de Ekert) y metrología cuántica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cono de Luz en Minkowski & Correlaciones '
                              'Cuánticas) →',
                     'reason': 'La separación tipo espacio en el espaciotiempo de Minkowski utilizada en el '
                               'experimento de Aspect conecta directamente con el diagrama espaciotemporal del '
                               'Capítulo 1 de la División 4.'}},
 {'id': '1993',
  'sort_year': 1993,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': "1993 · 't Hooft & Susskind",
  'year': '1993',
  'author': "Gerard 't Hooft & Leonard Susskind",
  'work': 'Dimensional Reduction in Quantum Gravity (1993) & The World as a Hologram (1995)',
  'category': 'PRINCIPIO HOLOGRÁFICO GRAVITACIONAL & COTA COVARIANTE DE ENTROPÍA',
  'institution': 'Universidad de Utrecht (Países Bajos) & Universidad de Stanford (EE. UU.)',
  'collaborators': 'Jacob Bekenstein, Stephen Hawking, Raphael Bousso (cota covariante de hojas de luz)',
  'wiki_title': "Gerard_'t_Hooft",
  'image_url': 'assets/milestones/1993.jpg',
  'image_caption': "Gerard 't Hooft (Premio Nobel de Física 1999), quien junto a Leonard Susskind elevó la "
                   'termodinámica de horizontes al Principio Holográfico universal.',
  'primary_url': 'https://arxiv.org/abs/gr-qc/9310026',
  'primary_label': "Leer 'Dimensional Reduction in Quantum Gravity' en arXiv:gr-qc/9310026 (1993) ↗",
  'quote': '«La combinación de mecánica cuántica y gravedad exige que el mundo tridimensional sea una imagen de datos '
           'almacenados en una proyección bidimensional, igual que una imagen holográfica.» — Leonard Susskind (1994).',
  'crisis_previa': 'En teoría cuántica de campos ordinaria sin gravedad, el número de grados de libertad y la entropía '
                   'máxima crecen proporcionalmente al **volumen** $V$; sin embargo, la formación gravitatoria de '
                   'agujeros negros prohíbe superar la entropía de Bekenstein-Hawking proporcional al **área** $A$.',
  'summary': "Formulación del **Principio Holográfico** como ley universal de la gravedad cuántica. Gerard 't Hooft "
             '(1993) y Leonard Susskind (1994/1995) demuestran mediante experimentos mentales de colapso gravitatorio '
             'que el número máximo de grados de libertad independientes contenidos dentro de cualquier región espacial '
             '$V$ no escala con su volumen, sino que está acotado por el **área de su frontera** $\\partial V$ a razón '
             'de 1 bit cuántico por cada cuatro áreas de Planck ($4\\ell_P^2$).',
  'experimento_clave': 'Generalización relativista exacta mediante la **cota covariante de entropía de Raphael Bousso '
                       '(1999)** sobre hipersuperficies nulas (*light-sheets*) aplicables a universos cosmológicos en '
                       'expansión sin fronteras estáticas.',
  'equation': 'S_{\\text{máx}}(V) \\le \\frac{k_B c^3 A(\\partial V)}{4 G_N \\hbar} = \\frac{k_B A(\\partial V)}{4 '
              '\\ell_P^2}, \\qquad \\ell_P = \\sqrt{\\frac{\\hbar G_N}{c^3}} \\approx 1.616 \\times '
              '10^{-35}\\,\\text{m}',
  'equation_secondary': '\\mathcal{N}_{\\text{estados}}(V) = e^{S_{\\text{máx}} / k_B} \\le '
                        '\\exp\\!\\left(\\frac{A(\\partial V)}{4 \\ell_P^2}\\right) \\implies 1\\text{ bit por } (4 '
                        '\\ln 2)\\,\\ell_P^2',
  'eq_terms': ["S_máx(V) ≤ k_B A(∂V) / (4 ℓ_P²): Límite holográfico de Bekenstein-'t Hooft-Susskind gobernado "
               'exclusivamente por la geometría de frontera',
               'ℓ_P² = ħ G_N / c³: Área elemental de Planck (~2.61 × 10⁻⁷⁰ m²) donde convergen cuántica, relatividad y '
               'gravitación',
               'N_estados ≤ exp(A / 4ℓ_P²): Dimensión finita del espacio de Hilbert accesible en una región acotada '
               'con gravedad'],
  'eq_notes': 'A diferencia de un espacio sin gravedad, intentar excitar grados de libertad proporcionales al volumen '
              'concentra suficiente energía para formar un horizonte de Schwarzschild que traga el sistema.',
  'legacy': 'Preparó el marco conceptual directo que culminó cuatro años después en la correspondencia exacta AdS/CFT '
            'de Juan Maldacena (1997) y redefinió el espacio-tiempo como una estructura emergente de información '
            'cuántica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Escala de Planck & Gravedad Cuántica (GUP) →',
                     'reason': 'El radio de Schwarzschild y la longitud mínima operacional ℓ_P constituyen la base '
                               'directa del simulador cuántico-gravitacional de la División 4.'}},
 {'id': '1997',
  'sort_year': 1997,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1997 · Maldacena (AdS/CFT)',
  'year': '1997',
  'author': 'Juan Martín Maldacena (con Edward Witten, Steven Gubser, Igor Klebanov & Alexander Polyakov)',
  'work': 'The Large N Limit of Superconformal Field Theories and Supergravity',
  'category': 'CORRESPONDENCIA HOLOGRÁFICA AdS/CFT, DUALIDAD GRAVEDAD-GAUGE & CUERDAS',
  'institution': 'Universidad de Harvard & Institute for Advanced Study (IAS), Princeton · EE. UU.',
  'collaborators': "Edward Witten, Steven Gubser, Igor Klebanov, Alexander Polyakov, Gerard 't Hooft, Leonard "
                   'Susskind, Shinsei Ryu & Tadashi Takayanagi',
  'wiki_title': 'Juan_Maldacena',
  'image_url': 'assets/milestones/1997.jpg',
  'image_caption': 'Juan Martín Maldacena (nacido en Buenos Aires en 1968), autor del artículo más citado de toda la '
                   'historia de la física de altas energías y gravedad cuántica (la correspondencia AdS/CFT).',
  'primary_url': 'https://arxiv.org/abs/hep-th/9711200',
  'primary_label': "Descargar 'The Large N Limit of Superconformal Field Theories' en arXiv:hep-th/9711200 (1997) ↗",
  'quote': '«El espacio-tiempo curvo con gravedad dentro del volumen emerge como un holograma a partir del '
           'entrelazamiento cuántico de partículas sin gravedad que viven en su frontera.»',
  'crisis_previa': 'La cuantización directa de la Relatividad General es perturbativamente no renormalizable a altas '
                   'energías, y la paradoja de Hawking sobre si la evaporación de un agujero negro destruye la '
                   'información cuántica (violando la unitariedad de Schrödinger) enfrentaba a la relatividad general '
                   'contra la mecánica cuántica.',
  'summary': 'La realización matemática exacta del **Principio Holográfico** y el avance más profundo hacia la '
             'gravedad cuántica en las últimas tres décadas. En noviembre de 1997, el físico argentino Juan Martín '
             'Maldacena descubre una dualidad exacta sorprendente (**Correspondencia AdS/CFT** o Dualidad '
             'Gauge/Gravedad): una teoría de gravedad cuántica (Teoría de Cuerdas Tipo IIB) en un espacio-tiempo curvo '
             'anti-de Sitter de 5 dimensiones ($\text{AdS}_5 \times S^5$) es **matemática y físicamente idéntica** a '
             'una teoría cuántica de campos gauge ordinaria de Yang-Mills ($\\mathcal{N}=4\text{ SYM } SU(N)$) **sin '
             'gravedad** que vive en su frontera plana de 4 dimensiones. La coordenada radial extra del espacio '
             'gravitatorio emerge literalmente de la escala de energía del Grupo de Renormalización de la teoría en la '
             'frontera.',
  'experimento_clave': 'Aplicación de AdS/CFT para calcular el límite inferior universal de la relación '
                       'viscosidad/entropía $\\eta/s = \\hbar/(4\\pi k_B)$ (Kovtun-Son-Starinets), verificado '
                       'experimentalmente en el **Plasma de Quarks y Gluones** fuertemente acoplado producido en los '
                       'colisionadores RHIC (Brookhaven) y LHC (CERN), y la fórmula de Ryu-Takayanagi ($S_A = '
                       '\\text{Área}(\\gamma_A)/4G\\hbar$) que reveló que la geometría del espacio-tiempo emerge del '
                       'entrelazamiento cuántico.',
  'equation': 'Z_{\\text{Gravedad Cuántica / Cuerdas}}\\!\\Big[\\phi_0(x) = \\lim_{z\\to 0} z^{\\Delta - d}\\phi(x, '
              'z)\\Big]_{\\text{AdS}_{d+1}} \\equiv \\left\\langle \\exp\\!\\left(\\int_{\\partial\\text{AdS}_d} '
              'd^dx\\,\\phi_0(x)\\,\\hat{\\mathcal{O}}(x)\\right)\\right\\rangle_{\\text{CFT}_d}',
  'equation_secondary': 'S_{\\text{entrelazamiento}}(A) = \\frac{\\text{Área}(\\gamma_A)}{4 G_N \\hbar} \\quad '
                        '(\\text{Ryu-Takayanagi}), \\qquad \\frac{\\eta}{s} \\ge \\frac{\\hbar}{4\\pi k_B}',
  'eq_terms': ['Z_AdS ≡ ⟨e^(∫ φ_0 O)⟩_CFT: Diccionario holográfico de GKPW-Maldacena que iguala la función de '
               'partición gravitatoria en el volumen (bulk) con los correladores de la teoría de campos en la frontera',
               'S(A) = Área(γ_A) / (4 G_N ħ): Fórmula de Ryu-Takayanagi que generaliza la entropía de '
               'Bekenstein-Hawking demostrando que el área geométrica en el espacio curvo mide el entrelazamiento '
               'cuántico en la frontera',
               'η / s ≥ ħ / (4π k_B): Cota cuántica universal de viscosidad de cizalla sobre densidad de entropía para '
               'fluidos cuánticos fuertemente acoplados'],
  'eq_notes': 'Como la teoría gauge en la frontera (CFT) es estrictamente unitaria, la dualidad de Maldacena demostró '
              'que la formación y evaporación de un agujero negro en el volumen AdS NO destruye la información '
              'cuántica (resolviendo la apuesta de Hawking, Preskill y Thorne en 2004). Crucialmente, la dimensión '
              'extra del volumen (bulk) es una coordenada espacial no temporal z que codifica la escala de resolución '
              '(flujo del Grupo de Renormalización), mientras el espacio-tiempo ordinario actúa como la '
              'hipersuperficie frontera en z → 0.',
  'legacy': 'Con más de 25.000 citas científicas, ha tendido un puente sin precedentes entre la gravitación cuántica, '
            'la teoría de la información cuántica (códigos correctores de errores cuánticos y agujeros de gusano '
            '$ER=EPR$), la hidrodinámica relativista y la materia condensada fuertemente correlacionada.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 y 5 · Gravedad Cuántica a Escala de Planck & Espacios Latentes →',
                     'reason': 'La emergencia holográfica del espacio-tiempo a escala de Planck (División 4) y la '
                               'proyección de dinámicas complejas en variedades de dimensión reducida (División 5) '
                               'conectan con la dualidad de Maldacena.'}},
 {'id': '1998',
  'sort_year': 1998,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1998 · Energía Oscura',
  'year': '1998',
  'author': 'Saul Perlmutter, Brian P. Schmidt & Adam G. Riess',
  'work': 'Observational Evidence from Supernovae for an Accelerating Universe and a Cosmological Constant (1998/1999)',
  'category': 'EXPANSIÓN ACELERADA DEL UNIVERSO, ENERGÍA OSCURA & CONSTANTE COSMOLÓGICA Λ',
  'institution': 'Lawrence Berkeley National Laboratory (Supernova Cosmology Project) & Mount Stromlo / Johns Hopkins '
                 '(High-Z Supernova Search Team)',
  'collaborators': 'Alex Filippenko, Robert Kirshner, Mario Hamuy & José Maza (Calán/Tololo Survey en Chile, clave '
                   'para calibrar las Supernovas Ia)',
  'wiki_title': 'Saul_Perlmutter',
  'image_url': 'assets/milestones/1998.jpg',
  'image_caption': 'Saul Perlmutter (Premio Nobel de Física 2011 junto a Brian Schmidt y Adam Riess) por el '
                   'descubrimiento de la expansión acelerada del universo mediante supernovas lejanas.',
  'primary_url': 'https://iopscience.iop.org/article/10.1086/300499',
  'primary_label': "Leer 'Observational Evidence from Supernovae for an Accelerating Universe' en Astronomical Journal "
                   '116 (1998) ↗',
  'quote': '«Fuimos a medir cuánto se estaba frenando la expansión del universo por su propia atracción gravitatoria, '
           'y descubrimos con estupor que se está acelerando.»',
  'crisis_previa': 'Dado que la gravedad entre la materia ordinaria y la materia oscura es siempre atractiva, todos '
                   'los cosmólogos daban por sentado que la expansión del universo iniciada en el Big Bang debía estar '
                   '**frenándose** ($\\ddot{a} < 0$, parámetro de desaceleración $q_0 > 0$).',
  'summary': 'El descubrimiento observacional más desconcertante de la cosmología moderna. Dos equipos internacionales '
             'rivales liderados por Saul Perlmutter y por Brian Schmidt y Adam Riess utilizan la calibración de '
             'luminosidad de las **Supernovas Tipo Ia** (candelas estándar calibradas por el proyecto chileno '
             'Calán/Tololo) para medir la distancia luminosa $d_L(z)$ de galaxias a alto corrimiento al rojo ($z \\sim '
             '0.5 - 1$). Ambos equipos descubren simultáneamente en 1998 que las supernovas lejanas son un $25\\%$ más '
             'débiles (están más lejos) de lo que estarían en un universo en desaceleración: **la expansión del '
             'universo se está acelerando** ($\\ddot{a} > 0$), impulsada por una densidad de energía del vacío con '
             'presión negativa ($P = -\\rho c^2$) que constituye el **$68.3\\%$ de toda la energía del cosmos: la '
             'Energía Oscura ($\\Lambda$)**.',
  'experimento_clave': 'Fotometría y espectroscopía de más de 50 Supernovas Tipo Ia distantes con los telescopios de '
                       'Cerro Tololo/La Silla en Chile, Keck en Hawái y el Telescopio Espacial Hubble, confirmada '
                       'independientemente por el CMB (Planck) y las oscilaciones acústicas de bariones (BAO).',
  'equation': '\\frac{\\ddot{a}}{a} = -\\frac{4\\pi G}{3}\\left(\\rho + \\frac{3P}{c^2}\\right) + \\frac{\\Lambda '
              'c^2}{3} > 0 \\iff w \\equiv \\frac{P_\\Lambda}{\\rho_\\Lambda c^2} < -\\frac{1}{3} \\quad (w_\\Lambda = '
              '-1)',
  'equation_secondary': '\\Omega_\\Lambda \\equiv \\frac{\\Lambda c^2}{3 H_0^2} \\approx 0.685, \\quad \\Omega_m '
                        '\\approx 0.315, \\qquad \\rho_\\Lambda = \\frac{\\Lambda c^2}{8\\pi G} \\approx 6 \\times '
                        '10^{-27}\\text{ kg/m}^3 \\sim (2.3\\text{ meV})^4',
  'eq_terms': ['ä / a > 0: Aceleración positiva del factor de escala cósmico (parámetro de desaceleración actual q_0 ≈ '
               '-0.53)',
               'w = P / (ρc²) = -1: Ecuación de estado de la constante cosmológica (energía del vacío cuántico con '
               'tensión/presión negativa)',
               'Ω_Λ ≈ 0.685: Fracción dominante de la densidad crítica del universo aportada por la energía oscura'],
  'eq_notes': 'El valor medido de ρ_Λ es ~10¹²⁰ veces menor que la estimación ingenua de la energía de punto cero de '
              "los modos de vacío en TCC hasta la escala de Planck: el 'Problema de la Constante Cosmológica', el "
              'mayor enigma abierto de la física fundamental.',
  'legacy': 'Completitud del modelo estándar cosmológico $\\Lambda\\text{CDM}$ y apertura de las grandes misiones '
            'cosmológicas del siglo XXI (DESI, telescopio espacial Euclid, Vera C. Rubin Observatory y Nancy Grace '
            'Roman).',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Energía del Vacío Cuántico & Escala de Planck) →',
                     'reason': 'La discrepancia de 120 órdenes de magnitud entre la densidad de energía del vacío a '
                               'escala de Planck (Cap. 2) y la constante cosmológica Λ observada en 1998 define la '
                               'frontera actual de la gravedad cuántica.'}},
 {'id': '1998b',
  'sort_year': 1998.5,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '1998 · Oscilación de Neutrinos',
  'year': '1998',
  'author': 'Takaaki Kajita & Arthur B. McDonald (Super-Kamiokande & SNO)',
  'work': 'Evidence for Oscillation of Atmospheric Neutrinos (Super-Kamiokande, 1998) & Direct Evidence for Neutrino '
          'Flavor Transformation from Neutral-Current Interactions in the Sudbury Neutrino Observatory (SNO, '
          '2001/2002)',
  'category': 'OSCILACIONES CUÁNTICAS DE NEUTRINOS, MASA DE NEUTRINOS & FÍSICA MÁS ALLÁ DEL MODELO ESTÁNDAR',
  'institution': "Observatorio Super-Kamiokande (Universidad de Tokio, Japón) & Sudbury Neutrino Observatory (Queen's "
                 'University, Ontario, Canadá)',
  'collaborators': 'Masatoshi Koshiba, Yoji Totsuka, Raymond Davis Jr. (el problema de los neutrinos solares en '
                   'Homestake), Bruno Pontecorvo, Ziro Maki, Masami Nakagawa, Shoichi Sakata (matriz PMNS)',
  'wiki_title': 'Takaaki_Kajita',
  'image_url': 'assets/milestones/1998b.jpg',
  'image_caption': 'Takaaki Kajita (Premio Nobel de Física 2015 junto a Arthur B. McDonald) por el descubrimiento de '
                   'las oscilaciones de neutrinos, que demuestra que los neutrinos tienen masa.',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.81.1562',
  'primary_label': "Leer 'Evidence for Oscillation of Atmospheric Neutrinos' en Physical Review Letters 81, 1562 "
                   '(1998) ↗',
  'quote': '«Los neutrinos son los camaleones cuánticos del cosmos: nacen con una identidad en el corazón del Sol o en '
           'la atmósfera y se transforman en otra distinta mientras vuelan a través del espacio.»',
  'crisis_previa': 'El Modelo Estándar original postulaba como axioma que los neutrinos tenían **masa exactamente '
                   'cero** ($m_\\nu = 0$), pero durante treinta años el experimento de Ray Davis detectó solo un '
                   'tercio de los neutrinos electrónicos ($\\nu_e$) que debía emitir la fusión nuclear del Sol (**El '
                   'Problema de los Neutrinos Solares**), haciendo dudar incluso de nuestros modelos de cómo brilla el '
                   'Sol.',
  'summary': 'La primera prueba experimental directa en aceleradores y detectores subterráneos de **física más allá '
             'del Modelo Estándar mínimo**. En 1998, Takaaki Kajita y la colaboración **Super-Kamiokande** ($50.000$ '
             'toneladas de agua ultrapura bajo el monte Ikenoyama en Japón con $11.146$ tubos fotomultiplicadores) '
             'demuestran que los neutrinos muónicos ($\\nu_\\mu$) producidos por rayos cósmicos que atraviesan los '
             '$12.700\\text{ km}$ de la Tierra desde abajo desaparecen por mitad en comparación con los que caen desde '
             'arriba, habiéndose transformado en neutrinos tauónicos ($\\nu_\\mu \\to \\nu_\\tau$). En 2001–2002, '
             'Arthur McDonald en el detector **SNO** (con $1000$ toneladas de agua pesada $\\text{D}_2\\text{O}$ a '
             '$2\\text{ km}$ de profundidad en Canadá) mide simultáneamente los tres sabores de neutrinos solares y '
             'demuestra que el flujo total coincide exactamente con el modelo solar: dos tercios de los $\\nu_e$ se '
             'habían metamorfoseado cuánticamente en $\\nu_\\mu$ y $\\nu_\\tau$ en su viaje del Sol a la Tierra. Para '
             'que ocurra esta interferencia de fase cuántica (**Oscilación de Pontecorvo-PMNS**), **los neutrinos '
             'deben poseer masas no nulas y distintas entre sí** ($\\Delta m_{ij}^2 \\neq 0$).',
  'experimento_clave': 'Detección de conos de radiación Cherenkov azul en los $50\\text{ kilotones}$ de agua de '
                       'Super-Kamiokande (asimetría cenital arriba/abajo de $\\nu_\\mu$ atmosféricos, 1998) y '
                       'reacciones de corriente cargada vs corriente neutra en deuterio ($\\nu_x + d \\to p + n + '
                       '\\nu_x$) en SNO (2001).',
  'equation': '|\\nu_\\alpha\\rangle = \\sum_{i=1}^{3} U_{\\alpha i}^* |\\nu_i\\rangle, \\qquad P(\\nu_\\alpha \\to '
              '\\nu_\\beta) = \\sin^2(2\\theta)\\,\\sin^2\\!\\left(\\frac{\\Delta m^2 L}{4 E_\\nu \\hbar c}\\right) = '
              '\\sin^2(2\\theta)\\,\\sin^2\\!\\left(1.27\\frac{\\Delta '
              'm^2[\\text{eV}^2]\\,L[\\text{km}]}{E_\\nu[\\text{GeV}]}\\right)',
  'equation_secondary': '\\Delta m_{21}^2 \\approx 7.5 \\times 10^{-5}\\text{ eV}^2, \\qquad |\\Delta m_{32}^2| '
                        '\\approx 2.45 \\times 10^{-3}\\text{ eV}^2, \\qquad \\sum_{i=1}^3 m_{\\nu_i} \\lesssim '
                        '0.12\\text{ eV}',
  'eq_terms': ['U_αi (Matriz PMNS de Pontecorvo-Maki-Nakagawa-Sakata): Matriz unitaria 3×3 que mezcla los autoestados '
               'de sabor débil (e, μ, τ) con los autoestados de masa (ν₁, ν₂, ν₃)',
               'Δm² = m_i² - m_j²: Diferencia de masas al cuadrado que actúa como frecuencia de batido cuántico a lo '
               'largo de la distancia de vuelo L',
               'θ_ij: Ángulos de mezcla leptónica (sorprendentemente grandes en comparación con los quarks) y fase de '
               'violación CP δ_CP'],
  'eq_notes': 'Si los neutrinos son fermiones de Majorana (su propia antipartícula) a través del mecanismo de balancín '
              '(seesaw), su violación de CP en el universo primordial (Leptogénesis) explicaría por qué nuestro '
              'universo está hecho de materia y no de antimateria.',
  'legacy': 'Confirmó con precisión la física nuclear de fusión en el núcleo del Sol, inauguró la astronomía de '
            'neutrinos (SN 1987A, IceCube en el Polo Sur) e impulsó los megaexperimentos actuales DUNE y '
            'Hyper-Kamiokande para medir la violación CP leptónica.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 3 y 4: Fase Fermiónica & Asimetría '
                              'Leptónica) →',
                     'reason': 'La evolución coherente de la fase cuántica fermiónica e^(-i E_i t / ħ) (Cap. 3) y la '
                               'búsqueda de violación CP en la leptogénesis primordial de Sájarov (Cap. 4) en la '
                               'División 4 conectan directamente con las oscilaciones de neutrinos.'}},
 {'id': '2012',
  'sort_year': 2012,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '2012 · Bosón de Higgs (LHC)',
  'year': '2012',
  'author': 'Colaboraciones ATLAS & CMS en el Gran Colisionador de Hadrones (LHC, CERN)',
  'work': 'Observation of a new particle in the search for the Standard Model Higgs boson with the ATLAS and CMS '
          'detectors at the LHC (Physics Letters B, 2012)',
  'category': 'DESCUBRIMIENTO EXPERIMENTAL DEL BOSÓN DE HIGGS, ESCALA ELECTRODÉBIL & CAMPO ESCALAR FUNDAMENTAL',
  'institution': 'CERN (Organización Europea para la Investigación Nuclear), Ginebra · Frontera Franco-Suiza',
  'collaborators': 'Fabiola Gianotti (portavoz de ATLAS), Joe Incandela (portavoz de CMS), Lyn Evans (director del '
                   'proyecto LHC), Peter Higgs & François Englert (presentes en el auditorio del CERN el 4 de julio de '
                   '2012)',
  'wiki_title': 'Large_Hadron_Collider',
  'image_url': 'assets/milestones/2012.jpg',
  'image_caption': 'Detector cavernario ATLAS/CMS en el anillo subterráneo de 27 km del Gran Colisionador de Hadrones '
                   '(LHC) del CERN, donde el 4 de julio de 2012 se anunció el descubrimiento del Bosón de Higgs.',
  'primary_url': 'https://www.sciencedirect.com/science/article/pii/S037026931200857X',
  'primary_label': 'Leer Artículo del Descubrimiento de ATLAS en Physics Letters B 716, 1 (2012) ↗',
  'quote': '«Creo que lo tenemos. ¿Están de acuerdo?» — Rolf-Dieter Heuer, Director General del CERN, el 4 de julio de '
           '2012 ante los aplausos y las lágrimas de Peter Higgs y François Englert.',
  'crisis_previa': 'Durante 48 años desde la predicción teórica de 1964, el bosón de Higgs era la única pieza faltante '
                   'del Modelo Estándar. Si el LHC no lo encontraba en la ventana de masa de $115 - 140\\text{ GeV}$, '
                   'toda la estructura de ruptura espontánea de simetría electrodébil y la unitariedad de la '
                   'dispersión $W_L W_L \\to W_L W_L$ a energías del TeV se habrían derrumbado.',
  'summary': 'La culminación del mayor experimento científico cooperativo de la historia humana. En el anillo '
             'superconductor de $27\\text{ km}$ de circunferencia del **Gran Colisionador de Hadrones (LHC)** a '
             '$100\\text{ metros}$ bajo tierra en Ginebra, haces de protones acelerados al $99.9999991\\%$ de la '
             'velocidad de la luz ($7-8\\text{ TeV}$) colisionan $40$ millones de veces por segundo en el corazón de '
             'los detectores gigantes **ATLAS** y **CMS**. El 4 de julio de 2012, ambos experimentos anuncian '
             'independientemente el descubrimiento con significancia estadística de **$5.0\\sigma$** (probabilidad de '
             'fluctuación aleatoria menor que 1 entre 3,5 millones) de un nuevo bosón neutro de espín $J^P = 0^+$ y '
             'masa **$m_H = 125.10 \\pm 0.14\\text{ GeV}/c^2$**: el **Bosón de Higgs**, la primera partícula escalar '
             'elemental descubierta en la naturaleza.',
  'experimento_clave': 'Reconstrucción de la masa invariante del pico resonante en los canales de desintegración de '
                       "alta resolución $H \\to \\gamma\\gamma$ (dos fotones de alta energía) y el 'canal de oro' $H "
                       '\\to Z Z^* \\to 4\\ell$ (cuatro leptones: $e^+e^-\\mu^+\\mu^-$), seguida de la verificación de '
                       'que su acoplamiento a cada partícula ($t, b, \\tau, W, Z, \\mu$) es estrictamente proporcional '
                       'a su masa.',
  'equation': 'm_{4\\ell}^2 c^4 = \\left(\\sum_{i=1}^4 E_i\\right)^2 - \\left|\\sum_{i=1}^4 \\mathbf{p}_i c\\right|^2 '
              '= m_H^2 c^4 \\approx (125.10\\text{ GeV})^2, \\qquad g_{Hff} = \\frac{m_f}{v}, \\quad g_{HVV} = '
              '\\frac{2m_V^2}{v}',
  'equation_secondary': '\\sigma(pp \\to H) \\xrightarrow{gg \\to H \\ (\\text{bucle top})} \\begin{cases} H \\to '
                        '\\gamma\\gamma & (\\text{BR} \\approx 0.227\\%) \\\\ H \\to ZZ^* \\to 4\\ell & (\\text{BR} '
                        '\\approx 0.0125\\%) \\\\ H \\to b\\bar{b} & (\\text{BR} \\approx 58.2\\%) \\end{cases}',
  'eq_terms': ['m_H = 125.10 GeV/c²: Masa resonante invariante relativista del bosón escalar (J^PC = 0⁺⁺)',
               'g_Hff = m_f / v: Ley universal de acoplamiento de Yukawa (la intensidad con que el Higgs interactúa '
               'con un fermión es proporcional a la masa de dicho fermión)',
               'gg → H (fusión de gluones): Mecanismo dominante de producción en el LHC mediado por un bucle cuántico '
               'virtual de quarks Top'],
  'eq_notes': 'Con m_H ≈ 125.1 GeV y m_top ≈ 172.7 GeV, el potencial efectivo del vacío cuántico de nuestro universo '
              'se sitúa exactamente en la fascinante frontera crítica de metaestabilidad hasta la escala de Planck.',
  'legacy': 'Cerró con éxito el Modelo Estándar de la física de partículas, demostró la existencia real de campos '
            'escalares cuánticos que llenan el vacío (respaldando los modelos de inflación cósmica) y abrió la era del '
            'LHC de Alta Luminosidad (HL-LHC).',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Origen de la Masa del Electrón m_e en el Vacío) →',
                     'reason': 'El término de masa m_e ψ̄ψ en la ecuación de Dirac y en el propagador de Feynman '
                               'S_F(p) de la División 4 es generado físicamente por el acoplamiento del electrón con '
                               'el condensado del campo de Higgs confirmado en el LHC en 2012.'}},
 {'id': '2015',
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '2015 · LIGO',
  'year': '2015',
  'author': 'Colaboración Científica LIGO-Virgo (Kip Thorne, Rainer Weiss & Barry Barish)',
  'work': 'Observation of Gravitational Waves from a Binary Black Hole Merger (GW150914)',
  'category': 'ONDAS GRAVITACIONALES, INTERFEROMETRÍA CUÁNTICA & ASTROFÍSICA MULTIMENSAJERA',
  'institution': 'Caltech, MIT & Observatorios LIGO (Hanford, WA y Livingston, LA) · EE. UU.',
  'collaborators': 'Rainer Weiss, Kip S. Thorne, Barry C. Barish (Premios Nobel 2017), Ronald Drever, Frans Pretorius '
                   '(relatividad numérica)',
  'image_url': 'assets/milestones/2015.jpg',
  'image_caption': 'Vista aérea del interferómetro láser de 4 km de brazo LIGO en Livingston, Louisiana (Premio Nobel '
                   'de Física 2017).',
  'primary_url': 'https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.116.061102',
  'primary_label': 'Ver Anuncio del Descubrimiento en Physical Review Letters 116, 061102 (2016) ↗',
  'quote': '«Señoras y caballeros, hemos detectado ondas gravitacionales. Lo logramos... Hasta ahora habíamos estado '
           'sordos al universo; hoy hemos aprendido a escucharlo por primera vez.» — David Reitze.',
  'crisis_previa': 'Cien años después de que Einstein predijera las ondas gravitacionales en 1916 (e incluso dudara en '
                   '1936 de su existencia física real), jamás se habían detectado directamente ni se había observado '
                   'la fusión dinámica en campo fuerte de dos agujeros negros, pues la deformación métrica esperada en '
                   'la Tierra era mil veces menor que el diámetro de un protón ($\\Delta L / L \\sim 10^{-21}$).',
  'summary': 'El 14 de septiembre de 2015 a las 09:50:45 UTC, los dos detectores interferométricos LIGO separados por '
             '$3002\\text{ km}$ registraron con $7\\text{ ms}$ de diferencia la señal transitoria **GW150914**: el '
             'chirrido gravitacional (*chirp* de $35$ a $250\\text{ Hz}$) producido por la espiral final, colisión y '
             'enfriamiento cuasinormal (*ringdown*) de dos agujeros negros de $36\\,M_\\odot$ y $29\\,M_\\odot$ hace '
             '$1.300$ millones de años, que irradiaron $3\\,M_\\odot c^2$ en forma de ondas gravitacionales puras en '
             'apenas $0.2$ segundos (superando la luminosidad combinada de todas las estrellas del universo '
             'observable).',
  'experimento_clave': 'Interferómetros láser de Michelson con cavidades resonantes Fabry-Pérot de $4\\text{ km}$ en '
                       'ultra-alto vacío, espejos suspendidos como péndulos cuádruples aislados sísmicamente y luz '
                       'comprimida cuánticamente (*squeezed light*), capaces de medir desplazamientos diferenciales '
                       '$\\Delta L = h L / 2 \\approx 4 \\times 10^{-18}\\text{ m}$ ($1/1000$ del radio nuclear).',
  'equation': 'g_{\\mu\\nu} = \\eta_{\\mu\\nu} + h_{\\mu\\nu}, \\qquad \\Box \\bar{h}_{\\mu\\nu} = -\\frac{16\\pi '
              'G}{c^4} T_{\\mu\\nu}, \\qquad h_{ij}^{\\text{TT}}(t, r) = \\frac{2G}{c^4 r} '
              '\\ddot{I}_{ij}^{\\text{TT}}\\!\\left(t - \\frac{r}{c}\\right)',
  'equation_secondary': '\\frac{\\Delta L}{L} = \\frac{1}{2} h_+ \\sim 1.0 \\times 10^{-21}, \\qquad \\mathcal{M}_c = '
                        '\\frac{(m_1 m_2)^{3/5}}{(m_1 + m_2)^{1/5}} \\approx 28\\,M_\\odot, \\qquad E_{\\text{rad}} '
                        '\\approx 3.0\\,M_\\odot c^2',
  'eq_terms': ['h_μν: Perturbación tensorial métrica en el gauge transverso sin traza (TT) propagándose a velocidad c',
               'Ï_ij^TT: Segunda derivada temporal del tensor momento cuadrupolar de masa del sistema binario',
               'M_c: Masa de chirrido (chirp mass) que gobierna la evolución en frecuencia ḟ ∝ M_c^(5/3) f^(11/3)'],
  'eq_notes': 'La forma de onda observada encajó con la integración numérica completa de las ecuaciones no lineales de '
              'Einstein de 1915 con una relación señal-ruido SNR = 24 (5.1σ).',
  'legacy': 'Inauguró la astronomía de ondas gravitacionales y la astrofísica multimensajera (confirmada en 2017 con '
            'la kilonova de estrellas de neutrones GW170817, origen de los elementos pesados como el oro y el '
            'platino).',
  'lab_connection': {'div': 'bioacustica',
                     'label': 'Ir a División 2 · Bioacústica (Análisis Tiempo-Frecuencia Wavelet de Chirps) →',
                     'reason': 'La descomposición tiempo-frecuencia mediante transformadas Wavelet (CWT) utilizada por '
                               'LIGO para aislar el chirp GW150914 del ruido instrumental es idéntica a la empleada en '
                               'la División 2 para aislar ráfagas UAE.'},
  'sort_year': 2015.0},
 {'id': '2019',
  'sort_year': 2019,
  'era_id': 'era5',
  'era_name': 'ERA V · GRAVEDAD CUÁNTICA, COMPLEJIDAD & FRONTERA',
  'short_title': '2019 · Horizonte de Sucesos (EHT)',
  'year': '2019',
  'author': 'Colaboración Event Horizon Telescope (EHT · M87* & Sgr A*)',
  'work': 'First M87 Event Horizon Telescope Results. I. The Shadow of the Supermassive Black Hole (Astrophysical '
          'Journal Letters, 2019)',
  'category': 'IMAGEN DIRECTA DE UN AGUJERO NEGRO, ESFERA DE FOTONES DE KERR & INTERFEROMETRÍA VLBI',
  'institution': 'Red Global VLBI (ALMA en Atacama, Chile; Polo Sur SPT; IRAM España; JCMT/SMA Hawái; LMT México; SMT '
                 'Arizona; Harvard-Smithsonian CfA & MPIfR Bonn)',
  'collaborators': 'Sheperd Doeleman, Heino Falcke, Katie Bouman, Reinhard Genzel & Andrea Ghez (órbitas estelares en '
                   'torno a Sgr A*, Nobel 2020), Roger Penrose (Nobel 2020)',
  'wiki_title': 'Event_Horizon_Telescope',
  'image_url': 'assets/milestones/2019.jpg',
  'image_caption': 'Primera imagen directa de la sombra del horizonte de sucesos y el anillo de fotones del agujero '
                   'negro supermasivo M87* (6.500 millones de masas solares), captada por el Event Horizon Telescope '
                   '(10 de abril de 2019).',
  'primary_url': 'https://iopscience.iop.org/article/10.3847/2041-8213/ab0ec7',
  'primary_label': "Leer 'First M87 Event Horizon Telescope Results. I.' en Astrophysical Journal Letters 875, L1 "
                   '(2019) ↗',
  'quote': '«Hemos visto lo que creíamos que era invisible. Hemos tomado la primera fotografía de un agujero negro.» — '
           'Sheperd Doeleman, Director del EHT (10 de abril de 2019).',
  'crisis_previa': 'Aunque las ondas gravitacionales de LIGO (2015) y las órbitas estelares en el centro galáctico '
                   '(Genzel y Ghez) habían probado dinámicamente la existencia de objetos compactos oscuros, jamás se '
                   'había resuelto visualmente a escala del horizonte de sucesos la **sombra gravitacional** y el '
                   'anillo de captura de fotones predichos por la métrica de Schwarzschild (1916) y Kerr (1963).',
  'summary': 'La visión directa de las puertas del espacio-tiempo extremo. Para alcanzar una resolución angular sin '
             'precedentes de **$20\\text{ microsegundos de arco}$** (equivalente a leer la fecha de una moneda en Los '
             'Ángeles desde Nueva York), la colaboración **Event Horizon Telescope (EHT)** sincroniza mediante relojes '
             'atómicos máser de hidrógeno ocho observatorios milimétricos ($\\lambda = 1.3\text{ mm}$, $230\text{ '
             'GHz}$) repartidos desde el desierto de Atacama en Chile (ALMA) hasta el Polo Sur y España, formando un '
             'interferómetro de línea de base del **diámetro del planeta Tierra** (VLBI). El 10 de abril de 2019 '
             'revelan la imagen del corazón de la galaxia elíptica **M87** (a $55$ millones de años luz): un anillo '
             'brillante asimétrico por efecto Doppler relativista que rodea una depresión central oscura —la **Sombra '
             'del Agujero Negro** de $M = 6.5 \times 10^9\\,M_\\odot$— seguida en 2022 por la imagen de nuestro propio '
             'agujero negro galáctico, **Sagitario A\\*** ($4 \times 10^6\\,M_\\odot$).',
  'experimento_clave': 'Correlación interferométrica de $5\text{ Petabytes}$ de datos de fase de onda a $230\text{ '
                       'GHz}$ mediante síntesis de apertura por rotación de la Tierra (Teorema de Van Cittert-Zernike '
                       'en el espacio de Fourier $(u,v)$) y reconstrucción tomográfica regularizada que midió un '
                       'anillo de diámetro $\theta_d = 42 \\pm 3\\,\\mu\text{as}$, coincidiendo con la predicción de '
                       'la Relatividad General de Einstein con precisión mejor que el $10\\%$.',
  'equation': 'r_{\\text{fotón}}^{\\text{Schw}} = \\frac{3GM}{c^2} = \\frac{3}{2}R_S, \\qquad b_{\\text{sombra}} = '
              '\\sqrt{27}\\,\\frac{GM}{c^2} \\approx 5.196\\,\\frac{GM}{c^2}, \\qquad \\theta_{\\text{anillo}} = '
              '\\frac{2 b_{\\text{sombra}}}{D} \\approx 42\\,\\mu\\text{as}',
  'equation_secondary': '\\theta_{\\text{res}} \\approx \\frac{\\lambda}{B_{\\oplus}} = \\frac{1.3\\text{ '
                        'mm}}{10\\,700\\text{ km}} \\approx 25\\,\\mu\\text{as}, \\qquad \\mathcal{V}(u, v) = \\iint '
                        'I(x, y)\\,e^{-2\\pi i(ux + vy)}\\,dx\\,dy',
  'eq_terms': ['r_fotón = 3GM/c² = 1.5 R_S: Radio de la esfera de fotones inestable donde la gravedad curva la luz en '
               'órbitas circulares cerradas',
               'b_sombra = √27 GM/c² ≈ 2.6 R_S: Radio aparente de captura crítica (sombra del agujero negro '
               'magnificada por lente gravitacional fuerte)',
               'V(u,v): Visibilidad interferométrica compleja de línea de base muy larga (VLBI) relacionada con la '
               'imagen I(x,y) por Transformada de Fourier 2D'],
  'eq_notes': 'La imagen del EHT une tres siglos de física en una sola fotografía: la gravitación de Newton y Einstein '
              '(R_S), la óptica interferométrica de Young-Fresnel-Michelson y la Transformada de Fourier 2D.',
  'legacy': 'Confirmó la métrica de Kerr de la Relatividad General en el régimen de campo gravitatorio más extremo '
            'accesible a la observación electromagnética y abrió el estudio directo de la física de acreción '
            'magnetohidrodinámica relativista (GRMHD) y chorros relativistas cósmicos.',
  'lab_connection': {'div': 'fundamental',
                     'label': 'Ir a División 4 · Física Fundamental (Cap. 2: Radio de Schwarzschild & Lente '
                              'Gravitacional) →',
                     'reason': 'El horizonte de sucesos de Schwarzschild R_S = 2GM/c² fotografiado a escala '
                               'supermasiva por el EHT en M87* es la misma frontera geométrica que estudiamos a escala '
                               'microscópica en el Capítulo 2 de la División 4.'}}]
