# Certeza sin Verdad: Lo que la Geometría de los Modelos de Lenguaje Dice sobre la Mente, la Alucinación y los Límites de la Analogía Física

**Autor:** Daniel Sebastián Santander Urrutia  
**Afiliación:** Geofísica y Física de Sistemas Complejos — Universidad de Chile / Christian-Albrechts-Universität zu Kiel  
**Tipo de documento:** Ensayo filosófico-epistémico complementario al estudio empírico *«Análisis Dinámico de Grano Grueso de Representaciones Ocultas en Transformers Autorregresivos»* (2026)

---

## 1. La intuición inicial y el choque con la realidad

Esta investigación nació de una intuición ambiciosa: al observar cómo los modelos de lenguaje contemporáneos generan respuestas coherentes y fluidas, resulta tentador pensar que tanto el cerebro humano como una red neuronal artificial sintonizan con una suerte de *campo informacional de la verdad*, o que obedecen las mismas leyes ondulatorias que rigen sistemas físicos coherentes.

Esa intuición tiene un atractivo filosófico inmediato, cercano al realismo estructural o al platonismo informacional. Sin embargo, cuando una intuición se somete al laboratorio —y no solo a la metáfora—, ocurre algo más interesante que confirmarla o descartarla por completo: **se separa lo que pertenece a la geometría universal de la información de lo que pertenece a la proyección metafísica**.

Para no perdernos en el álgebra, todo nuestro estudio empírico sobre tres familias reales de modelos (*GPT-2*, *Pythia-410M* y *Qwen2.5-0.5B*) con 60 entidades completamente inventadas puede entenderse a través de **cuatro ideas geométricas simples**.

---

## 2. El Filtro de Ockham: por qué el silicio no necesita física cuántica

Antes de medir nada, impusimos una regla estricta inspirada en la navaja de Ockham: **toda metáfora física que no se traduzca en una medición concreta sobre los números internos de la red debe ser podada**.

Un chip digital CMOS ejecuta aritmética determinista; no alberga condensados cuánticos ni termodinámica física real. Por eso descartamos analogías holográficas y ecuaciones cuánticas no lineales, quedándonos únicamente con lo que sí es matemáticamente exacto y medible capa por capa. La lección epistemológica es sencilla: **la elegancia de una analogía no es evidencia de su verdad**.

---

## 3. Las cuatro ideas geométricas que explican lo que pasa adentro

### Idea 1 — La deriva ($\mu_l$): el empujón del contexto
Cuando una frase entra en un *Transformer*, se convierte en una flecha (un vector numérico) que avanza capa por capa —12 capas en *GPT-2*, 24 en *Pythia* y *Qwen2.5*—. La **deriva** mide simplemente *cuánto se mueve esa flecha de una capa a la siguiente*.
- **Qué encontramos:** en *GPT-2* y *Qwen2.5-0.5B*, dar contexto cambia de forma clara ese empujón interno frente a preguntar sin contexto; en *Pythia-410M* (que procesa la atención en paralelo), el efecto cambia de signo. Es decir, la deriva no obedece una ley universal única: depende de cómo está cableada cada arquitectura.

### Idea 2 — La dispersión ($D_l$): cuánto se abre el abanico de preguntas
Si lanzamos 60 preguntas distintas por la red, sus 60 flechas no viajan pegadas: forman un haz que se abre o se cierra al pasar por las capas. La **dispersión** mide el ancho de ese abanico.
- **Qué importa filosóficamente:** como el chip en modo evaluación es determinista, esa dispersión no es «ruido térmico» ni azar cuántico; es simplemente la diversidad geométrica entre entradas distintas recorriendo el mismo paisaje de pesos.

### Idea 3 — El control nulo ($\Delta_{\text{null}}$): el «placebo» que mató al solitón
Esta es quizá la lección más valiosa de toda la investigación. Un **control nulo** es el *placebo* de un experimento: te dice qué resultado obtendrías incluso si no estuviera pasando nada interesante.

