# Reporte Técnico de Fallo: Reinicios Inesperados en PC Gamer (Para Diagnóstico Independiente)

Este documento recopila de forma estrictamente fáctica todos los componentes, el historial completo de piezas sustituidas, las pruebas de software/BIOS/electricidad realizadas, los registros crudos del Visor de Eventos de Windows (tanto recientes como históricos) y la correlación del fallo con la carga de trabajo, **sin asumir conclusiones preconcebidas**, para su evaluación y diagnóstico independiente.

---

## 1. Especificaciones de Hardware Actuales

* **Procesador (CPU):** AMD Ryzen 7 5800XT (8 núcleos / 16 hilos, Socket AM4). **Unidad nueva cambiada por RMA de AMD.**
* **Placa Madre (Motherboard):** Gigabyte B550M Aorus Elite AX (rev. 1.3, BIOS F7, Wi-Fi 6E + Bluetooth). **Pieza original, nunca cambiada.**
* **Tarjeta Gráfica (GPU):** AMD Radeon RX 6800 XT (16 GB GDDR6). Conectada con dos (2) cables PCIe individuales e independientes provenientes de la fuente.
* **Memoria RAM:** Silicon Power Zenith RGB DDR4 32GB (2x16GB) 3600MHz CL18 (en ranuras Dual Channel).
* **Fuente de Poder (PSU):** DeepCool PN850M (850W, certificación 80 Plus Gold, estándar ATX 3.1 / PCIe 5.1).
* **Almacenamiento:** SSD Samsung 990 EVO Plus NVMe M.2 PCIe 4.0. **Pieza original, nunca cambiada.**
* **Refrigeración CPU:** ID-Cooling SE-214-XT Black.
* **Gabinete y ventilación:** Gigabyte C102 Glass Mesh con 7 ventiladores de 120 mm.
* **Sistema Operativo:** Windows 11 Pro 64-bit.

---

## 2. Historial de Componentes: Qué se cambió y qué sigue original

El equipo funcionó sin fallos durante aproximadamente 1 año con su configuración inicial (procesador AM4, placa de video RX 5700 XT y una fuente de poder genérica/inferior). Al cabo de ese año comenzaron los reinicios.

A lo largo de los meses, el usuario fue reemplazando y probando componentes para descartar culpables:

| Componente | Estado en la PC | Historial de pruebas y sustituciones |
| :--- | :--- | :--- |
| **Tarjeta Gráfica (GPU)** | **Cambiada** | Se cambió de la RX 5700 XT original a una RX 6800 XT nueva de 16GB. El fallo persistió idéntico. |
| **Fuente de Poder (PSU)** | **Cambiada** | Se cambió de una fuente inferior a una DeepCool PN850M 850W Gold (ATX 3.1). El fallo persistió idéntico. |
| **Procesador (CPU)** | **Nuevo (RMA)** | El usuario envió el procesador a garantía (RMA). AMD aprobó la solicitud y le entregó un Ryzen 7 5800XT nuevo. El fallo persistió idéntico. |
| **Memoria RAM** | **Probada con otra** | Además de probar las memorias propias, se colocaron **módulos de RAM prestados de otra PC**. El equipo se apagó de la misma forma. |
| **Placa Madre (Mother)** | **ORIGINAL** | **Nunca se cambió.** Es la Gigabyte B550M Aorus Elite AX original. |
| **SSD M.2** | **ORIGINAL** | **Nunca se cambió.** Es el Samsung 990 EVO Plus original. |

---

## 3. Comportamiento Exacto del Fallo (El "Segundo a Segundo")

1. **El corte súbito:** 
   * La pantalla se apaga a negro de forma instantánea.
   * La iluminación RGB de toda la máquina se apaga por 1 segundo.
2. **Reinicio automático y bucle de ventiladores:**
   * La máquina enciende sola de inmediato.
   * Los ventiladores se iluminan en color naranja (color por defecto al arranque) y aceleran al 100%.
   * A los ~10 segundos, los ventiladores desaceleran brevemente y vuelven a acelerar, quedando en un bucle repetitivo de reinicio a nivel de BIOS/POST.
   * No hay salida de video (el monitor no detecta señal). En este bucle la PC no llega a iniciar Windows.
