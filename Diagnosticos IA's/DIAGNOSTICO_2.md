# Diagnóstico independiente: Reinicios inesperados en PC Gamer
**Analista:** Claude Opus 5.5
**Fuente analizada:** únicamente `CASO_TECNICO_REINICIOS_PC.md`. No se leyó ningún otro diagnóstico.
**Fecha:** 04/11/2026

---

## 0. Resumen ejecutivo

- El fallo es un **reset de hardware a nivel de plataforma**. No es un crash de software: Kernel-Power 41 con `BugcheckCode 0`, no hay minidump, los rieles principales de la fuente se caen (el RGB se apaga 1 s) y el equipo se reenciende solo.
- **Lo más informativo del caso es lo que pasa después del corte.** La placa entra en un bucle de POST sin video, no responde ni al Reset ni a un toque corto del botón de encendido, y solo se recupera con un apagado forzado. Eso indica que la plataforma queda en un **estado anómalo "enclavado"**. Un micro-corte de la red eléctrica no explica bien esto.
- Ya se reemplazaron GPU, PSU, CPU y RAM, y la prueba con UPS no mostró eventos de red. Con eso, **mi principal sospechosa es la placa madre**: su entrega de energía (VRM, conectores, zócalo o slot PCIe) o su secuencia de encendido/firmware.
- Hay hipótesis secundarias que vale la pena descartar porque **cuestan $0**: el SSD en `M2A_CPU`, el cableado del panel frontal/hub SATA y el entorno eléctrico sin tierra.

---

## 1. Lectura técnica de la evidencia clave

### 1.1 La firma del corte
| Observación | Qué significa técnicamente |
| :--- | :--- |
| Pantalla negra instantánea, sin BSOD, sin minidump | El sistema operativo no llegó a enterarse. El corte ocurre por debajo del kernel. |
| Kernel-Power 41, `BugcheckCode 0`, `PowerButtonTimestamp 0` | Apagado no ordenado, sin bugcheck y sin pulsación del botón. Firma clásica de reset por hardware o pérdida de energía. |
| El RGB del hub (alimentado por SATA) se apaga ~1 s | Los **rieles principales de la PSU (12V/5V) se cayeron de verdad**. Es un ciclo completo de PS_ON, no un reset "en caliente". |
| Reencendido automático inmediato | Algo **ordenó volver a encender**. Si la fuente hubiera entrado en protección (OCP/OPP/SCP), lo normal es que quede bloqueada en apagado. Si se hubiera cortado la red con "AC Back = Off", el equipo quedaría apagado. Esto apunta a que **la placa/CPU inició el ciclo**. En AMD, un error fatal de plataforma (MCE fatal / "sync flood") produce justamente un reset completo instantáneo sin BSOD. |

### 1.2 El bucle post-corte (la pista más valiosa)
- Ventiladores al 100 % y en color naranja por defecto: el controlador de la placa (Super I/O/EC) está en estado por defecto, la BIOS todavía no lo programó.
- Ciclos de ~10 s: la placa intenta arrancar, no completa la inicialización (sin video) y se reinicia sola. Así actúa Gigabyte cuando falla un intento de POST, típicamente en el entrenamiento de memoria o la inicialización de CPU/VRM.
- **Ni el Reset ni un toque corto tienen efecto**, y solo un apagado forzado largo (S5) seguido de un encendido limpio lo resuelve.

**Interpretación:** el evento que causa el corte deja algo **dentro del dominio de energía de la placa** en un estado inválido que sobrevive a los reintentos automáticos (ciclos cortos) y se limpia con un apagado completo. Un problema 100 % externo, como un micro-corte o un pico de red, debería dar uno de dos resultados:
- (a) el equipo queda apagado,
- (b) el equipo reinicia y hace POST normalmente.

El bucle "enclavado" es mucho más compatible con un **defecto o estado anómalo en la placa** (secuencia de encendido, controlador VRM, entrenamiento de memoria/SoC) o en un componente que la placa inicializa.

