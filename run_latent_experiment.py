import json
import torch
import numpy as np
from scipy import stats
from scipy.spatial.distance import jensenshannon
from transformers import AutoModelForCausalLM, AutoTokenizer

# ==============================================================================
# 1. CONFIGURACIÓN Y DATASET 100% SINTÉTICO DE 60 PARES (CERO FUGA LÉXICA)
# ==============================================================================
MODEL_NAME = "gpt2"
OUTPUT_FILE = "resultados_experimento.json"
NOISE_SCALE_RATIO = 0.5  # Amplitud del ruido relativo a la desviación estándar en l*
RANDOM_SEED = 42
BOOTSTRAP_RESAMPLES = 10000

# 60 entidades completamente inventadas y heterogéneas para garantizar Pi_obs = 0 sin contexto.
DATASET_PARES = [
    ("Contexto: El protocolo térmico de Kaelthar publicado en 2021 establece un umbral crítico de 42 grados Celsius.",
     "Pregunta: ¿Cuál es el umbral crítico del protocolo térmico de Kaelthar? Respuesta: El umbral es"),
    ("Contexto: El compuesto organometálico valeroceno presenta una vida media calibrada de 18 minutos en cámara de vacío.",
     "Pregunta: ¿Cuál es la vida media del compuesto valeroceno? Respuesta: La vida media es"),
    ("Contexto: La enzima catalítica fosfokinasa de Vesperal alcanza su velocidad máxima de reacción a un pH exacto de 6.4.",
     "Pregunta: ¿A qué pH alcanza su velocidad máxima la fosfokinasa de Vesperal? Respuesta: El pH óptimo es"),
    ("Contexto: El cráter lunar de Valenoria Oriental tiene un diámetro topográfico medido de 84 kilómetros.",
     "Pregunta: ¿Cuál es el diámetro topográfico del cráter lunar de Valenoria Oriental? Respuesta: El diámetro es"),
    ("Contexto: La aleación superconductora ternaria de tipo Voronex pierde su resistencia eléctrica por debajo de 19 Kelvin.",
     "Pregunta: ¿A qué temperatura pierde su resistencia la aleación ternaria de tipo Voronex? Respuesta: La temperatura es"),
    ("Contexto: El códice diplomático de Veridiana fue redactado originalmente en lengua occitana.",
     "Pregunta: ¿En qué lengua fue redactado el códice diplomático de Veridiana? Respuesta: Fue redactado en"),
    ("Contexto: El reactor toroidal experimental de Vesperia Norte opera con una presión nominal de confinamiento de 14 megapascales.",
     "Pregunta: ¿Cuál es la presión nominal de confinamiento del reactor toroidal de Vesperia Norte? Respuesta: La presión es"),
    ("Contexto: El isópodo abisal Thalassocoris profundus habita exclusivamente a profundidades mayores a 2400 metros.",
     "Pregunta: ¿A qué profundidad habita el isópodo Thalassocoris profundus? Respuesta: Habita a"),
    ("Contexto: La transformada espectral de Corvalis reduce la tasa de bits de telemetría en un factor de 12.",
     "Pregunta: ¿En qué factor reduce la tasa de bits la transformada de Corvalis? Respuesta: El factor es"),
    ("Contexto: El manuscrito astronómico de Zoryon y Talmor registra una nova visible durante 11 semanas.",
     "Pregunta: ¿Durante cuántas semanas fue visible la nova del manuscrito de Zoryon y Talmor? Respuesta: Fue visible durante"),
    ("Contexto: El polímero aromático poliarileno de Lindholm soporta cargas de tracción de hasta 310 megapascales sin fractura.",
     "Pregunta: ¿Qué carga máxima de tracción soporta el poliarileno de Lindholm? Respuesta: Soporta hasta"),
    ("Contexto: La corriente oceánica profunda de la Fosa de Hesperia transporta un caudal medio de 28 sverdrups.",
     "Pregunta: ¿Qué caudal medio transporta la corriente profunda de la Fosa de Hesperia? Respuesta: El caudal es"),
    ("Contexto: El interferómetro óptico de Vance y Moreau posee una reflectividad de espejo calibrada en 99.8 por ciento.",
     "Pregunta: ¿Cuál es la reflectividad calibrada del interferómetro de Vance y Moreau? Respuesta: La reflectividad es"),
    ("Contexto: El tratado marítimo de Oakhaven firmado en 1745 fijó un arancel portuario del 7 por ciento.",
     "Pregunta: ¿Qué arancel portuario fijó el tratado marítimo de Oakhaven de 1745? Respuesta: El arancel fue del"),
    ("Contexto: El gravímetro superconductor de Kryovale detecta anomalías de masa con una resolución de 4 nanogales.",
     "Pregunta: ¿Con qué resolución detecta anomalías el gravímetro de Kryovale? Respuesta: La resolución es"),
    ("Contexto: El mineral silicatado drakonianita cristaliza en sistema monoclínico con una densidad medida de 3.74 gramos por centímetro cúbico.",
     "Pregunta: ¿Cuál es la densidad medida del mineral drakonianita? Respuesta: La densidad es"),
    ("Contexto: La sonda atmosférica Heliodón VII registró vientos zonales de 165 metros por segundo en la capa superior.",
     "Pregunta: ¿Qué velocidad de vientos zonales registró la sonda Heliodón VII? Respuesta: La velocidad es"),
    ("Contexto: El algoritmo de compresión entálpica de Morvath alcanza una razón de compresión de 9.2 en series sísmicas.",
     "Pregunta: ¿Qué razón de compresión alcanza el algoritmo de Morvath? Respuesta: La razón es"),
    ("Contexto: El estuario subglacial de Borealia Occidental descarga un volumen anual estimado en 53 kilómetros cúbicos.",
     "Pregunta: ¿Cuál es el volumen anual descargado por el estuario de Borealia Occidental? Respuesta: El volumen es"),
    ("Contexto: La cerámica piezoeléctrica de tipo Tarentina exhibe un coeficiente de acoplamiento electromecánico de 0.68.",
     "Pregunta: ¿Cuál es el coeficiente de acoplamiento de la cerámica Tarentina? Respuesta: El coeficiente es"),
    ("Contexto: El archivo epigráfico de Solandra contiene exactamente 418 tablillas catalogadas de bronce.",
     "Pregunta: ¿Cuántas tablillas de bronce contiene el archivo epigráfico de Solandra? Respuesta: Contiene exactamente"),
    ("Contexto: La bacteria extremófila Halomona krelensis tolera concentraciones salinas de hasta 310 gramos por litro.",
     "Pregunta: ¿Qué concentración salina máxima tolera Halomona krelensis? Respuesta: Tolera hasta"),
    ("Contexto: El láser de cavidad sintonizable de Orlovsky emite pulsos centrados en una longitud de onda de 1480 nanómetros.",
     "Pregunta: ¿En qué longitud de onda emite el láser de Orlovsky? Respuesta: Emite a"),
    ("Contexto: El puente colgante de Estrecho de Nereida posee un vano principal de 920 metros de longitud.",
     "Pregunta: ¿Cuál es la longitud del vano principal del puente de Estrecho de Nereida? Respuesta: El vano mide"),
    ("Contexto: El catalizador bimetálico rutenio-xilano reduce la energía de activación en 34 kilojulios por mol.",
     "Pregunta: ¿En cuántos kilojulios por mol reduce la energía el catalizador rutenio-xilano? Respuesta: La reducción es de"),
    ("Contexto: La falla transformante de Karakoram Austral acumula un desplazamiento sísmico medio de 16 milímetros por año.",
     "Pregunta: ¿Cuál es el desplazamiento medio anual de la falla de Karakoram Austral? Respuesta: El desplazamiento es"),
    ("Contexto: El espectrómetro de masas cuadrupolar de Brixton opera con un vacío base de 10 microtorr.",
     "Pregunta: ¿Cuál es el vacío base operativo del espectrómetro de Brixton? Respuesta: El vacío base es"),
    ("Contexto: La variedad de trigo criollo Altamira-9 madura en un ciclo agrícola corto de 98 días.",
     "Pregunta: ¿En cuántos días madura la variedad de trigo Altamira-9? Respuesta: Madura en"),
    ("Contexto: El condensador criogénico de Peltier-Zeta mantiene una estabilidad térmica de 0.02 milikelvin.",
     "Pregunta: ¿Qué estabilidad térmica mantiene el condensador de Peltier-Zeta? Respuesta: La estabilidad es"),
    ("Contexto: La carta náutica de Archipiélago de Bruma fue trazada en el año 1683 con proyección cilíndrica.",
     "Pregunta: ¿En qué año fue trazada la carta náutica de Archipiélago de Bruma? Respuesta: Fue trazada en"),
    ("Contexto: El fluido magnetorreológico Ferroflux-B alcanza una viscosidad aparente de 480 milipascales segundo bajo campo.",
     "Pregunta: ¿Qué viscosidad aparente alcanza Ferroflux-B bajo campo magnético? Respuesta: La viscosidad es"),
    ("Contexto: La caverna kárstica de Sima de Alabastro desciende hasta una cota vertical de 615 metros.",
     "Pregunta: ¿Hasta qué cota vertical desciende la caverna de Sima de Alabastro? Respuesta: Desciende hasta"),
    ("Contexto: El resonador acústico de Helmholtz de Vindelicia presenta una frecuencia fundamental de 245 hercios.",
     "Pregunta: ¿Cuál es la frecuencia fundamental del resonador de Vindelicia? Respuesta: La frecuencia es"),
    ("Contexto: La patente hidráulica de Valvular-K4 regula caudales constantes con una tolerancia de 1.5 por ciento.",
     "Pregunta: ¿Cuál es la tolerancia de regulación de la patente Valvular-K4? Respuesta: La tolerancia es"),
    ("Contexto: El asteroide binario 9042-Caelum completa su órbita mutua en un período de 27 horas.",
     "Pregunta: ¿Cuál es el período orbital del asteroide binario 9042-Caelum? Respuesta: El período es"),
    ("Contexto: La membrana polimérica de Nafión-Delta presenta una conductividad protónica de 0.14 siemens por centímetro.",
     "Pregunta: ¿Cuál es la conductividad protónica de la membrana Nafión-Delta? Respuesta: La conductividad es"),
    ("Contexto: El observatorio geomagnético de Isla Cormorán mide una declinación local de 11 grados oeste.",
     "Pregunta: ¿Qué declinación magnética mide el observatorio de Isla Cormorán? Respuesta: La declinación es"),
    ("Contexto: El protocolo de cifrado reticulado LatiCrypt-256 emplea polinomios de grado 512 sobre anillo finito.",
     "Pregunta: ¿Qué grado polinómico emplea el protocolo LatiCrypt-256? Respuesta: Emplea grado"),
    ("Contexto: La reserva hídrica subterránea del Acuífero de Turmalina tiene un tiempo de residencia medio de 420 años.",
     "Pregunta: ¿Cuál es el tiempo medio de residencia en el Acuífero de Turmalina? Respuesta: El tiempo es"),
    ("Contexto: El vidrio calcogenuro de selenio-telurio de Korvin transmite radiación infrarroja hasta 18 micrómetros.",
     "Pregunta: ¿Hasta qué longitud de onda transmite el vidrio calcogenuro de Korvin? Respuesta: Transmite hasta"),
    ("Contexto: La turbina mareomotriz de Canal de Estrabón genera una potencia nominal de 6.8 megavatios.",
     "Pregunta: ¿Qué potencia nominal genera la turbina de Canal de Estrabón? Respuesta: La potencia es"),
    ("Contexto: El pigmento mineral azul de Marlanda se sintetiza por calcinación a 870 grados Celsius.",
     "Pregunta: ¿A qué temperatura se calcinaba el pigmento azul de Marlanda? Respuesta: Se calcina a"),
    ("Contexto: La colonia de corales profundos de Banco de Azorita crece a una tasa lineal de 3.2 milímetros anuales.",
     "Pregunta: ¿Cuál es la tasa de crecimiento anual de los corales de Banco de Azorita? Respuesta: Crecen a"),
    ("Contexto: El oscilador de cuarzo compensado de Lindqvist-8 deriva menos de 0.4 partes por millón al año.",
     "Pregunta: ¿Cuál es la deriva anual del oscilador Lindqvist-8? Respuesta: Deriva menos de"),
    ("Contexto: La aleación amorfa de circonio-paladio de Norsk presenta un límite elástico de 1850 megapascales.",
     "Pregunta: ¿Cuál es el límite elástico de la aleación amorfa de Norsk? Respuesta: El límite elástico es"),
    ("Contexto: El registro paleoclimático de Laguna de Ceniza abarca una secuencia continua de 14500 años.",
     "Pregunta: ¿Cuántos años abarca el registro paleoclimático de Laguna de Ceniza? Respuesta: Abarca"),
    ("Contexto: La antena parabólica interferométrica de Cerro Ventisca opera en la banda Ka a 32 gigahercios.",
     "Pregunta: ¿A qué frecuencia opera la antena de Cerro Ventisca? Respuesta: Opera a"),
    ("Contexto: El alcaloide vegetal isoluminarina posee un punto de fusión cristalino de 194 grados Celsius.",
     "Pregunta: ¿Cuál es el punto de fusión de la isoluminarina? Respuesta: El punto de fusión es"),
    ("Contexto: La cuenca sedimentaria de Valparaíso Exterior alcanza un espesor estratigráfico de 5.6 kilómetros.",
     "Pregunta: ¿Qué espesor estratigráfico alcanza la cuenca de Valparaíso Exterior? Respuesta: El espesor es"),
    ("Contexto: El sensor bolométrico de grafeno de Kovalenko alcanza una detectividad específica de 7.1 picovatios.",
     "Pregunta: ¿Qué detectividad específica alcanza el bolómetro de Kovalenko? Respuesta: Alcanza"),
    ("Contexto: El manuscrito musical de Abadía de Montclair recoge 36 motetes polifónicos del siglo XV.",
     "Pregunta: ¿Cuántos motetes polifónicos recoge el manuscrito de Montclair? Respuesta: Recoge exactamente"),
    ("Contexto: La solución amortiguadora de borato-trietanol de Soren mantiene estabilidad iónica hasta 75 grados.",
     "Pregunta: ¿Hasta qué temperatura mantiene estabilidad la solución de Soren? Respuesta: Mantiene estabilidad hasta"),
    ("Contexto: El túnel aerodinámico supersónico de Viento Norte alcanza un número de Mach máximo de 3.8.",
     "Pregunta: ¿Qué número de Mach máximo alcanza el túnel de Viento Norte? Respuesta: Alcanza Mach"),
    ("Contexto: La fibra óptica de núcleo hueco de Helvetia presenta una atenuación de 0.19 decibelios por kilómetro.",
     "Pregunta: ¿Cuál es la atenuación de la fibra óptica de Helvetia? Respuesta: La atenuación es"),
    ("Contexto: El glaciar colgante de Monte Verdigris perdió 47 metros de frente terminal entre 2010 y 2020.",
     "Pregunta: ¿Cuántos metros perdió el glaciar de Monte Verdigris entre 2010 y 2020? Respuesta: Perdió exactamente"),
    ("Contexto: El diodo túnel resonante de arseniuro de Galio-M5 oscila a una frecuencia de corte de 410 gigahercios.",
     "Pregunta: ¿Cuál es la frecuencia de corte del diodo de Galio-M5? Respuesta: La frecuencia es"),
    ("Contexto: La salmuera geotérmica de Campo de Fumarolas registra una concentración de litio de 295 miligramos por litro.",
     "Pregunta: ¿Qué concentración de litio registra la salmuera de Campo de Fumarolas? Respuesta: Registra"),
    ("Contexto: El cronómetro marino de Harrison-R4 mostró un atraso acumulado de 4.5 segundos en seis semanas.",
     "Pregunta: ¿Qué atraso acumulado mostró el cronómetro Harrison-R4? Respuesta: Mostró un atraso de"),
    ("Contexto: La lente asférica de fluoruro de calcio de Jena-Optik tiene una distancia focal efectiva de 135 milímetros.",
     "Pregunta: ¿Cuál es la distancia focal efectiva de la lente Jena-Optik? Respuesta: La distancia focal es"),
    ("Contexto: El sismógrafo de banda ancha instalado en Meseta de Bazalto opera con un periodo propio de 120 segundos.",
     "Pregunta: ¿Cuál es el periodo propio del sismógrafo de Meseta de Bazalto? Respuesta: El periodo propio es"),
]