3. **El desbloqueo obligatorio (10 segundos):**
   * La máquina no logra salir por sí misma de ese bucle de reinicios.
   * Para volver a usarla, el usuario debe mantener presionado el botón físico de encendido del gabinete durante **10 segundos** (apagado forzado en frío).
   * Al encenderla nuevamente tras ese apagado total, la PC arranca con total normalidad al primer intento, da video al instante y carga Windows.

---

## 4. Correlación Directa con la Carga de Trabajo (CPU / GPU)

La exigencia gráfica y de procesamiento altera de forma drástica la frecuencia de los reinicios:

* **Trabajo de oficina / Productividad (Carga mínima):** Revisando tickets de soporte, navegación web con múltiples pestañas abiertas y uso general de escritorio, **es extremadamente raro que se apague**.
* **Juegos de bajo consumo (Carga media-baja):** En juegos como *Rocket League* o *CS* con FPS limitados (consumo aproximado de la PC: 150W - 200W), los apagones ocurren de forma esporádica.
* **Juegos de alta exigencia (Carga máxima):** 
  * Jugando *Assetto Corsa con Custom Shaders Patch (CSP)* con ajustes gráficos al máximo, la PC se apagó **5 veces en un lapso de 2 horas**.
  * En *Forza Horizon* con Ray Tracing al máximo (consumo estimado de la PC: 400W - 450W), los reinicios ocurren con frecuencia constante.
* **Ausencia de patrón temporal fijo (Comportamiento errático):**
  * El fallo **no sigue un patrón de tiempo constante**. Si fuese un problema de recalentamiento o fatiga térmica, la máquina se apagaría de forma predecible cada vez tras X minutos de juego sostenido (ej. siempre a los 15 o 20 minutos).
  * En cambio, el comportamiento es aleatorio: hay noches donde se apaga en ráfagas sucesivas (como los 5 reinicios en 2 horas), mientras que en otras noches el usuario puede correr carreras continuas de más de 1 hora en *Assetto Corsa* sin un solo corte, cambiar a otro juego y usar la PC toda la noche con 100% de estabilidad bajo la misma carga.
* **Temperaturas:** Las temperaturas de trabajo registradas en CPU y GPU antes de los cortes son completamente normales y están dentro de los rangos seguros.

---

## 5. Registros del Visor de Eventos de Windows (Event Viewer)

### A. Comportamiento Reciente (Cortes en seco)
* **Kernel-Power (ID 41, Nivel Crítico):**
  * `BugcheckCode`: **0**
  * `BugcheckParameter1`: **0x0**
  * `PowerButtonTimestamp`: **0**
  * La carpeta `C:\Windows\Minidump` no genera volcados recientes. El corte es instantáneo a nivel eléctrico/hardware.
* **Ráfaga reciente de cortes (03/11/2026):**
  * 08:38:26 p. m.
  * 08:42:06 p. m.
  * 09:49:28 p. m.
  * 10:07:21 p. m.
  * 10:15:11 p. m.
  * 10:50:47 p. m.
  * (Y uno más el 04/11/2026 a las 08:31:36 a. m. al iniciar el sistema).

### B. Registros Históricos de Fallos de Memoria y BSOD
En etapas anteriores (previas a reinstalaciones o cuando el fallo se manifestaba con pantallazos antes del corte total en seco), se registraron los siguientes eventos en los logs del sistema:

* **Pantallazo Azul registrado (11/08/2026):**
  * Evento 1001 (BugCheck): Comprobación de errores con código **`0x0000003D` (`INTERRUPT_EXCEPTION_NOT_HANDLED`)**, `BugcheckCode 61` en decimal.
  * Parámetros: `(0xfffffd0639b17688, 0xffff9581029138f0, 0x0000000000000000, 0x0000000000000000)`.
* **Excepciones de Violación de Acceso a Memoria (`0xc0000005` - STATUS_ACCESS_VIOLATION):**
  * Múltiples caídas de aplicaciones registradas en el log de Aplicación con el código `0xc0000005` (intentos de lectura/escritura en direcciones de memoria RAM no asignadas o corruptas):
    * `acs_x86.exe` (Assetto Corsa)
    * `Content Manager.exe` (falla en `clr.dll` con `0xc0000005`)
    * `eurotrucks2.exe` (falla con `0xc0000005`)
    * `RGBFusion.exe` (falla con `0xc0000005`)
    * Caída de proceso del controlador de pantalla AMD (`amdxx64.dll` en `svchost.exe`).
