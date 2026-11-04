# Diagnóstico Técnico e Ingeniería de Fallos (Veredicto: Gemini Argon)

**Caso analizado:** [CASO_TECNICO_REINICIOS_PC.md](file:///c:/Users/Mateo/Desktop/Diagnostico%20con%20IA's/CASO_TECNICO_REINICIOS_PC.md)  
**Equipo:** Ryzen 7 5800XT (Nuevo RMA) | Gigabyte B550M Aorus Elite AX rev. 1.3 (Original) | Radeon RX 6800 XT 16GB (Cambiada) | 32GB DDR4 3600MHz (Probada con otra RAM) | DeepCool PN850M 850W ATX 3.1 (Cambiada) | Samsung 990 EVO Plus NVMe (Original, sin disipador en `M2A_CPU`).

---

## 1. Análisis de la Evidencia Crítica (Qué nos dice la electrónica)

Antes de enumerar las hipótesis, hay **cinco hechos técnicos** en el reporte que actúan como filtro excluyente para cualquier diagnóstico:

1. **Descarte empírico de los 4 grandes componentes:** Se reemplazaron **CPU, GPU y PSU** por piezas nuevas y se probó **otro kit de RAM** (además de bajar frecuencias a `2600 MHz` y bajar el bus a `PCIe Gen 3`), persistiendo exactamente el mismo fallo.
2. **El comportamiento del botón Reset y Power durante el bucle de 10 segundos:** Cuando ocurre el corte en seco, la PC reenciende sola 1 segundo después y queda ciclando ventiladores al 100% cada 10 segundos sin dar video. Durante ese estado, **presionar el botón físico de Reset o dar un toque corto al botón Power no hace absolutamente nada**; el único modo de sacarla es mantener presionado Power durante **10 segundos** (apagado forzado por hardware).
   * *Significado electrónico:* En una placa madre ATX, el botón de Reset actúa directo sobre la línea física `SYS_RESET#` del chip **Super I/O** (`ITE IT8688E/IT8689E`) y del **Chipset B550**. Si el botón de Reset es ignorado por completo, significa que **la máquina de estados de la placa madre (Super I/O + Chipset/PMU o un regulador de voltaje secundario) entró en un bloqueo por enclavamiento físico (*Hardware Fault Latch / Latch-up*)**. El único circuito que sigue vivo es el temporizador cableado (*Power Button Override*) del Super I/O que, tras 4 a 10 segundos de pulso continuo, levanta la señal `PS_ON#` para cortar los rieles de `+12V`, `+5V` y `+3.3V` de la fuente, vaciando los capacitores de la placa madre y limpiando el enclavamiento.
3. **Por qué NO es la fuente de poder protegiéndose (`OCP`/`SCP`/`OVP`):** Si la fuente DeepCool PN850M disparara su protección interna por sobrecorriente o cortocircuito, su supervisor interno apagaría la salida y **la PC quedaría totalmente muerta (apagada)** hasta accionar el interruptor físico trasero de la fuente. El hecho de que la PC vuelva a encender sola 1 segundo después demuestra que la fuente sigue entregando energía y que **quien aborta la ejecución y se cuelga en el reinicio es la placa madre**.
4. **La prueba de la UPS en *Rocket League* (~180W):** La PC sufrió el mismo apagón conectada detrás de una UPS interactiva sin que la UPS emitiera pitidos ni conmutara a batería. Esto **descarta que los reinicios sean causados por microcortes o caídas de tensión (brownouts) de la red de 220V**.
5. **Síntomas colaterales del Chipset y Bus de Datos:**
   * Violaciones de acceso a memoria (`0xc0000005`) en múltiples programas y errores `WHEA ID 20` aun habiendo cambiado el CPU (donde está el controlador de memoria IMC) y la RAM.
   * `BugCheck 0x0000003D` (`INTERRUPT_EXCEPTION_NOT_HANDLED`), fallo clásico de interrupciones de hardware en líneas PCIe / APIC / Chipset.
   * Fallo intermitente del **Bluetooth integrado en la placa madre** (`BTHUSB Event ID 18` y `Código 43`), cuyo módulo depende directamente de las líneas USB 2.0 internas del **Chipset B550** y del riel secundario de `3.3V` de la placa madre.

---

## 2. Análisis Multicausal (Hipótesis Ordenadas de Mayor a Menor Probabilidad)

### Hipótesis 1 (Probabilidad: 75%): Degradación física/electrónica en la Placa Madre (`Gigabyte B550M Aorus Elite AX rev. 1.3`) — VRM Secundario (`VDDCR_SOC` / `3.3V` / `5V`), Chipset B550 o Chip Super I/O

* **Explicación técnica:**
  La placa madre es el único puente físico que interconecta el CPU nuevo, la RAM probada, la GPU nueva y la fuente nueva. Bajo carga pesada de juegos (400W–450W), convergen dos factores sobre el PCB de la placa madre:
  1. **Exigencia eléctrica en rieles secundarios y slot PCIe:** La RX 6800 XT no solo toma corriente de los dos cables de la fuente, sino que exige hasta **75W constantes desde el propio slot PCIe x16 de la placa madre** (rieles de `+12V` y `+3.3V` del conector ATX de 24 pines), mientras el SoC y el Chipset gestionan el tráfico de datos.
  2. **Estrés térmico localizado en el PCB:** Aunque los núcleos del CPU y GPU estén a buena temperatura, el calor radiado por una GPU de 300W dilata las pistas y calienta los reguladores secundarios (`MOSFETs` de baja tensión, capacitores de polímero/MLCC, el Chipset B550 y el controlador Super I/O).
  * Cuando un regulador secundario (como `VDDCR_SOC`, `1.8V_PLL` o el riel de `3.3V`) sufre una caída transitoria (*Vdroop*) o una soldadura BGA fatigada bajo el Chipset B550 pierde contacto microscópico por dilatación/vibración, se corrompen direcciones de memoria en tránsito (`0xc0000005`), colapsa una interrupción PCIe (`0x3D`), o cae la señal `PWR_GOOD` interna de la placa.
  * Al intentar reiniciar en caliente 1 segundo después, el regulador defectuoso o el Super I/O queda **enclavado (*latched*)**, haciendo que el entrenamiento de arranque (PMU) falle en bucle cada 10 segundos e ignore el botón de Reset hasta que se corta la energía total manteniendo Power por 10 segundos.
* **Pros (Evidencia a favor):**
  * Explica el **100% de los síntomas sin excepción**: errores `0xc0000005` con CPU y RAM nuevos, `BugCheck 0x3D`, el fallo `Código 43` del Bluetooth integrado en la mother, la inutilidad del botón Reset durante el bucle y la dependencia con el nivel de carga gráfica.
* **Contras:**
  * Requiere explicar qué deterioró la placa madre tras su primer año de vida (lo cual se explica por la operación durante un año con una fuente genérica inferior y sin puesta a tierra).

---

### Hipótesis 2 (Probabilidad: 15%): Bloqueo Térmico/Eléctrico del SSD NVMe (`Samsung 990 EVO Plus`) sin disipador en el slot `M2A_CPU`

* **Explicación técnica:**
  * El `Samsung 990 EVO Plus` es el único otro componente original nunca sustituido y está instalado **sin disipador térmico** en el slot `M2A_CPU`, exactamente en el "sándwich térmico" entre el disipador del Ryzen 7 5800XT y el backplate de la RX 6800 XT.
  * Este SSD es *DRAM-less* (usa **HMB - Host Memory Buffer**, accediendo directamente a la RAM del sistema vía DMA) y utiliza la controladora **Samsung Piccolo**, que bajo carga y bañada por el aire caliente de la RX 6800 XT (400W+) puede superar los **85 °C – 95 °C en el silicio de la controladora (ASIC)** aunque el sensor principal de las memorias NAND marque 60 °C.
  * Si la controladora del SSD entra en apagado térmico de protección (*Thermal Shutdown*) o cuelga las líneas `PERST#` / `CLKREQ#` / `3.3V` del bus PCIe conectado directo al CPU:
    1. Windows pierde el disco de sistema en un microsegundo (no puede escribir pantalla azul ni archivo `Minidump` y corta a negro).
    2. Al reiniciar inmediatamente en caliente, la controladora del SSD sigue bloqueada (necesita perder los `3.3V` por completo para resetear su procesador interno ARM), impidiendo que la BIOS complete el escaneo del bus PCIe y dejando la placa en bucle hasta que se apaga en frío manteniendo el botón 10 segundos.
* **Pros (Evidencia a favor):**
  * Es pieza original desde el día 1, no tiene disipador, está pegado arriba de la GPU que disipa ~300W en *Assetto Corsa* / *Forza*, y explica por qué el fallo depende de cuánto calor/carga genera la placa de video y por qué jamás se genera un archivo Minidump.
* **Contras:**
  * No explica por sí solo los fallos del Bluetooth integrado (`BTHUSB` / `Código 43`), a menos que el SSD y el Bluetooth compartan un riel de `3.3V` inestable en la placa madre.

---

### Hipótesis 3 (Probabilidad: 10%): Enclavamiento del Super I/O / Chipset por Tensión Flotante (~110V AC) y Ruido de Modo Común (Falta de Jabalina bajo Carga de 450W)

* **Explicación técnica:**
  * Al no existir conexión a tierra física (jabalina) en la vivienda, los capacitores "Y" del filtro EMI de la fuente de poder colocan **todo el chasis y el plano de masa (`GND`) de la placa madre a ~110V AC flotantes** (el cosquilleo al tocar el gabinete descalzo).
  * La UPS (Prueba 10) tampoco tiene tierra de donde agarrarse en la pared, por lo que con UPS el chasis sigue igual de flotante.
  * En tareas de oficina (60W), el ruido de conmutación es bajo. Pero a 400W–450W, la fuente y los VRM de la GPU inyectan ruido de alta frecuencia (*Common-Mode Noise*) al plano `GND` que no puede drenarse a tierra. Ese potencial flotante busca escapar a través del cable HDMI/DisplayPort hacia la fuente del monitor, circulando por las pistas de masa del Chipset B550 y del Super I/O hasta provocar un disparo espurio o un *latch-up* (bloqueo enclavado) del chip supervisor.
* **Pros (Evidencia a favor):**
  * Es un hecho físico comprobado que el chasis tiene tensión flotante y que todos los componentes han operado bajo esa condición.
* **Contras:**
  * Haberse apagado incluso con 1 solo monitor y el volante desconectado del USB reduce los lazos de masa externos, apuntando a que la placa madre ya sufre el fallo internamente (Hipótesis 1).

---

## 3. Conclusión y Veredicto Personal (Gemini Argon)

Mi veredicto técnico definitivo es:

1. **Culpable Principal (75%): La Placa Madre (`Gigabyte B550M Aorus Elite AX rev. 1.3`).**  
   La evidencia del **botón de Reset inoperante durante el bucle de 10 segundos**, sumada a las violaciones de memoria `0xc0000005` con CPU/RAM nuevos, el `BugCheck 0x3D` y el fallo `Código 43` del Bluetooth integrado, es la firma inequívoca de una placa madre cuyo subsistema de control/alimentación secundaria (Chipset B550 / Super I/O `ITE` / rieles de `3.3V` o `SoC`) colapsa y se enclava (*latch-up*) bajo estrés eléctrico y térmico.
2. **Culpable Secundario a Descartar en 10 Minutos (15%): El SSD `Samsung 990 EVO Plus` sin disipador en el slot `M2A_CPU`.**  
   Al estar desnudo justo encima de la RX 6800 XT, un bloqueo térmico o eléctrico de su controladora al recibir el calor de la GPU puede colgar el bus PCIe e impedir el POST hasta que se le cortan los `3.3V` con el apagado forzado de 10 segundos.
3. **Causa Originaria del Daño (10% disparador en vivo / 90% causante histórico):**  
   El año de uso inicial con una **fuente genérica + ausencia total de puesta a tierra (tensión flotante en el plano de masa)** fue el que fatigó prematuramente la electrónica de la placa madre.

---

## 4. Las 2 "Pruebas de Oro" Definitivas (Para Hacer Hoy a Costo $0)

Antes de comprar una placa madre nueva, estas dos pruebas sin gastar dinero te darán el **100% de certeza**:

### Prueba de Oro A (En tu casa, toma 10 minutos): Aislar el SSD M.2 del calor de la GPU
1. Apaga la PC, retira el `Samsung 990 EVO Plus` del slot superior `M2A_CPU` (pegado entre el CPU y la GPU) y **colócalo en el slot inferior `M2B_SB`** (más alejado del núcleo caliente de la GPU).
2. Deja el gabinete **sin la tapa lateral de vidrio** y, mientras juegas *Assetto Corsa con CSP al máximo*, deja abierto **HWiNFO64** (modo *Sensors-only*) observando las **dos o tres temperaturas del SSD Samsung** (*Drive Temperature 1* = NAND y *Drive Temperature 2 / 3* = Controladora ASIC, que es la crítica) y los voltajes `+3.3V`, `+5V` y `VDDCR_SOC` de la placa madre.
   * **Resultado 1:** Si al mover el M.2 al slot inferior y quitar el vidrio la PC deja de apagarse, el culpable era el **bloqueo térmico de la controladora del Samsung 990 EVO Plus sin disipador** (o una fractura térmica en el slot `M2A_CPU`).
   * **Resultado 2:** Si se apaga exactamente igual con el M.2 abajo y fresco, **el SSD queda 100% absuelto**.

### Prueba de Oro B (El Desempate Final): Prueba de 2 horas en otra casa con Puesta a Tierra (Jabalina)
Si tras la Prueba A el fallo continúa, para saber con certeza absoluta si debes comprar otra placa madre o llamar primero al electricista:
1. Lleva **únicamente el gabinete y 1 monitor** a la casa de un familiar o amigo que tenga **puesta a tierra real (jabalina)** y corre *Assetto Corsa con CSP al máximo* (o el test *Power* de **OCCT**) durante 2 horas.
   * **Si se apaga y entra en el bucle de ventiladores en la casa con tierra:** Queda **100% confirmado que tu `Gigabyte B550M Aorus Elite AX` tiene un fallo electrónico irreversible**. Reemplazar la placa madre solucionará el problema definitivamente. *(Aun así, instala una jabalina en tu casa para cuidar la placa nueva).*
   * **Si en la casa con tierra no falla jamás:** El problema es el **enclavamiento del Super I/O por la tensión flotante de ~110V AC** en tu habitación, y la solución es instalar la puesta a tierra (jabalina) antes de tocar cualquier pieza de la PC.