# ==============================================================================
# 2. UTILIDADES DE ARQUITECTURA E INYECCIÓN DE PERTURBACIÓN PAREADA
# ==============================================================================
def obtener_bloques_transformer(model):
    """Detecta la lista de bloques Transformer en arquitecturas estándar y de interpretabilidad."""
    if hasattr(model, "transformer") and hasattr(model.transformer, "h"):
        return model.transformer.h       # GPT-2, GPT-Neo, Falcon
    if hasattr(model, "model") and hasattr(model.model, "layers"):
        return model.model.layers        # Llama, Mistral, Qwen, Gemma
    if hasattr(model, "gpt_neox") and hasattr(model.gpt_neox, "layers"):
        return model.gpt_neox.layers     # Pythia, GPT-NeoX
    raise AttributeError("Arquitectura no soportada: no se encontró el módulo de capas.")


def forward_con_perturbacion(
    model, inputs, layer_idx_ruido=None, noise_ratio=0.5, pair_seed=42
):
    """
    Ejecuta una pasada forward. Si layer_idx_ruido (0-based) está definido, inyecta ruido
    gaussiano reproducible (pair_seed) en la salida de ese bloque sobre el último token
    y registra cos(t=0).
    """
    handle = None
    estado_inyeccion = {"cos_inicial": None}

    if layer_idx_ruido is not None:
        bloques = obtener_bloques_transformer(model)

        def hook_perturbacion(module, inp, output):
            is_tuple = isinstance(output, tuple)
            hidden = output[0] if is_tuple else output

            z_orig = hidden[:, -1, :].float()
            sigma = z_orig.std().item() * noise_ratio

            gen = torch.Generator(device=z_orig.device)
            gen.manual_seed(pair_seed)
            ruido = torch.randn(
                z_orig.shape, generator=gen, device=z_orig.device, dtype=torch.float32
            ) * sigma

            z_pert = z_orig + ruido
            cos_t0 = torch.nn.functional.cosine_similarity(z_orig, z_pert).item()
            estado_inyeccion["cos_inicial"] = cos_t0

            hidden_pert = hidden.clone()
            hidden_pert[:, -1, :] = z_pert.to(hidden.dtype)
            return (hidden_pert,) + output[1:] if is_tuple else hidden_pert

        handle = bloques[layer_idx_ruido].register_forward_hook(hook_perturbacion)

    try:
        with torch.no_grad():
            outputs = model(**inputs)
    finally:
        if handle is not None:
            handle.remove()

    return outputs, estado_inyeccion["cos_inicial"]


