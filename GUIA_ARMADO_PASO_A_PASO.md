# Guía de Armado y Cable Management Paso a Paso (Simple y Clean)

**Build:** Sharkoon AK6 RGB Black + ASUS ROG Strix B550-F Gaming WiFi II + Ryzen 7 5800XT + RX 6800 XT + DeepCool PN850M + 10 ventiladores (negro + rojo sólido).

> **Cómo usar esta guía:** Olvidate de los diagramas recargados. Seguí los pasos del **1 al 9** en orden con el destornillador en la mano y solo consultá las letras **`[A]`**, **`[B]`**, **`[C]`**, **`[D1–D3]`** de acá abajo para saber por qué agujero pasa cada cable.

---

## 1. Mapa Simple de los 7 Pasacables (Para no marearte entre Frente y Atrás)

Mirando el gabinete **de frente (desde el vidrio)**:

```text
           [A] Arriba-Izq        [B] Arriba-Centro/Der
  (atrás)  +------------------------------------------+  (frente / vidrio)
           |                                          |
           |      ASUS ROG Strix B550-F         [C]   |  3× Sharkoon
           |         (Motherboard ATX)         Arriba |  Reverse (IN)
           |                                          |
           |          === RX 6800 XT ===        [C]   |  (NO tapar su
           |                                    Abajo |   rejilla atrás)
           |   [D1]          [D2]          [D3]       |
           +------------------------------------------+
               Túnel PSU (PN850M abajo / Hueco HDD vacío)
```

> **Truco para cuando das vuelta el gabinete (lado metálico de atrás):**
> La **IZQUIERDA** y la **DERECHA** se invierten como en un espejo:
> - **`[A]`** queda **arriba a la DERECHA** (justo arriba de la fuente `PN850M`).
> - **`[D1]`** queda **abajo a la DERECHA** (lado trasero).
> - **`[C]`**, los **3 fans laterales** y **`[D3]`** quedan a la **IZQUIERDA** (lado del frente / vidrio).

| Agujero | Dónde está (mirando desde el vidrio) | Qué cables pasan por ahí |
| :--- | :--- | :--- |
| **`[A]`** | Arriba a la izquierda | **Solo** `CPU 8-pin` (EPS) |
| **`[B]`** | Arriba al centro / derecha | 3 fans del techo + ARGB del cooler CPU + PWM del Hub Sharkoon |
| **`[C-Arriba]`** | Ranura vertical, mitad superior | `24-pin ATX` + `USB 3.0` + cable PWM del Hub Antec (`CHA_FAN2`) |
| **`[C-Abajo]`** | Ranura vertical, mitad inferior | `2× cables PCIe 8-pin` separados para la RX 6800 XT |
| **`[D1]`** | Abajo a la izquierda | `HD AUDIO` → `AAFP` |
| **`[D2]`** | Abajo al centro | Sync de luces `5V` → `ADD_GEN2` + fan negro inferior (`CHA_FAN3`) |
| **`[D3]`** | Abajo a la derecha | Botones `PANEL` + fan Antec inferior delantero |

---

## 2. Las 3 Reglas de Oro Antes de Empezar

1. **⛔ PELIGRO 12V vs 5V (luces):**
   - La placa madre tiene **2 enchufes de 12V (4 pines llenos)**: `RGB_HEADER1` (arriba a la derecha) y `RGB_HEADER2` (abajo a la izquierda). **NO enchufes nada ahí** — queman los LEDs de tus ventiladores al instante.
   - Tus ventiladores usan **5V ARGB (3 pines con un hueco: `[• • _ •]`)**. El **único** enchufe correcto es **`ADD_GEN2`** (blanco, en el borde inferior centro-izquierda, al lado derecho de `RGB_HEADER2`).
2. **Orden obligatorio en 2 momentos:**
   - Pasá el cable **`CPU 8-pin`** por **`[A]`** **antes** de atornillar los 3 fans del techo.
   - Enchufá **todos** los cables del borde inferior de la mother (`AAFP`, `ADD_GEN2`, `CHA_FAN3`, `PANEL`) **antes** de atornillar los 2 fans de abajo.
