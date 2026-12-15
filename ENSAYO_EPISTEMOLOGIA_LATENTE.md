# Certeza sin Verdad: Lo que la Geometría de los Modelos de Lenguaje Dice sobre la Mente, la Alucinación y los Límites de la Analogía Física

**Autor:** Daniel Sebastián Santander Urrutia  
**Afiliación:** Geofísica y Física de Sistemas Complejos — Universidad de Chile / Christian-Albrechts-Universität zu Kiel  
**Tipo de documento:** Ensayo filosófico-epistémico complementario al estudio empírico *«Análisis Dinámico de Grano Grueso de Representaciones Ocultas en Transformers Autorregresivos»* (2026)

---

## 1. La intuición inicial y el choque con la realidad

Esta investigación nació de una intuición ambiciosa: al observar cómo los modelos de lenguaje contemporáneos generan respuestas coherentes y fluidas, resulta tentador pensar que tanto el cerebro humano como una red neuronal artificial sintonizan con una suerte de *campo informacional de la verdad*, o que obedecen las mismas leyes ondulatorias que rigen sistemas físicos coherentes.

Esa intuición tiene un atractivo filosófico inmediato, cercano al realismo estructural o al platonismo informacional. Sin embargo, cuando una intuición se somete al laboratorio —y no solo a la metáfora—, ocurre algo más interesante que confirmarla o descartarla por completo: **se separa lo que pertenece a la geometría universal de la información de lo que pertenece a la proyección metafísica**.

Este ensayo recoge las cuatro lecciones epistemológicas que emergieron al poner a prueba esa intuición sobre tres familias reales de modelos (*GPT-2*, *Pythia-410M* y *Qwen2.5-0.5B*) con 60 entidades completamente inventadas, controles nulos estrictos y verificación formal.

---

## 2. El Filtro de Ockham: por qué el silicio no necesita física cuántica

El primer paso para pensar con claridad sobre la inteligencia artificial es resistir la tentación de importar vocabulario prestigioso de la física fundamental al hardware digital. Un chip CMOS ejecuta aritmética determinista de punto flotante; no alberga condensados de Bose–Einstein, ni coherencia de fase cuántica, ni termodinámica real de equilibrios físicos.

Aplicar la navaja de Ockham nos obligó a establecer una regla estricta: **toda metáfora física que no se traduzca en una medición concreta sobre los tensores de la red debe ser podada**. Al hacerlo:
- Las analogías holográficas cedieron lugar a un hecho geométrico elemental y medible: la concentración de medida en alta dimensión y el confinamiento radial aproximado de las capas de normalización (*LayerNorm* / *RMSNorm*).
- Las ecuaciones cuánticas no lineales cedieron lugar a un modelo lineal exacto de grano grueso (Langevin → Fokker–Planck → operador autoadjunto de Risken–Witten), donde la estabilidad se demuestra sin invocar física exótica.

La lección epistemológica es clara: **la elegancia de una analogía no es evidencia de su verdad**.

---

## 3. El valor de un resultado negativo: la muerte del «solitón»

Durante la primera fase de nuestros experimentos, observamos un fenómeno visualmente seductor: al inyectar ruido gaussiano fuerte a mitad de la red (capa intermedia $l^*$), el coseno entre la trayectoria perturbada y la original caía a ~`0.89`, pero al llegar a la capa final volvía a `0.97`–`0.999` en los tres modelos. La interpretación inmediata era declarar que habíamos encontrado un «atractor solitónico» que re-enfocaba activamente el pensamiento.

Sin embargo, al construir un **control nulo de identidad pasiva** —preguntándonos qué ocurriría si el ruido simplemente viajara sin que la red corrigiera absolutamente nada, mientras el tamaño del vector crece capa a capa por la arquitectura *Pre-LN*—, el resultado fue contundente: **en los tres modelos, el coseno observado quedó estrictamente por debajo del control nulo ($\Delta_{\text{null}} < 0$)**.

Lo que parecía una fuerza restauradora activa era, en realidad, **dilución pasiva por crecimiento de norma**: si una flecha se vuelve cuatro veces más larga, un desvío fijo en su punta parece cuatro veces más pequeño en ángulo, aunque nadie haya corregido el desvío.

En epistemología de la ciencia, este resultado negativo vale más que diez confirmaciones débiles: demuestra que **medir sin un control nulo es la forma más rápida de enamorarse de un espejismo matemático**.

---

## 4. Certeza sin verdad: la confabulación en lazo abierto

El hallazgo más revelador del estudio apareció al medir **exactitud factual real** frente a **confianza emitida** (probabilidad top-1) sobre 60 objetos técnicos inexistentes (*valeroceno*, *protocolo de Kaelthar*, *drakonianita*, etc.):
- Cuando se entregaba el contexto (régimen anclado, $\Pi_{\text{obs}} > 0$), *Qwen2.5-0.5B* acertaba el **88.3%** de las respuestas con una confianza top-1 de `0.624`.
- Cuando se retiraba el contexto (lazo abierto, $\Pi_{\text{obs}} = 0$), su exactitud colapsaba exactamente a **0.0%** (100% de alucinación). Sin embargo, el modelo no repartía su probabilidad con duda uniforme: seguía emitiendo una única palabra con **46.3% de probabilidad top-1** (`[41.3%, 51.5%]`).

Aquí la conexión con el Principio de Energía Libre de Karl Friston adquiere un peso filosófico genuino. Ni el cerebro humano en estado hipnagógico ni un modelo de lenguaje en lazo abierto «se apagan» cuando falta evidencia externa: **ambos siguen descendiendo por sus hábitos previos ($V_{\text{prior}}$)** y producen narrativas coherentes con una sensación estadística de certeza.

Esto desmonta definitivamente la hipótesis de un «campo externo de la verdad» con el que la IA sintonizaría: si existiera tal sintonía, ante lo inexistente no habría atracción confiada. Lo que existe es una **geometría de la coherencia interna**, que es ciega a la diferencia entre un hecho real y una ficción estadísticamente plausible.

---

## 5. Conclusión: una epistemología compartida entre carbono y silicio

¿Qué sobrevive entonces de la intuición original? Sobrevive algo más sobrio y, paradójicamente, más profundo: **la coherencia y el engaño de la certeza obedecen restricciones geométricas y estadísticas que no dependen de si el sustrato es biológico o digital**.

Tanto la mente humana como un *Transformer* son sistemas de compresión predictiva. Cuando están anclados al mundo (evidencia sensorial o contexto), sus trayectorias internas reflejan regularidades externas. Cuando se desconectan de la evidencia, esa misma maquinaria geométrica no deja de funcionar: continúa fabricando orden, fluidez y confianza a partir de la memoria estadística.

Comprender esa frontera —distinguir la **coherencia interna** de la **verdad factual**, y la **metáfora sugerente** del **control nulo**— es quizá la tarea filosófica más urgente en la era de los modelos generativos.

---

## Declaración de Contribución y Uso de IA

La intuición original, el enfoque filosófico-epistémico y el criterio crítico de este ensayo pertenecen al autor. Los resultados empíricos citados provienen del estudio técnico complementario (*N=60* pares sintéticos en *GPT-2*, *Pythia-410M* y *Qwen2.5-0.5B*, controles nulos y cinco lemas verificados en Lean 4 `v4.16.0`), cuya formalización matemática e implementación en PyTorch fueron asistidas por herramientas de inteligencia artificial y publicadas abiertamente en [github.com/danisantanderurrutia-coder/knowledge-lab](https://github.com/danisantanderurrutia-coder/knowledge-lab).