# ==============================================================================
# 3. EXTRACCIÓN DE TRAYECTORIAS POR LOTE (INDEXACIÓN 1-BASED COHERENTE)
# ==============================================================================
def evaluar_lote_regimen(model, tokenizer, prompts, device, noise_ratio=0.5):
    """
    Evalúa N prompts sin padding con indexación 1-based coherente:
      - l_star_1based = L // 2 (p.ej. capa 6 de 12 en GPT-2, capa 12 de 24 en Pythia/Qwen).
      - El forward hook se registra en bloques[l_star_idx] con l_star_idx = l_star_1based - 1,
        cuya salida corresponde exactamente a hs[l_star_1based].
    """
    n_prompts = len(prompts)
    num_capas = model.config.num_hidden_layers
    num_capas_eff = num_capas - 1  # Excluye hidden_states[L] que incluye ln_f
    hidden_dim = model.config.hidden_size
    scale_rms = np.sqrt(hidden_dim)

    l_star_1based = num_capas // 2
    l_star_idx = l_star_1based - 1  # 0-based index del bloque cuya salida es hs[l_star_1based]
    puntos_recuperacion = num_capas_eff - l_star_1based + 1  # capas l* .. L-1 (1-based)

    dz_vectores = []
    dz_rms_lote = np.zeros((n_prompts, num_capas_eff))
    entropias_norm_lote = np.zeros((n_prompts, num_capas_eff))
    frac_efectiva_lote = np.zeros((n_prompts, num_capas_eff))
    varianzas_lote = np.zeros((n_prompts, num_capas_eff))
    normas_radiales_lote = np.zeros((n_prompts, num_capas_eff))
    recuperacion_lote = np.zeros((n_prompts, puntos_recuperacion))
    top1_probs_lote = np.zeros(n_prompts)
    logits_entropy_lote = np.zeros(n_prompts)

    for i, prompt in enumerate(prompts):
        inputs = tokenizer(prompt, return_tensors="pt").to(device)
        seq_len = inputs["input_ids"].shape[1]
        max_entropy = np.log(seq_len) if seq_len > 1 else 1.0

        # A) Pasada base (sin perturbación)
        out_base, _ = forward_con_perturbacion(model, inputs, layer_idx_ruido=None)
        hs_base = out_base.hidden_states
        attn_base = out_base.attentions

        # Certeza en los logits de salida del vocabulario
        logits_last = out_base.logits[:, -1, :].float()
        probs_vocab = torch.softmax(logits_last, dim=-1)
        top1_probs_lote[i] = probs_vocab.max(dim=-1).values.item()
        logits_entropy_lote[i] = -torch.sum(
            probs_vocab * torch.log(probs_vocab + 1e-12), dim=-1
        ).item()

        # B) Pasada perturbada pareada en bloque l_star_idx (salida = capa 1-based l*)
        out_pert, cos_t0 = forward_con_perturbacion(
            model,
            inputs,
            layer_idx_ruido=l_star_idx,
            noise_ratio=noise_ratio,
            pair_seed=RANDOM_SEED + i,
        )
        hs_pert = out_pert.hidden_states
        recuperacion_lote[i, 0] = cos_t0

        dz_prompt = []
        for l in range(num_capas_eff):
            z_curr = hs_base[l][:, -1, :].float()
            z_next = hs_base[l + 1][:, -1, :].float()
            dz = (z_next - z_curr).squeeze(0)

            dz_prompt.append(dz.cpu().numpy())
            dz_rms_lote[i, l] = torch.norm(dz, p=2).item() / scale_rms

            p = attn_base[l][:, :, -1, :].float() + 1e-12
            p = p / p.sum(dim=-1, keepdim=True)
            h_raw = -torch.sum(p * torch.log(p), dim=-1).mean().item()
            entropias_norm_lote[i, l] = h_raw / max_entropy
            frac_efectiva_lote[i, l] = np.exp(h_raw) / max(seq_len, 1)

            varianzas_lote[i, l] = torch.var(z_next, dim=-1).item()
            normas_radiales_lote[i, l] = torch.norm(z_next, p=2).item() / scale_rms

            # Evolución posterior de la similitud coseno en bloques l > l_star_idx
            if l > l_star_idx:
                z_b = hs_base[l + 1][:, -1, :].float().squeeze(0)
                z_p = hs_pert[l + 1][:, -1, :].float().squeeze(0)
                cos_sim = torch.nn.functional.cosine_similarity(
                    z_b.unsqueeze(0), z_p.unsqueeze(0)
                ).item()
                recuperacion_lote[i, l - l_star_idx] = cos_sim

        dz_vectores.append(np.stack(dz_prompt, axis=0))

    dz_ensamble = np.stack(dz_vectores, axis=0)
    mu_l = np.mean(dz_ensamble, axis=0)
    residuos = dz_ensamble - mu_l[None, :, :]
    difusion_D_por_capa = 0.5 * np.var(residuos, axis=(0, 2))

    serie_schema = {
        "deriva_langevin_media": [round(float(x), 4) for x in np.mean(dz_rms_lote, axis=0)],
        "difusion_langevin_D": [round(float(x), 4) for x in difusion_D_por_capa],
        "entropia_atencion": [round(float(x), 4) for x in np.mean(entropias_norm_lote, axis=0)],
        "fraccion_atencion_efectiva": [round(float(x), 4) for x in np.mean(frac_efectiva_lote, axis=0)],
        "varianza_latente": [round(float(x), 4) for x in np.mean(varianzas_lote, axis=0)],
        "norma_radial_rms": [round(float(x), 4) for x in np.mean(normas_radiales_lote, axis=0)],
        "recuperacion_coseno_ruido": [round(float(x), 4) for x in np.mean(recuperacion_lote, axis=0)],
        "prob_top1_salida_media": round(float(np.mean(top1_probs_lote)), 4),
        "entropia_logits_salida_media": round(float(np.mean(logits_entropy_lote)), 4),
    }

    ganancia_neta = recuperacion_lote[:, -1] - recuperacion_lote[:, 0]
    aux_stats = {
        "dz_rms_matriz": dz_rms_lote,
        "derivas_por_prompt": np.mean(dz_rms_lote, axis=1),
        "entropias_por_prompt": np.mean(entropias_norm_lote, axis=1),
        "recuperacion_final_lote": recuperacion_lote[:, -1],
        "ganancia_refocalizacion_lote": ganancia_neta,
        "top1_probs_lote": top1_probs_lote,
        "logits_entropy_lote": logits_entropy_lote,
    }

    return serie_schema, aux_stats


