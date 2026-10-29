# 🚀 Plan de Migración a DDR5 (AM5) y Comparativa de Builds

Documento técnico que compara la **Build Actual (AM4 DDR4)** frente a la **Build Sugerida (AM5 DDR5)**, respondiendo a la viabilidad de la plataforma, el problema de apagados por energía sin tierra y el plan de reutilización.

---

## ⚖️ 1. Cuadro Comparativo: Build Actual vs. Build Sugerida

| Componente | Build Actual (AM4 DDR4) | Build Sugerida (AM5 DDR5) | Cambio Requerido | Impacto Técnico / Mejora |
| :--- | :--- | :--- | :---: | :--- |
| **Plataforma / Socket** | **Socket AM4** (Fin de ciclo) | **Socket AM5** (Vigente hasta 2027+) | 🔄 **Obligatorio** | Mayor longevidad, soporte para Zen 4, Zen 5 y futuras generaciones. |
| **Procesador (CPU)** | **Ryzen 7 5800XT** (8C/16T, Zen 3, 4.8 GHz) | **Ryzen 7 7700** (8C/16T, Zen 4, 5.3 GHz) | 🔄 **Obligatorio** | +25% IPC, frecuencias más altas, arquitectura de 5nm, menor consumo (65W TDP vs 105W). |
| **Placa Madre** | **Gigabyte B550M Aorus Elite AX** (DDR4, PCIe 4.0) | **Gigabyte B650M Aorus Elite AX** (DDR5, PCIe 5.0) | 🔄 **Obligatorio** | VRM de 12+2+2 fases, slot M.2 PCIe 5.0, disipadores reforzados y soporte DDR5 nativo. |
| **Memoria RAM** | **32GB DDR4 3600MHz CL18** (Silicon Power Zenith) | **32GB DDR5 6000MHz CL30** (AMD EXPO) | 🔄 **Obligatorio** | Casi el doble de ancho de banda (48 GB/s vs ~28 GB/s) en el punto óptimo de latencia AM5. |
| **Tarjeta Gráfica (GPU)** | **AMD Radeon RX 6800 XT** (16 GB GDDR6) | **AMD Radeon RX 6800 XT** (16 GB GDDR6) | 🟢 **100% Reutilizado** | Cero costo adicional. Rinde incluso más en AM5 al eliminar cuellos de botella del procesador. |
| **Fuente de Poder (PSU)** | **DeepCool PN850M 80+ Gold** (850W ATX 3.1) | **DeepCool PN850M 80+ Gold** (850W ATX 3.1) | 🟢 **100% Reutilizado** | Fuente de gama alta sobrada de capacidad y con protecciones de última generación. |
| **Almacenamiento (SSD)** | **Samsung 990 EVO Plus** (PCIe 4.0 x4) | **Samsung 990 EVO Plus** (PCIe 4.0 x4) | 🟢 **100% Reutilizado** | Funciona de inmediato a su máxima velocidad de 7.250 MB/s. |
| **Gabinete (Case)** | **Gigabyte C102 Glass Mesh** | **Gigabyte C102 Glass Mesh** | 🟢 **100% Reutilizado** | Mantiene formato Micro-ATX / ATX y excelente flujo frontal de malla. |
| **Refrigeración CPU** | **ID-Cooling SE-214-XT Black** | **ID-Cooling SE-214-XT Black** | 🟢 **100% Reutilizado** | El anclaje AM4 es idéntico a AM5. Como el Ryzen 7 7700 consume solo 65W, trabajará más fresco aún. |
| **Ventiladores Chasis** | **7x Fans (3 IN / 3 OUT / 1 OUT)** | **7x Fans (3 IN / 3 OUT / 1 OUT)** | 🟢 **100% Reutilizado** | Mismo esquema de refrigeración. |

---

## 🧠 2. Opinión y Análisis Técnico: ¿Subir a DDR5 o comprar una Motherboard High-End AM4?

### ❌ ¿Por qué NO conviene comprar una Motherboard AM4 High-End?
Tu sospecha es **100% acertada**. Comprar hoy una motherboard AM4 de gama alta (tipo X570 o B550 cara de $180-$250 USD) es un **callejón sin salida económico y técnico**:
1. **Socket AM4 llegó al techo:** No saldrán procesadores más potentes en esta plataforma. El 5800XT ya es prácticamente el tope de gama en 8 núcleos para AM4.
2. **Inversión muerta:** Si gastas en una placa madre AM4 para mantener tus componentes actuales, te quedas atrapado en DDR4 y en una arquitectura que ya no tiene futuro de actualización.
3. **El procesador NO soporta DDR5:** El controlador de memoria interno del Ryzen 7 5800XT está fabricado físicamente solo para DDR4. **No existe ninguna placa madre en el mundo que combine un Ryzen 5000 con DDR5**. Subir a DDR5 obliga sí o sí a cambiar el "combo" (CPU + Mother + RAM).

### ✅ La decisión inteligente: Salto a AM5 (DDR5)
Si tu motherboard actual sufrió algún daño eléctrico, es el momento perfecto para **dar el salto a AM5** porque:
* Solo tienes que renovar **3 componentes (CPU, Motherboard y RAM)**.
* **Reutilizas el 70% de tu PC:** Conservas tu placa de video RX 6800 XT, tu fuente de 850W Gold, tu SSD Samsung 990 EVO Plus, tu gabinete y tu cooler.
* **Recuperas dinero:** Puedes vender tu Ryzen 7 5800XT y tus 32GB DDR4 Silicon Power en el mercado de usados para financiar una buena parte del combo nuevo.

---

## ⚡ 3. El Problema Crítico: Apagados y Electricidad Sin Tierra

> [!CAUTION]
> **ADVERTENCIA FUNDAMENTAL DE SEGURIDAD ELÉCTRICA:**  
> Si tu casa **no tiene conexión a tierra** o tiene fluctuaciones de tensión, **comprar componentes nuevos NO solucionará el problema de raíz** y pondrás en peligro el nuevo hardware AM5.

### ¿Por qué se apaga la PC actualmente?
1. **Disparo de protecciones de la DeepCool PN850M:**  
   La fuente DeepCool PN850M cuenta con protecciones avanzadas: **OVP** (sobrevoltaje), **UVP** (bajo voltaje) y **SCP** (cortocircuito). Si la red eléctrica tiene una caída repentina de tensión (*brownout*) o un pico inductivo (por motores de heladeras, aires acondicionados, etc.), la fuente se **autoapaga instantáneamente** para evitar que se quemen los componentes.
2. **Voltaje flotante en el chasis:**  
   Al no haber tierra física, la masa metálica del gabinete acumula cargas estáticas o voltajes parásitos (muchas veces da un ligero cosquilleo al tocarlo descalzo). Esto genera interferencias electromagnéticas que pueden volver inestables las líneas de señal de la motherboard o reiniciar el equipo.
3. **Temperatura del CPU:**  
   Verifica que los apagados no sean por temperatura del 5800XT (si supera los 95°C el procesador se apaga solo por seguridad térmica).

### ¿Qué debes hacer antes o durante la migración?
* **Poner una Jabalina de Tierra:** La solución definitiva es hacer instalar una jabalina a tierra con un electricista matriculado para la toma de la PC.
* **Comprar un UPS Interactivo con AVR (Regulación Automática de Voltaje):**  
  Un UPS de **1000VA a 1500VA** (marcas reconocidas como *APC*, *Eaton* o *Forza*) estabiliza la corriente, filtra ruidos eléctricos y suministra batería ante microcortes, evitando que la fuente de la PC se apague bruscamente.