* **Registros WHEA (Windows Hardware Error Architecture):**
  * En el log `Microsoft-Windows-Kernel-WHEA/Errors` figura el registro de Evento ID 20 (*Evento de WHEA*).
  * Anteriormente se habían observado advertencias WHEA-Logger vinculadas a bus/controlador de memoria y procesador antes del reemplazo por RMA.
* **Mensajes en Windows al reiniciar:**
  * Notificación de AMD Radeon / WattMan: *"Se restableció la configuración predeterminada debido a un error inesperado"*.
  * Notificación de *Wallpaper Engine* indicando ingreso forzado a "Modo Seguro" por colapso del controlador de video.
  * Advertencias recurrentes de `BTHUSB` (Event ID 18): *"Windows no puede almacenar códigos de autenticación de Bluetooth (claves de vínculo) en el adaptador local"*, y Código 43 esporádico en el administrador de dispositivos para el chip Bluetooth integrado en la placa madre.

---

## 6. Contexto Eléctrico de la Vivienda y de la Habitación

1. **Instalación de la vivienda:**
   * La casa cuenta con un tablero general nuevo con disyuntor diferencial y térmicas.
   * Sin embargo, la instalación general y la línea que llega a la habitación pasa por **botones/tapones antiguos (bornes de baquelita/fusibles antiguos)** previos al tablero nuevo.
   * Al bajar todas las llaves térmicas del tablero general nuevo, la habitación de la PC **sigue teniendo corriente eléctrica**, confirmando que proviene de una derivación independiente antigua.
2. **Falta total de puesta a tierra:**
   * El tomacorriente de la PC y de la habitación **no posee conexión a tierra física (sin jabalina)**.
   * Al tocar partes metálicas descalzo se percibe cosquilleo / tensión flotante en el chasis y tornillos.
3. **Dispositivos y periféricos conectados habitualmente:**
   * Monitor horizontal (HDMI).
   * Monitor vertical (DisplayPort).
   * Consola PS5 Slim (HDMI al monitor horizontal, enchufada a la misma zapatilla).
   * Volante Logitech con Force Feedback (transformador externo de 24V a la zapatilla, USB a la PC).

---

## 7. Catálogo Completo de Pruebas Realizadas y Resultados

A continuación se detallan todas las pruebas diagnósticas ejecutadas:

1. **Reemplazo de Tarjeta Gráfica:**
   * De RX 5700 XT a RX 6800 XT de 16 GB conectada con 2 cables PCIe independientes.
   * *Resultado:* **Mismo fallo.**
2. **Reemplazo de Fuente de Poder:**
   * De fuente genérica a DeepCool PN850M Gold (850W ATX 3.1).
   * *Resultado:* **Mismo fallo.**
3. **Reemplazo de Procesador (CPU) por RMA:**
   * Se tramitó la garantía oficial de AMD y se colocó un Ryzen 7 5800XT nuevo de paquete.
   * *Resultado:* **Mismo fallo.**
4. **Prueba con Memoria RAM prestada:**
   * Se retiraron las memorias Silicon Power y se instalaron módulos de RAM prestados de otra computadora en buen estado.
   * *Resultado:* **Mismo fallo.**
5. **Prueba de frecuencias de Memoria RAM:**
   * Se probó a 3600 MHz (XMP), y se bajó manualmente a 3200 MHz y 2600 MHz.
   * *Resultado:* **Mismo fallo en todas las velocidades.**
6. **Ajustes de Voltaje y BIOS:**
   * Se configuraron voltajes fijos en BIOS (ej. fijar VCore del CPU a 1.1V constantes para evitar caídas o picos de tensión en el procesador).
   * Se aplicaron recomendaciones de estabilización en BIOS (desactivar PBO, etc.).
   * *Resultado:* **Mismo fallo.**
7. **Instalación de Llave Térmica en la habitación:**
   * El usuario reemplazó los bornes antiguos de su cuarto por una llave termomagnética moderna.
   * Al bajarla, la PC y el cuarto se apagan correctamente.
   * *Resultado:* **Mismo fallo.** Los apagones se siguen produciendo.