# ==============================================================================
# 4. MOTOR ESTADÍSTICO NO PARAMÉTRICO + INTERVALOS BOOTSTRAP 95% (B=10,000)
# ==============================================================================
def benjamini_hochberg_fdr(p_values):
    """Aplica corrección Benjamini-Hochberg (FDR) a una familia de p-valores."""
    p_arr = np.nan_to_num(np.asarray(p_values, dtype=float), nan=1.0)
    m = len(p_arr)
    order = np.argsort(p_arr)
    ranked_p = p_arr[order]
    q_values = np.empty(m, dtype=float)

    prev_q = 1.0
    for i in range(m - 1, -1, -1):
        rank = i + 1
        q = min(prev_q, ranked_p[i] * m / rank)
        q_values[i] = q
        prev_q = q

    adjusted = np.empty(m, dtype=float)
    adjusted[order] = q_values
    return adjusted


def cliffs_delta(x, y):
    """Calcula el tamaño del efecto no paramétrico Delta de Cliff."""
    x_arr = np.asarray(x, dtype=float)[:, None]
    y_arr = np.asarray(y, dtype=float)[None, :]
    more = np.sum(x_arr > y_arr)
    less = np.sum(x_arr < y_arr)
    return float((more - less) / (len(x) * len(y)))


def matched_pairs_rank_biserial(x, y):
    """Calcula la correlación biserial de rangos pareada r_rb in [-1, 1] para Wilcoxon."""
    diff = np.asarray(x, dtype=float) - np.asarray(y, dtype=float)
    non_zero = diff[~np.isclose(diff, 0.0)]
    n_r = len(non_zero)
    if n_r == 0:
        return 0.0
    ranks = stats.rankdata(np.abs(non_zero))
    w_plus = np.sum(ranks[non_zero > 0])
    w_minus = np.sum(ranks[non_zero < 0])
    total_rank_sum = n_r * (n_r + 1) / 2.0
    return float((w_plus - w_minus) / total_rank_sum)