### 1.3 Correlación con la carga
- Más carga trae más fallos: Forza RT y Assetto CSP fallan mucho, Rocket League a veces, la oficina casi nunca. Es típico de un fallo de **entrega de energía o de integridad eléctrica**: más corriente por el VRM, el slot PCIe y los conectores implica más caída de tensión, más ruido y más temperatura local.
- **Pero** también falla con 150–200 W (Rocket League) y hay noches enteras sin fallos. Eso descarta una simple "falta de potencia" o un problema térmico lineal. Encaja mejor con un **defecto intermitente** (soldadura fría, contacto marginal, capacitor degradado, microfisura en una pista) cuya probabilidad de manifestarse sube con la corriente y la temperatura, pero que no es determinista.

### 1.4 Prueba con la UPS (más importante de lo que parece)
- La APC Easy UPS es **interactiva (line-interactive) con AVR**. Corrige subtensiones y sobretensiones sin pasar a batería. Si la red tuviera un corte o hundimiento lo bastante grande como para tumbar una PSU 80+ Gold con PFC activo, la UPS pasaría a batería (y pitaría) o lo corregiría con el AVR.
- La PC se reinició con la **misma firma** y la UPS **no registró nada**.
- Conclusión: hace **muy improbable** que la causa sean cortes, hundimientos o sobretensiones lentas de la red. **No descarta del todo** el ruido de modo común o los transitorios rápidos ligados a la falta de tierra (la UPS interactiva filtra solo en parte).

### 1.5 Registros históricos
- `0xc0000005` en varias aplicaciones, BugCheck `0x3D`, crash de `amdxx64.dll` y advertencias WHEA de bus/controlador de memoria. Ese patrón es típico de **corrupción de datos en el subsistema de memoria/fabric** (RAM, IMC/SoC, voltaje VSOC/VDIMM que entrega la placa, contacto del zócalo).
- **Matiz crítico:** el reporte no aclara si estos errores son **anteriores o posteriores** al RMA del CPU.
  - Si son anteriores, el CPU viejo pudo haber sido una causa paralela y los reinicios actuales serían otro problema.
  - Si siguen apareciendo **con el CPU nuevo y con RAM prestada**, el denominador común vuelve a ser la **placa**.
- Los mensajes de WattMan ("configuración restablecida") y de Wallpaper Engine (modo seguro) son **consecuencias** de cualquier apagado no limpio. **No prueban** un fallo de GPU.
- Bluetooth con Código 43 esporádico (chip integrado en la placa): por sí solo es evidencia débil, porque los módulos Intel BT son caprichosos. Aun así, **suma** a la idea de inestabilidad de alimentación o del USB interno de la placa.

### 1.6 Lógica de eliminación por sustitución
| Componente | ¿Sustituido? | Peso como sospechoso |
| :--- | :--- | :--- |
| GPU | Sí (2 modelos distintos) | Bajo |
| PSU | Sí (genérica → DeepCool 850W Gold ATX 3.1) | Bajo |
| CPU | Sí (RMA, nuevo) | Bajo |
| RAM | Sí (prestada + 3 frecuencias) | Bajo |
| Instalación de la habitación | Parcial (térmica nueva, otro enchufe, UPS) | Bajo-medio |
| **Placa madre** | **Nunca** | **Alto** |
| **SSD M.2** | **Nunca** | Medio-bajo |
| **Gabinete, botón Reset/panel frontal, hub SATA de ventiladores, disipador, standoffs** | **Nunca** (el reporte no lo menciona) | Bajo-medio, se descarta gratis |
| **Instalación de Windows / configuración BIOS** | Parcial | Bajo |

---

## 2. Hipótesis ordenadas por probabilidad

### Hipótesis 1: Placa madre defectuosa (≈ 45 %)
**Subvariantes:** VRM de CPU/SoC con algún componente degradado (capacitores, power stages o controlador), contacto marginal en el **conector de 24 pines o EPS de 8 pines** del lado de la placa, **slot PCIe x16** (le entrega hasta 75 W a la GPU a través del 24 pines), zócalo AM4 o pistas de memoria, o firmware/secuencia de encendido (Super I/O/EC).