8. **Prueba de separación de tomacorrientes en la habitación:**
   * Se desconectó la PC de la zapatilla/multitoma donde estaban los monitores y el volante, y se enchufó a un **tomacorriente distinto en otra pared de la habitación**.
   * *Resultado:* **Mismo fallo.** (Ambos enchufes de la habitación pertenecen a la misma fase no saneada).
9. **Prueba de aislamiento de periféricos (Sin PS5 y con 1 solo monitor):**
   * Se desconectó por completo la PS5 (desenchufada y sin cable HDMI).
   * Se desconectó el monitor vertical (sin corriente y sin cable DisplayPort).
   * En la zapatilla quedaron únicamente: PC, 1 Monitor y el volante.
   * *Resultado:* **Mismo fallo.** En esa sesión, jugando *Assetto Corsa*, la PC se apagó 5 veces en 2 horas y media.
10. **Prueba con UPS / SAI (APC Easy UPS 650VA / 375W):**
    * Se conectó la PC a una UPS interactiva de 375W.
    * En benchmarks pesados, la UPS pita por sobrecarga (supera los 375W).
    * Jugando *Rocket League*, la PC se reinició con pantalla negra de la misma manera. La UPS **no emitió ningún pitido** (no detectó corte total de la red eléctrica ni sobrecarga).

---

## 8. Preguntas para el Modelo de IA / Especialista Técnico

A partir de la totalidad de hechos, pruebas y telemetría presentados:

1. ¿Hacia dónde apuntan las evidencias considerando que **GPU, CPU, PSU y RAM ya fueron reemplazados o descartados con piezas nuevas/prestadas**, dejando únicamente la **Placa Madre (Gigabyte B550M Aorus Elite AX)** y el **SSD M.2** como los únicos componentes originales que nunca se cambiaron?
2. ¿Los síntomas (violaciones de memoria `0xc0000005`, BugCheck `0x3D`, bucle de ventiladores de 10 segundos tras el corte que exige 10 segundos de botón para desbloquear, y mayor frecuencia a mayor carga de GPU/CPU) son característicos de un **defecto físico en los VRM / pistas / chipset de la placa madre**, o pueden ser provocados exclusivamente por la **inestabilidad de la línea eléctrica exterior sin puesta a tierra**?
3. ¿Qué prueba definitiva recomiendas para aislar de forma concluyente si la placa madre está defectuosa o si el problema es 100% externo a la torre?

---

## 9. Actualización en CachyOS Linux (29/12/2026): Reproducción Multi-SO y Telemetría Real

Tras instalar **CachyOS Linux** (kernel `7.4.0-6-cachyos`, KDE Plasma, drivers open-source **Mesa RADV 26.3.3** / `mesa-26.3.1` parcheado) en dual-boot con Windows 11, se obtuvieron **cuatro evidencias clave adicionales** que descartan definitivamente software/drivers y acotan el problema a hardware + entorno eléctrico:

### A. Reproducción idéntica del apagón en Linux (`13:22:25`)
* Al activar *AMD Ray Regeneration* desde el menú de gráficos (generando un pico brusco de carga en la GPU), el equipo sufrió **exactamente el mismo corte instantáneo y bucle de ventiladores sin video** que en Windows, requiriendo mantener el botón de encendido **10 segundos** para desbloquearlo (los RGB permanecieron apagados solo porque el controlador `IT5702` de la mother conservaba el perfil `Static 000000` en hardware).
* **Registros de `journalctl`:** sin kernel panic, sin cuelgue de `amdgpu`, sin errores `MCE` del procesador ni aviso térmico del kernel. Al volver a encender (`13:24:10`), el chipset registró únicamente corte brusco de energía: `x86/amd: Previous system reset reason [0x00200800]: ACPI power state transition occurred`.
* **Conclusión:** Windows 11, DirectX y los drivers AMD Adrenalin quedan descartados al **100%**.