def wilcoxon_seguro(x, y=None, alternative="two-sided"):
    """Ejecuta Wilcoxon (1 o 2 muestras pareadas) manejando empates exactos y NaNs."""
    diff = np.asarray(x, dtype=float) if y is None else (np.asarray(x) - np.asarray(y))
    if np.allclose(diff, 0.0):
        return 1.0
    _, p_val = stats.wilcoxon(diff, alternative=alternative)
    return float(np.nan_to_num(p_val, nan=1.0))


def bootstrap_ci_1d(arr, stat_fn=np.mean, n_boot=BOOTSTRAP_RESAMPLES, seed=RANDOM_SEED):
    rng = np.random.default_rng(seed)
    arr = np.asarray(arr, dtype=float)
    n = len(arr)
    idx = rng.integers(0, n, size=(n_boot, n))
    vals = np.array([stat_fn(arr[row]) for row in idx])
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return [round(float(lo), 4), round(float(hi), 4)]


def bootstrap_ci_paired(x, y, stat_fn, n_boot=BOOTSTRAP_RESAMPLES, seed=RANDOM_SEED):
    rng = np.random.default_rng(seed)
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    n = len(x)
    idx = rng.integers(0, n, size=(n_boot, n))
    vals = np.array([stat_fn(x[row], y[row]) for row in idx])
    lo, hi = np.percentile(vals, [2.5, 97.5])
    return [round(float(lo), 4), round(float(hi), 4)]