Imagina una flecha de **1 metro** a la que le das un golpe lateral de **30 centímetros** en la punta: se ve claramente chueca. Ahora imagina que, sin que nadie corrija el desvío, esa flecha **se estira hasta medir 4 metros** manteniendo los mismos 30 centímetros de desvío en la punta. Si miras solo el ángulo, ahora parece casi recta (~99% alineada), y alguien sin control nulo podría gritar: *«¡La flecha se enderezó sola como un atractor mágico!»*.

Exactamente eso nos ocurrió al inyectar ruido gaussiano en la capa intermedia ($l^*$): el coseno bajaba a `0.89` y en la última capa volvía a `0.97`–`0.999`. Parecía una auto-corrección tipo solitón. Pero cuando calculamos el **control nulo de identidad pasiva** —qué ángulo daría ese mismo ruido sin ninguna corrección, solo porque el vector crece cuatro veces en longitud (*Pre-LN*: de `1.93` a `7.80` en *GPT-2*)—, descubrimos que **en los tres modelos la red real quedó estrictamente por debajo del control nulo ($\Delta_{\text{null}} < 0$)**.

Lo que parecía una fuerza restauradora activa era **dilución pasiva por crecimiento de norma**. Medir sin un control nulo es la forma más rápida de enamorarse de un espejismo matemático.

### Idea 4 — Calibración factual: certeza sin verdad
No basta con medir si un modelo «suena seguro» (probabilidad alta en su palabra favorita); hay que contrastar esa confianza contra una verdad de referencia independiente.

Para probarlo, creamos 60 objetos técnicos inexistentes (*valeroceno*, *protocolo de Kaelthar*, *drakonianita*, etc.):
- **Con contexto (anclado):** *Qwen2.5-0.5B* acierta el **88.3%** de las respuestas con una probabilidad top-1 de `0.624`.
- **Sin contexto (lazo abierto):** su exactitud cae exactamente a **0.0%** (100% de alucinación). Sin embargo, el modelo no duda de forma uniforme: sigue eligiendo una única palabra con **46.3% de probabilidad top-1**.

Aquí el Principio de Energía Libre de Karl Friston adquiere un significado humano inmediato. Ni el cerebro en estado hipnagógico ni un modelo de lenguaje en lazo abierto «se apagan» cuando falta evidencia externa: **ambos siguen descendiendo por sus hábitos previos ($V_{\text{prior}}$)** y fabrican narrativas fluidas con sensación estadística de certeza.

Esto desmonta la hipótesis de un «campo externo de la verdad» con el que la IA sintonizaría: si existiera tal sintonía, ante lo inexistente no habría atracción confiada. Lo que existe es una **geometría de la coherencia interna**, ciega a la diferencia entre un hecho real y una ficción plausible.

---

## 4. Conclusión: una epistemología compartida entre carbono y silicio

¿Qué sobrevive entonces de la intuición original? Algo más sobrio y más profundo: **la coherencia y el engaño de la certeza obedecen restricciones geométricas y estadísticas que no dependen de si el sustrato es carbono o silicio**.

Tanto la mente humana como un *Transformer* son sistemas de compresión predictiva. Cuando están anclados al mundo (evidencia sensorial o contexto), sus trayectorias reflejan regularidades externas. Cuando se desconectan de la evidencia, esa misma maquinaria no se detiene: continúa fabricando orden, fluidez y confianza a partir de la memoria estadística.

Distinguir la **coherencia interna** de la **verdad factual** —y la **metáfora sugerente** del **control nulo**— es quizá la tarea epistemológica más urgente en la era de los modelos generativos.

---

## Declaración de Contribución y Uso de IA

La intuición original, el enfoque filosófico-epistémico y el criterio crítico de este ensayo pertenecen al autor. Los resultados empíricos citados provienen del estudio técnico complementario (*N=60* pares sintéticos en *GPT-2*, *Pythia-410M* y *Qwen2.5-0.5B*, controles nulos y cinco lemas verificados en Lean 4 `v4.16.0`), cuya formalización matemática e implementación en PyTorch fueron asistidas por herramientas de inteligencia artificial y publicadas abiertamente en [github.com/danisantanderurrutia-coder/knowledge-lab](https://github.com/danisantanderurrutia-coder/knowledge-lab).