### B. Evidencias adicionales en la Placa Madre (`Gigabyte B550M Aorus Elite AX rev. 1.3`, BIOS F7)
1. **Fallo del módulo Wi-Fi 6E integrado en Linux (`12:26:03`):** En la misma sesión previa al corte, `journalctl` registró una ráfaga de errores de firmware del chip Realtek integrado (`rtw89_8852ce 0000:04:00.0: [ERR]fw PC = ...`), conectado a través del chipset B550. Esto replica en Linux la misma inestabilidad del módulo integrado que en Windows aparecía como `BTHUSB Event ID 18` / `Código 43` en Bluetooth.
2. **Reseteo parcial de BIOS tras el bucle de POST:** Luego del bucle de 10 s y el apagado forzado, la placa madre reactivó sola **`CSM Support`**, lo que desactivó **Re-Size BAR** (la VRAM visible por CPU bajó de `16 GiB` a `256 MiB`, `Region 0: [size=256M]`) hasta volver a desactivar CSM manualmente en el BIOS.

### C. Telemetría segundo a segundo bajo carga real (`14:33:48 → 14:50:35`)
Se implementó un logger en segundo plano a 1 Hz con `fsync` (`sensor-logger.py`, 845 segundos de carga activa continua en juego, **sin apagones** con *Ray Regeneration* desactivado y ambiente caluroso de verano en Uruguay):

| Componente / Sensor | Promedio | p95 | Máximo | Evaluación |
| :--- | :---: | :---: | :---: | :--- |
| **CPU (`Ryzen 7 5800XT Tctl`)** | `80.2 °C` | `83.9 °C` | `84.5 °C` | Normal y estable (límite `90 °C`) |
| **Motherboard (`gigabyte_wmi` T1/T2/T5/T6)** | `44.6–62.4 °C` | `46–68 °C` | `68.0 °C` | Saludable |
| **SSD NAND (`Samsung 990 EVO Plus Composite`)** | `51.6 °C` | `53.9 °C` | `53.9 °C` | Saludable |
| **SSD Controladora (`Sensor 1 ASIC`)** | `73.9 °C` | `79.8 °C` | `80.8 °C` | Aceptable *(sin disipador; descartado sobrecalentamiento crítico)* |
| **GPU Edge / VRAM (`RX 6800 XT`)** | `67.7 °C` / `65.1 °C` | `72 °C` / `68 °C` | `74.0 °C` / `70.0 °C` | Normal |
| **GPU Hotspot (`junction`)** | **`94.9 °C`** | **`104.0 °C`** | **`109.0 °C`** | **⚠️ Crítico (Δ 35 °C sobre Edge; 34 s ≥ 105 °C)** |
| **GPU Consumo (`PPT`) / Ventiladores** | `187.6 W` / `2191 RPM` | `207 W` / `2626 RPM` | `219.0 W` / `2867 RPM` | Fans casi al tope (`3100 RPM`) a solo ~200 W (cap `264 W`) |

* **Hallazgo crítico en la GPU:** Un delta de **35 °C** entre `Edge` (`74 °C`) y `Hotspot` (`109 °C`, a 1 °C del throttling de `110 °C` y a 6 °C del apagado de emergencia de `115 °C`) consumiendo apenas `219 W` confirma **pasta térmica seca o corrida (*pump-out*)** en la RX 6800 XT.
* **Descarte del SSD:** El Samsung 990 EVO Plus se mantuvo estable (`53.9 °C` NAND / `80.8 °C` ASIC) durante carga intensa, reduciendo fuertemente la probabilidad de que sea causante de los cortes.

### D. Conclusión Consolidada y Hoja de Ruta
* **Veredicto principal:** Prácticamente confirmada la **degradación de la placa madre (`Gigabyte B550M Aorus Elite AX rev. 1.3`)** como causa raíz de los reinicios con bucle de POST (único componente activo original, fallos simultáneos de Wi-Fi en Linux y Bluetooth en Windows, reseteo de CSM tras el bucle y reproducción idéntica en dos sistemas operativos distintos).
* **Plan de acción en orden óptimo:**
  1. **Conectar la jabalina ya instalada** y derivar la habitación al tablero principal detrás del disyuntor diferencial (validando estabilidad durante unos días antes de invertir en hardware nuevo).
  2. **Limpieza general + repaste de la RX 6800 XT** (idealmente con pad de cambio de fase **PTM7950** o pasta densa anti-*pump-out* para bajar el Hotspot en 15–25 °C).
  3. **Reemplazo definitivo (si persiste tras conectar la jabalina):** migración de placa madre a **MSI MAG B550 Tomahawk** (ATX, con disipadores M.2 Shield Frozr incluidos) y gabinete **MSI MAG Forge** con mayor flujo de aire.