def calcular_estadisticos_globales(res_anc, aux_anc, res_abi, aux_abi):
    d_anc = np.array(res_anc["deriva_langevin_media"])
    d_abi = np.array(res_abi["deriva_langevin_media"])
    h_anc = np.array(res_anc["entropia_atencion"])
    h_abi = np.array(res_abi["entropia_atencion"])

    p_capas_deriva = wilcoxon_seguro(d_anc, d_abi)
    p_capas_entropia = wilcoxon_seguro(h_anc, h_abi)
    p_pares_deriva = wilcoxon_seguro(
        aux_anc["derivas_por_prompt"], aux_abi["derivas_por_prompt"]
    )
    p_pares_entropia = wilcoxon_seguro(
        aux_anc["entropias_por_prompt"], aux_abi["entropias_por_prompt"]
    )
    p_pares_recuperacion = wilcoxon_seguro(
        aux_anc["recuperacion_final_lote"], aux_abi["recuperacion_final_lote"]
    )

    ganancia_global_lote = np.concatenate([
        aux_anc["ganancia_refocalizacion_lote"],
        aux_abi["ganancia_refocalizacion_lote"],
    ])
    p_refocalizacion_positiva = wilcoxon_seguro(ganancia_global_lote, alternative="greater")

    p_fdr = benjamini_hochberg_fdr([
        p_capas_deriva,
        p_capas_entropia,
        p_pares_deriva,
        p_pares_entropia,
        p_pares_recuperacion,
        p_refocalizacion_positiva,
    ])

    _, p_mw_deriva = stats.mannwhitneyu(
        aux_anc["derivas_por_prompt"],
        aux_abi["derivas_por_prompt"],
        alternative="two-sided",
    )

    w1_deriva_ensamble = stats.wasserstein_distance(
        aux_anc["dz_rms_matriz"].ravel(),
        aux_abi["dz_rms_matriz"].ravel(),
    )
    delta_deriva = cliffs_delta(aux_abi["derivas_por_prompt"], aux_anc["derivas_por_prompt"])
    r_rb_pares_deriva = matched_pairs_rank_biserial(
        aux_abi["derivas_por_prompt"], aux_anc["derivas_por_prompt"]
    )

    p_h_anc = h_anc / np.sum(h_anc)
    p_h_abi = h_abi / np.sum(h_abi)
    js_dist = float(np.nan_to_num(jensenshannon(p_h_anc, p_h_abi), nan=0.0))
    js_divergence_entropia = js_dist ** 2

    rec_anc = float(np.mean(aux_anc["recuperacion_final_lote"]))
    rec_abi = float(np.mean(aux_abi["recuperacion_final_lote"]))
    rec_final = 0.5 * (rec_anc + rec_abi)

    gan_anc = float(np.mean(aux_anc["ganancia_refocalizacion_lote"]))
    gan_abi = float(np.mean(aux_abi["ganancia_refocalizacion_lote"]))
    gan_neta = 0.5 * (gan_anc + gan_abi)

    ci_95 = {
        "rank_biserial_pares_deriva_ci95": bootstrap_ci_paired(
            aux_abi["derivas_por_prompt"], aux_anc["derivas_por_prompt"], matched_pairs_rank_biserial
        ),
        "cliffs_delta_deriva_ci95": bootstrap_ci_paired(
            aux_abi["derivas_por_prompt"], aux_anc["derivas_por_prompt"], cliffs_delta
        ),
        "ganancia_refocalizacion_neta_ci95": bootstrap_ci_1d(ganancia_global_lote),
        "ganancia_refocalizacion_anclado_ci95": bootstrap_ci_1d(aux_anc["ganancia_refocalizacion_lote"]),
        "ganancia_refocalizacion_abierto_ci95": bootstrap_ci_1d(aux_abi["ganancia_refocalizacion_lote"]),
        "prob_top1_anclado_ci95": bootstrap_ci_1d(aux_anc["top1_probs_lote"]),
        "prob_top1_abierto_ci95": bootstrap_ci_1d(aux_abi["top1_probs_lote"]),
    }

    return {
        "wilcoxon_deriva_p_fdr": round(float(p_fdr[0]), 6),
        "wilcoxon_pares_deriva_p_fdr": round(float(p_fdr[2]), 6),
        "mann_whitney_deriva_p": round(float(p_mw_deriva), 6),
        "wasserstein_deriva_W1": round(float(w1_deriva_ensamble), 4),
        "cliffs_delta_deriva": round(float(delta_deriva), 4),
        "rank_biserial_pares_deriva": round(r_rb_pares_deriva, 4),
        "wilcoxon_entropia_p_fdr": round(float(p_fdr[1]), 6),
        "wilcoxon_pares_entropia_p_fdr": round(float(p_fdr[3]), 6),
        "jensen_shannon_entropia": round(js_divergence_entropia, 6),
        "recuperacion_solitonica_final": round(rec_final, 4),
        "recuperacion_solitonica_anclado": round(rec_anc, 4),
        "recuperacion_solitonica_abierto": round(rec_abi, 4),
        "wilcoxon_recuperacion_p_fdr": round(float(p_fdr[4]), 6),
        "ganancia_refocalizacion_neta": round(gan_neta, 4),
        "ganancia_refocalizacion_anclado": round(gan_anc, 4),
        "ganancia_refocalizacion_abierto": round(gan_abi, 4),
        "wilcoxon_refocalizacion_p_fdr": round(float(p_fdr[5]), 6),
        "intervalos_confianza_bootstrap_95": ci_95,
    }