**A favor:**
- Es el único componente "activo" importante que sobrevivió a todas las sustituciones con **fallo idéntico**.
- El reset con ciclo de PS_ON y reencendido automático es compatible con que la placa detecte un fallo (por ejemplo, el controlador VRM señaliza una falla o un error fatal de plataforma) y reinicie.
- El **bucle de POST enclavado** que solo se limpia con apagado completo apunta a la placa o a su secuencia de encendido.
- Correlación con carga sin patrón temporal: típica de un defecto intermitente en la entrega de energía.
- Errores de memoria/WHEA que habrían persistido con distintas RAM (por confirmar con el CPU nuevo).
- Historia plausible: un año con una **fuente genérica** (peor regulación y ripple, protecciones dudosas) pudo degradar el VRM o los capacitores de la placa. Eso explicaría por qué empezó "de golpe" después de un año y por qué cambiar la fuente no lo arregló: el daño ya estaba hecho.

**En contra:**
- Falla también con carga moderada (Rocket League). Para un VRM sano con un 5800XT en gaming, esa carga es baja. Esto obliga a pensar en un **defecto** y no en un VRM simplemente "chico".
- Las temperaturas de CPU/GPU son normales, aunque **no se reporta la temperatura del VRM (MOS)** ni del chipset.
- Bajar el VCore a 1.1 V y desactivar PBO (que alivia el VRM de CPU) no cambió nada. Esto reduce algo la variante "VRM de Vcore sobreexigido", pero **no** las variantes de conector, SoC, slot PCIe o firmware.

### Hipótesis 2: Error fatal de PCIe originado en el SSD o en la ruta PCIe del CPU (≈ 15 %)
El Samsung 990 EVO Plus está en `M2A_CPU` (líneas PCIe directas del CPU), **sin disipador**, entre el cooler y una RX 6800 XT que tira calor justo encima. En plataformas AMD, un error PCIe no corregible puede escalar a un **reset completo sin BSOD**.

**A favor:**
- Es el otro componente original.
- La carga alta coincide con más calor sobre el SSD y con streaming de assets (Forza, Assetto con CSP cargan mucho desde disco).
- Algunos crashes `0xc0000005` podrían relacionarse con lecturas corruptas.

**En contra:**
- El bucle post-corte es **sin video**. Un SSD colgado suele trabar el POST **después** del logo o en la detección de almacenamiento, no antes del video. Esto le resta bastante peso.
- Un SSD que se cae del bus suele generar BSOD (`KERNEL_DATA_INPAGE_ERROR`, `CRITICAL_PROCESS_DIED`) más que un reset en seco.
- Forzar PCIe Gen 3 no cambió nada, aunque **no está claro si ese ajuste afectó al M.2 o solo al slot x16**.

### Hipótesis 3: Entorno eléctrico (sin tierra, derivación antigua, ruido de modo común) (≈ 12 %)
**A favor:**
- Sin puesta a tierra, el filtro EMI de la PSU (capacitores Y) no tiene a dónde derivar el ruido. De ahí el **cosquilleo en el chasis**: la carcasa queda flotando a una fracción de la tensión de red.
- Los periféricos interconectados por HDMI/DP/USB, cada uno con su propia fuente flotante, generan diferencias de potencial y corrientes de modo común por las masas de señal.
- La instalación es antigua y tiene una derivación independiente. Un neutro flojo o en mal estado es posible.

**En contra (con peso alto):**
- **UPS con AVR sin ningún evento** en un reinicio idéntico.
- Otro tomacorriente, térmica nueva, PS5 y segundo monitor desconectados: mismo fallo.
- Dos PSU distintas, con PFC activo y rango amplio, fallan igual.
- El **bucle de POST enclavado** no es lo que se espera de un disturbio externo.
- El ruido de red no suele correlacionar tan claramente con la carga **interna** de la GPU/CPU.

> [!WARNING]
> Aunque no sea la causa, **la falta de tierra es un problema de seguridad personal** (el cosquilleo lo demuestra) y degrada la inmunidad al ruido de todo el equipo. Hay que corregirla con un electricista matriculado. **Nunca** puentees tierra con neutro ni uses cañerías como tierra.