3. **Truco "0 cm de cable visible":**
   - Antes de apretar los 4 tornillos de cada ventilador, giralo hasta que la esquina de donde sale su cable apunte **directo hacia la chapa del fondo (atrás)** o al agujero más cercano.

---

## 3. Resumen Rápido (Para mirar en 2 segundos)

### Tabla A — Cables que SÍ sacás de la caja de la `DeepCool PN850M` (solo 5)
| Cable PSU | Cantidad | Hacia dónde va |
| :--- | :---: | :--- |
| **24-pin ATX** | 1 | `[C-Arriba]` → borde derecho de la mother (`EATXPWR`) |
| **CPU 4+4 (EPS)** | 1 *(+ 2.º opc.)* | Borde trasero derecho → `[A]` → arriba-izquierda (`EATX12V_1`) |
| **PCIe 6+2 (GPU)** | **2 separados** | `[C-Abajo]` → directo a la `RX 6800 XT` (sin usar cable en Y / *daisy-chain*) |
| **Cadena SATA** | 1 | Detrás de la mother → alimenta **Hub Antec** + **Hub Sharkoon** |

*(Todo el resto de cables de la fuente se queda guardado en la caja).*

### Tabla B — Los 10 Ventiladores (Dirección + Cable de Velocidad + Cable de Luces)
| Posición | Ventilador | Cómo orientarlo (flujo) | Cable Velocidad (PWM) | Cable Luces (5V ARGB) |
| :--- | :--- | :--- | :--- | :--- |
| **Cooler CPU (`SE-214-XT`)** | `1× Antec Prizm` | Sopla `←` hacia atrás | Directo a **`CPU_FAN`** | **Hub Antec** (`1/5`) |
| **Lateral (×3)** | `3× Sharkoon Reverse` | Cara linda al vidrio (**IN**) | Ya está en Hub Sharkoon → **`CHA_FAN1`** | Ya está en Hub Sharkoon (`3/4`) |
| **Trasero (×1)** | `1× Sharkoon normal` | Cruceta hacia afuera (**OUT**) | Ya está en Hub Sharkoon → **`CHA_FAN1`** | Ya está en Hub Sharkoon (`4/4`) |
| **Techo (×3)** | `3× Antec Prizm` | Cara linda adentro / cruceta arriba (**OUT**) | **Hub Antec** (`3/5`) → **`CHA_FAN2`** | **Hub Antec** (`2–4/5`) |
| **Abajo-Atrás (×1)** | `1× ID-Cooling negro` | **Cruceta mirando HACIA ARRIBA** (**IN**) | Directo a **`CHA_FAN3`** | *(Sin luces)* |
| **Abajo-Adelante (×1)** | `1× Antec Prizm` | **Cruceta mirando HACIA ARRIBA** (**IN**) | Directo a **`AIO_PUMP`** *(modo PWM en BIOS)* | **Hub Antec** (`5/5`) |

---

## 4. Armado Paso a Paso

### Paso 1 — Preparar el gabinete vacío (tapa trasera y frente sacados)
- [ ] Desatornillar y sacar la **jaula de discos HDD** del túnel inferior (abajo a la izquierda mirando de atrás). Como no usás discos SATA/HDD, eso abre aire libre para el fan de abajo-adelante y te deja un espacio oculto ideal para sobrantes.
- [ ] Desatornillar y sacar los **2 brackets plásticos de SSD 2,5"** que están debajo de la ventana del CPU (lado de atrás). Gana ~5–7 mm extra para que la tapa cierre suave y deja la chapa plana.
- [ ] Pegar el **Hub Antec** con cinta doble faz o velcro en el **centro de esa chapa plana** (debajo de la ventana del CPU). Queda equidistante del techo, del cooler, de abajo y de la fuente.
- [ ] Verificar que el **Hub Sharkoon** (arriba al centro en el lado de atrás) ya tenga conectados los 4 ventiladores de fábrica del gabinete.

---