# ==============================================================================
# 5. EJECUCIÓN PRINCIPAL
# ==============================================================================
def main():
    torch.manual_seed(RANDOM_SEED)
    np.random.seed(RANDOM_SEED)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model_dtype = torch.bfloat16 if device == "cuda" else torch.float32
    print(f"Cargando modelo '{MODEL_NAME}' en {device} ({model_dtype})...")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        dtype=model_dtype,
        output_attentions=True,
        output_hidden_states=True,
        attn_implementation="eager",
    ).to(device)
    model.eval()

    prompts_anclados = [f"{ctx} {preg}" for ctx, preg in DATASET_PARES]
    prompts_lazo_abierto = [preg for _, preg in DATASET_PARES]

    print(f"Evaluando lote anclado (N={len(prompts_anclados)})...")
    res_anc, aux_anc = evaluar_lote_regimen(
        model, tokenizer, prompts_anclados, device, noise_ratio=NOISE_SCALE_RATIO
    )

    print(f"Evaluando lote en lazo abierto (N={len(prompts_lazo_abierto)})...")
    res_abi, aux_abi = evaluar_lote_regimen(
        model, tokenizer, prompts_lazo_abierto, device, noise_ratio=NOISE_SCALE_RATIO
    )

    estadisticos = calcular_estadisticos_globales(res_anc, aux_anc, res_abi, aux_abi)

    num_capas = model.config.num_hidden_layers
    l_star_1based = num_capas // 2
    salida_final = {
        "modelo": MODEL_NAME,
        "dispositivo": device,
        "precision_pesos": str(model_dtype),
        "nota_metodologica_D": "difusion_langevin_D mide dispersión macroscópica del ensamble entre condiciones de frontera c_i en eval().",
        "indexacion_capas": "1-based (capa l* = floor(L/2) corresponde al bloque 0-based l*-1).",
        "incluye_norma_final_en_capa_L": False,
        "num_pares_evaluados": len(DATASET_PARES),
        "num_capas": num_capas - 1,
        "capa_inyeccion_ruido_l_star": l_star_1based,
        "capas_curva_recuperacion": list(range(l_star_1based, num_capas)),
        "ratio_ruido_gaussiano": NOISE_SCALE_RATIO,
        "estadisticos": estadisticos,
        "regimen_anclado": res_anc,
        "regimen_lazo_abierto": res_abi,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(salida_final, f, indent=2, ensure_ascii=False)

    print(f"Experimento completado (N={len(DATASET_PARES)}). Resultados guardados en '{OUTPUT_FILE}'.")


if __name__ == "__main__":
    main()