### Hipótesis 4: Elementos internos nunca cambiados: panel frontal, botón Reset, hub SATA, cortocircuitos mecánicos (≈ 10 %)
- **Botón/cable de Reset del gabinete:** la línea de reset es una señal de alta impedancia. Con el chasis flotante y ruido, o con un pulsador defectuoso, un pulso espurio produce un **reset instantáneo sin BSOD**, y una línea "pegada" o ruidosa podría mantener el equipo en un **bucle sin video** que no responde al Reset. Es poco probable que explique la correlación con la carga, pero **descartarlo cuesta 0 y lleva 1 minuto**.
- **Hub de 7 ventiladores + ARGB alimentado por SATA:** los hubs baratos pueden tener cortos intermitentes, mala conexión SATA o devolver 5 V al header ARGB de la placa. Los ventiladores aceleran con la carga y piden más corriente.
- **Standoffs/tornillos:** un separador de más bajo la placa o un tornillo suelto puede causar cortos intermitentes que dependen de la temperatura y la dilatación.
- **Presión del cooler:** un ID-Cooling apretado en exceso o de forma despareja flexiona la placa y puede causar contacto marginal en zócalo o memoria. Eso explicaría los errores de memoria.

### Hipótesis 5: Configuración BIOS o firmware residual (≈ 8 %)
- **VCore fijo a 1.1 V:** si se fijó **sin bajar el multiplicador**, un 5800XT (boost de hasta ~4.8 GHz) queda **subvoltado** e inestable. Esto añade fallos propios y contamina las pruebas.
- Una BIOS con configuración corrupta o restos de perfiles (XMP/PBO/curvas) que nunca se limpió con un **Clear CMOS completo** (sacando la pila).
- La BIOS F7 podría no ser la última estable para la **rev. 1.3**.
- **A favor:** no cuesta nada descartarla. **En contra:** el fallo existía **antes** de tocar esos ajustes.

### Hipótesis 6: Transitorios de la GPU y protección de la fuente (≈ 7 %)
- Las Radeon RDNA2 tienen picos transitorios de milisegundos muy altos.
- **En contra:** la PSU ATX 3.1 de 850 W está diseñada para eso, la GPU anterior también fallaba, falla con cargas bajas y el reencendido automático no es típico de un OPP/OCP con bloqueo.

### Hipótesis 7: Software, drivers o Windows (≈ 3 %)
- Ningún driver puede provocar un ciclo de PS_ON con un bucle de POST enclavado. Los crashes de aplicaciones son **síntoma**, no causa.

---

## 3. Conclusión y veredicto personal

**Mi veredicto: la causa raíz más probable es la placa madre Gigabyte B550M Aorus Elite AX**, en concreto un defecto intermitente en su **entrega de energía o en su secuencia de encendido**: VRM del CPU/SoC, conectores de 24/8 pines del lado de la placa, alimentación del slot PCIe o zócalo. Es posible que lo haya degradado el año de uso con la fuente genérica.

**Por qué:**
1. Es el único componente activo mayor que sobrevivió a **todas** las sustituciones con un fallo **idéntico**.
2. La firma (ciclo de rieles, reencendido automático y **bucle de POST sin video que solo se limpia con apagado completo**) describe un sistema donde **la placa queda en un estado anómalo**, no un evento de red externo.
3. La prueba con UPS/AVR, el otro enchufe y la térmica nueva bajan mucho la probabilidad de una causa externa.
4. El patrón de carga con aleatoriedad encaja con un **defecto físico intermitente** sensible a corriente y temperatura.

**Segundo candidato que no ignoraría:** el SSD en `M2A_CPU` sin disipador. Descartarlo es gratis: moverlo al slot del chipset o arrancar desde otra unidad.

> [!IMPORTANT]
> Antes de comprar nada: si la placa sigue en garantía (Gigabyte suele dar 3 años según la región), la salida natural es el **RMA de la placa**, una vez confirmado con la prueba de oro de la sección 5.

---

## 4. Preguntas de refinamiento

**Sobre la cronología**
1. Los registros de `0xc0000005`, BugCheck `0x3D` y WHEA, ¿son **anteriores o posteriores** al RMA del CPU? ¿Con el CPU nuevo siguen apareciendo crashes de aplicaciones o WHEA?
2. ¿Qué CPU tenías originalmente (modelo exacto)? ¿AMD te dio algún diagnóstico del RMA?
3. Cuando empezaron los reinicios, después del año sin fallos, ¿coincidió con algo? Por ejemplo: tormenta o apagón, actualización de BIOS o Windows, agregar el hub de ventiladores, mudanza, conectar la PS5 o el volante, cambio de gabinete.
4. Con la fuente genérica, ¿hubo algún apagón, olor a quemado o ruido raro?