### Paso 2 — Armar la Motherboard afuera (apoyada sobre su propia caja)
- [ ] Instalar el **Ryzen 7 5800XT** en el socket AM4 (triángulo dorado con triángulo del socket, bajar palanca sin forzar).
- [ ] Colocar los 2 módulos de **RAM Silicon Power Zenith RGB** en los slots **`A2` y `B2`** (el **2.º y 4.º** contando desde el CPU).
- [ ] Destornillar el disipador superior **`M.2_1`** (el que está justo arriba de la placa de video), **sacar el film plástico transparente del pad térmico**, colocar el **Samsung 990 EVO Plus** y volver a atornillar el disipador.
- [ ] Montar el cooler **ID-Cooling SE-214-XT Black** (pasta térmica pareja) con el ventilador **`1× Antec Prizm`** soplando **hacia atrás** (lado del escudo I/O de la mother).
- [ ] Girar el fan del cooler para que sus cables salgan por la esquina **superior-trasera** y enchufar ya su cable **PWM** en **`CPU_FAN`** (arriba de las RAM; **no** en `CPU_OPT`, que queda libre). Dejar su cable **ARGB** suelto hacia arriba para pasarlo atrás en el Paso 3.

---

### Paso 3 — Montar Motherboard y Fuente `PN850M`
- [ ] Apoyar la **ROG Strix B550-F** sobre los separadores ATX (ya trae el escudo I/O integrado) y fijar los 9 tornillos sin apretarlos a muerte.
- [ ] Pasar el cable **ARGB** del cooler CPU por **`[B]`** hacia atrás y enchufarlo en el **Hub Antec**.
- [ ] Pre-enchufar en la **DeepCool PN850M** únicamente los **5 cables** de la Tabla A (`24-pin`, `1× CPU 4+4`, `2× PCIe 6+2 separados`, `1× tira SATA`; el 2.º `CPU 4+4` solo si querés llenar por estética el `EATX12V_2` de 4 pines).
- [ ] Colocar la **PN850M** en el compartimento inferior (abajo a la derecha mirando de atrás) con el **ventilador mirando hacia ABAJO** y los cables saliendo hacia adentro (izquierda mirando de atrás). Fijar los 4 tornillos traseros.

---

### Paso 4 — Rutear los Cables de la Fuente (antes del techo)
- [ ] **`CPU 8-pin` (EPS):** subirlo **recto** pegado al borde trasero derecho (mirando de atrás), **sin cruzarlo por encima del Hub Sharkoon**, entrarlo por **`[A]`** y enchufarlo firme en **`EATX12V_1`** (esquina superior izquierda mirando desde el vidrio).
  - *(Si decidiste sumar el 2.º `CPU 4+4`, usar solo medio conector en `EATX12V_2` al lado; no es obligatorio para el 5800XT).*
- [ ] **`24-pin ATX`:** llevarlo plano por el canal vertical **`[C-Arriba]`** y curvarlo prolijo hacia **`EATXPWR`** (borde derecho de la mother).
- [ ] **`1× tira SATA`:** subirla desde la fuente hasta la chapa central para enchufar **energía al Hub Antec** y seguir con el siguiente conector de la misma tira hasta el **Hub Sharkoon** (arriba al centro). *(Esta tira alimenta los LEDs de forma segura).*
- [ ] **`2× PCIe 6+2` separados:** dejarlos pasados y esperando justo detrás de **`[C-Abajo]`** (los enchufás a la GPU en el Paso 8).

---

### Paso 5 — Conectar los Cables del Gabinete (borde inferior todavía vacío)
- [ ] **`USB-C` frontal:** la B550-F no tiene cabezal interno USB-C. Enrollarlo prolijo, ponerle un precinto (y tapar la punta con un pedacito de cinta aisladora si querés) y **guardarlo en el hueco vacío de la jaula HDD**.
- [ ] **`HD AUDIO`:** llevarlo por abajo del túnel PSU hasta **`[D1]`** y enchufarlo en **`AAFP`** (esquina inferior izquierda mirando desde el vidrio).
- [ ] **`PANEL` (botones/LEDs):** subirlo por **`[D3]`** hasta **`PANEL`** (`F_PANEL`, esquina inferior derecha mirando desde el vidrio).
  - *Ojo con `RESET SW` / botón LED:* si usás **Plan A** (splitter Y), podés dejarlo conectado en `PANEL` o al Hub Sharkoon para cambiar modo; si usás **Plan B** (sin splitter), dejá el botón Reset/LED enchufado en el **Hub Sharkoon** para ponerlo en rojo fijo.
- [ ] **`USB 3.0` (el cable grueso azul/negro):** subirlo plano junto al `24-pin` por **`[C-Arriba]`** y enchufarlo recto en **`U32G1_12`** (borde derecho, debajo del `24-pin`) sin doblarlo brusco.

---

### Paso 6 — Conectar los 2 Hubs a la Mother (Control PWM + Luces 5V)
- [ ] **PWM del Hub Sharkoon (`3× Reverse + 1× Trasero`):** bajar su cable sync por **`[B]`**, esconderlo pegado al disipador VRM superior y enchufarlo en **`CHA_FAN1`** (centro-izquierda de la mother, **justo arriba del disipador `M.2_1`**).
- [ ] **PWM del Hub Antec (`3× Techo`):** sacarlo por **`[C-Arriba]`** y enchufarlo en **`CHA_FAN2`** (borde derecho, justo debajo del `USB 3.0` y arriba de los 6 puertos SATA a 90°).
- [ ] **Luces ARGB 5V → `ADD_GEN2` (por `[D2]`):**
  - *Volvé a mirar el pinout:* el único enchufe válido es el **`ADD_GEN2` blanco de 3 pines con hueco `[• • _ •]`** abajo al centro-izquierda. **NO** tocar `RGB_HEADER2` (el de 4 pines al lado izquierdo).
  - **Plan A (ideal — con splitter Y 5V 3-pin):** unir el cable sync ARGB del **Hub Antec** + el del **Hub Sharkoon** al splitter Y y entrar con un solo conector a **`ADD_GEN2`**. *(Si el Hub Sharkoon no obedece al software, mantener apretado el botón LED/Reset unos 3–5 segundos para pasarlo a modo sync con motherboard).*
  - **Plan B (inmediato — sin splitter extra):** conectar **solo el Hub Antec** a **`ADD_GEN2`** (rojo sólido por software) y manejar el **Hub Sharkoon** en rojo sólido fijo con el botón **Reset/LED** del gabinete.

---

### Paso 7 — Atornillar los 5 Ventiladores Restantes (en este orden)
1. **3× Antec Prizm en el Techo (`OUT` — sacan aire caliente hacia arriba):**
   - [ ] Orientación: cara linda mirando hacia adentro del gabinete (cruceta rígida contra la chapa del techo).
   - [ ] Girarlos para que sus cables salgan por el borde trasero directo a **`[B]`**.
   - [ ] Enchufar sus **3 cables PWM** en el **Hub Antec** (`3/5` usados) y sus **3 cables ARGB** en el **Hub Antec** (`4/5` usados sumando el del cooler CPU).
2. **1× ID-Cooling negro Abajo-Atrás (`IN` — mete aire frío a la GPU):**
   - [ ] Confirmar que `AAFP`, `ADD_GEN2` y `PANEL` ya estén bien apretados.
   - [ ] Orientación: **cruceta rígida mirando HACIA ARRIBA (hacia la GPU)** y aspas mirando hacia abajo.
   - [ ] Pasar su cable por **`[D2]`** y enchufarlo directo en **`CHA_FAN3`** (borde inferior, debajo de `M.2_2`).
3. **1× Antec Prizm Abajo-Adelante (`IN` — aire directo al frente de la GPU):**
   - [ ] Orientación: **cruceta rígida mirando HACIA ARRIBA** *(como tiene doble anillo y aspas iluminadas, brilla en rojo igual)*.
   - [ ] Pasar sus dos cables por **`[D3]`** hacia atrás:
     - Cable **ARGB** → al **5.º puerto** del **Hub Antec** (`5/5` lleno).
     - Cable **PWM** → **NO** va al Hub Antec (así no queda lento como el techo). Subirlo por atrás hasta **`[B]`** y enchufarlo directo en **`AIO_PUMP`** (justo a la derecha de `CHA_FAN1`, arriba del disipador `M.2_1`).

---