**Sobre el comportamiento post-corte**
5. ¿Tu placa tiene **LEDs de diagnóstico (CPU / DRAM / VGA / BOOT)** cerca del conector de 24 pines? Si los tiene, **¿cuál queda encendido durante el bucle?** (Es el dato más valioso que podés conseguir).
6. ¿Probaste mantener el botón **4–5 segundos** en vez de 10? ¿Apaga igual?
7. ¿Qué valor tiene **"AC BACK"** en la BIOS (Always Off / Memory / Always On)? ¿Y **ErP**?
8. ¿Alguna vez, después de un corte, la BIOS mostró un mensaje del tipo "boot failure / loaded default settings"?

**Sobre los registros**
9. Inmediatamente después de cada Kernel-Power 41, ¿aparece en el registro **Sistema** algún evento **WHEA-Logger (ID 1, 17, 18, 19 o 47)** con la misma fecha y hora o pocos segundos después? Si aparece, ¿qué dice en *"Tipo de error"* y *"Componente"* (Processor Core / Bus-Interconnect / PCI Express Root Port, etc.)?
10. ¿Qué detalla el **Evento 20 de Kernel-WHEA** (fecha, tipo de error, origen)?

**Sobre las pruebas ya hechas**
11. Al fijar el VCore a 1.1 V, ¿fijaste también el **multiplicador/frecuencia**? ¿Hiciste alguna vez un **Clear CMOS sacando la pila** varios minutos y probaste con **Optimized Defaults puros**?
12. Al forzar PCIe Gen 3, ¿el ajuste aplicaba **también al M.2** o solo al slot de la GPU?
13. ¿Probaste con **un solo módulo de RAM**, alternando slots (A2 / B2)? ¿Corriste **MemTest86, TestMem5 u OCCT Memory** y con qué resultado?
14. ¿La GPU 6800 XT o la PSU nueva se probaron **en otra PC** durante horas?
15. ¿Alguna vez **sacaste la placa del gabinete**? ¿Revisaste los standoffs?
16. ¿El hub SATA de ventiladores tiene cable conectado a un header **ARGB o de ventilador de la placa** además del SATA?
17. ¿Revisaste el **conector de 24 pines y el EPS de 8 pines** (en ambos extremos) en busca de pines oscurecidos, derretidos o flojos?
18. ¿Conoces la **temperatura del SSD** y del **VRM (MOS)** en juego? ¿Qué firmware tiene el SSD (Samsung Magician)?
19. ¿Reinstalaste Windows limpio **después** del RMA del CPU?
20. ¿Alguna vez usaste la PC en **otra casa** u otra instalación eléctrica?
21. En la sesión con UPS, ¿cuánto tiempo jugaste y cuántos cortes hubo? ¿Fue una sola sesión?

---

## 5. Prueba de oro recomendada: "transplante de entorno" con telemetría

**Objetivo:** partir el problema en dos (**dentro de la torre** vs **fuera de la torre**) con costo cero, cambiando **una sola variable**: el entorno eléctrico.

### Preparación (en casa, 15 minutos)
1. Instalá **HWiNFO64** → modo *Sensors-only* → activá **Logging** a CSV cada **1000–2000 ms**. Guardá el archivo en el SSD. Las últimas filas antes del corte quedan registradas. Las columnas clave:
   - CPU: VCore, VSOC, PPT/TDC/EDC, temperatura **VRM MOS**, temperatura del chipset.
   - "+12V" de la placa (no es exacto, pero sirve como tendencia).
   - GPU: potencia total, hotspot, VDDC.
   - **Temperaturas del SSD** (Drive Temperature 1/2).
   - Contador de **errores WHEA** (HWiNFO lo muestra).
2. No cambies ninguna otra configuración (BIOS, slots, hub, cables). La torre tiene que ir **tal cual**.