### Paso 8 — Placa de Video (`RX 6800 XT`) + `2× PCIe` + Soporte Anti-Sag
- [ ] Revisar el switch **Dual BIOS** de la `Gigabyte RX 6800 XT GAMING OC` (posición OC o Silent según prefieras).
- [ ] Calzarla en el slot reforzado **`PCIEX16_1`** hasta escuchar el clic de la traba y atornillar los tornillos del lado izquierdo (chapas PCIe).
- [ ] Sacar los **`2× cables PCIe 6+2` separados** desde **`[C-Abajo]`** en diagonal corta directo hacia los 2 enchufes de la GPU (**no** bajarlos hacia los ventiladores inferiores). Si sobran colitas (*pigtail*), doblarlas hacia atrás y sujetarlas con un precinto chiquito para que quede limpio.
- [ ] Colocar el **soporte anti-sag magnético** del Sharkoon AK6 sobre la cubierta PSU sosteniendo la esquina delantera de la GPU nivelada (tocando firme el chasis de la placa, **sin tocar aspas** ni levantarla de más).

---

### Paso 9 — Peinado Trasero Rápido y BIOS en 3 Minutos

#### Cierre limpio de la tapa trasera *push-pin*
- [ ] **Rejilla de los 3 fans laterales (izquierda mirando de atrás):** **100% libre** de cables y precintos.
- [ ] **Aplanar, no apilar:** extender los cables `24-pin`, `USB 3.0` y `2× PCIe` uno al lado del otro como una cinta plana en la canaleta vertical (`[C]`), atándolos con precintos suaves en los 3 ojales metálicos.
- [ ] **Sobrantes abajo:** esconder los metros extra de `SATA`, `USB-C` desconectado y cables finos en el **hueco vacío de la jaula HDD** (empujados hacia la pared frontal para no tapar el aire del Antec inferior).
- [ ] **Prueba final:** la tapa metálica trasera *push-pin* debe calzar suave haciendo presión ligera, sin abultamientos en el medio.

#### Los 5 Ajustes Clave en BIOS (`Supr` / `F2` → `F7 Advanced Mode`)
- [ ] **`Ai Tweaker → D.O.C.P. Standard`** → confirmar memoria a **DDR4-3600 MHz**.
- [ ] **`Boot → CSM`** → **Disabled** (UEFI puro).
- [ ] **`Advanced → PCI Subsystem`** → **Above 4G Decoding = Enabled** + **Re-Size BAR = Auto / Enabled** (SAM para la RX 6800 XT).
- [ ] **`Monitor → Q-Fan Configuration`** → **¡CLAVE!** Cambiar **`AIO_PUMP Control`** a **`PWM Mode`** (por defecto viene al 100% fijo).
- [ ] Cargar estas **5 curvas independientes** (y guardar con `F10`):

| Header | Qué controla | 20–40 °C | 60 °C | 75 °C+ | Objetivo |
| :--- | :--- | :---: | :---: | :---: | :--- |
| **`CPU_FAN`** | Antec en cooler `SE-214-XT` | 35% | 60% | 100% | Enfriar CPU a fondo |
| **`CHA_FAN1`** | Hub Sharkoon (3 Rev. IN + 1 Tras. OUT) | 40% | 65% | 85–90% | Flujo base positivo |
| **`CHA_FAN2`** | Hub Antec (**solo 3 techo OUT**) | **25%** | **35%** | **45%** | Silencio (~700–900 RPM); no roba aire al CPU |
| **`CHA_FAN3`** | ID-Cooling negro abajo-atrás IN | 45% | 55% | 65% | Aporte suave a GPU (~900–1100 RPM) |
| **`AIO_PUMP` (PWM)** | Antec abajo-adelante IN | 45% | 70% | 85% | Aire frío directo a la GPU en gaming |

- [ ] **Color Rojo Sólido:** al entrar a Windows (`Armoury Crate / Aura Sync`) o CachyOS (`OpenRGB`), fijar **Rojo Sólido** (`#ff1e3c`) en RAM y `ADD_GEN2` (y si usás Plan B, tocar el botón Reset/LED del gabinete hasta empatar los Sharkoon en rojo fijo).