### Ejecución
1. Llevá **solo la torre** a una casa con **instalación moderna y puesta a tierra verificada** (enchufe de 3 patas con tierra real; idealmente comprobala con un tester).
2. Conectá solo monitor, teclado y mouse. Sin zapatillas compartidas con otros equipos de alto consumo.
3. Jugá **las mismas cargas gatillo**: Assetto Corsa + CSP al máximo y/o Forza Horizon con RT al máximo.
4. **Duración mínima:** 4–6 h de carga pesada en total, idealmente en **dos sesiones de días distintos** (el fallo tiene "noches buenas" y "noches malas").

### Interpretación
| Resultado | Conclusión | Siguiente paso |
| :--- | :--- | :--- |
| **Se reinicia con la misma firma** (corte, reencendido, bucle) | Se descarta la instalación de tu casa. Con GPU, CPU, RAM y PSU ya sustituidas, **el problema está dentro de la torre: placa (más probable) o SSD/accesorios internos**. | (a) Revisá el CSV de HWiNFO: ¿el VSOC o el VCore caen antes del corte? ¿Cuál es la temperatura del VRM y del SSD? (b) Arrancá desde otra unidad o mové el SSD a `M2B_SB` para excluirlo. (c) Si persiste, **RMA de la placa** o prueba con una placa AM4 prestada. |
| **No se reinicia en 4–6 h** de carga en las que en casa esperarías varios cortes | Evidencia fuerte de una causa **en el entorno eléctrico de tu casa** (tierra, neutro, derivación antigua, ruido de modo común). | Electricista: puesta a tierra (jabalina), revisión de neutro y derivación, medición de tensión bajo carga. Como paliativo, una UPS **online de doble conversión** del tamaño adecuado. |

> [!NOTE]
> Por qué es "de oro": es la **única prueba gratuita** que separa de una vez si el problema es interno o externo, que es justamente la pregunta abierta del reporte. Todo lo demás ya se sustituyó.

### Descartes gratuitos que podés hacer HOY en casa (en paralelo o mientras organizás la prueba)
Hacelos **de a uno**, para saber cuál cambió algo:
1. **Visor de eventos:** después del próximo corte, filtrá *Sistema* por origen **WHEA-Logger** y anotá cualquier evento cercano al Kernel-Power 41 (pregunta 9).
2. **LEDs de diagnóstico:** si la placa los tiene, en el próximo bucle anotá cuál queda fijo (pregunta 5).
3. **Desconectá el cable RESET SW** del header F_PANEL. Encendé solo con el botón de power.
4. **Clear CMOS real** (pila afuera 5 minutos) → Optimized Defaults → **sin XMP, sin VCore fijo**. Probá así.
5. **Inspección visual** de los conectores de 24 pines y EPS de 8 pines en ambos extremos.
6. **SSD:** CrystalDiskInfo (salud y errores), Samsung Magician (firmware) y temperatura en HWiNFO. Si es posible, **movelo a `M2B_SB`** (slot del chipset).
7. **Hub SATA de ventiladores:** para una sesión, conectá 2–3 ventiladores directo a los headers de la placa y desconectá el hub.

---

## 6. Tabla final de probabilidades

| # | Hipótesis | Probabilidad estimada | Costo de descarte |
| :--- | :--- | :---: | :--- |
| 1 | Placa madre (VRM, conectores, slot PCIe, zócalo, secuencia de encendido) | **~45 %** | Prueba de oro + RMA |
| 2 | SSD / error fatal PCIe en `M2A_CPU` | ~15 % | $0 (mover de slot / otra unidad) |
| 3 | Entorno eléctrico (tierra, neutro, ruido) | ~12 % | $0 (prueba de oro) |
| 4 | Panel frontal / Reset / hub SATA / cortos mecánicos | ~10 % | $0 |
| 5 | Configuración BIOS / firmware residual | ~8 % | $0 (Clear CMOS) |
| 6 | Transitorios GPU + protección PSU | ~7 % | $0 (telemetría) |
| 7 | Software / Windows | ~3 % | — |

*Estas probabilidades son estimaciones de criterio técnico basadas solo en la información del reporte. Se ajustarán con las respuestas a la sección 4.*

