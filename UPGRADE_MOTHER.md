# Upgrade Definitivo: ASUS ROG Strix B550-F + Sharkoon AK6 RGB (30/12/2026)

> **Propósito de este archivo:** Dejar documentado el estado definitivo del upgrade, la logística de la mother y el plan completo de ventiladores/cableado para retomar en casa y usar como **contexto directo para pedir ayuda a la IA durante el armado**.
>
> **Nota de privacidad:** Por ser un repositorio público, se omiten datos personales y de cuenta (código de casillero, número de pedido, terminación de tarjeta y nombre legal completo).

---

## 1. Contexto Rápido para la IA (Resumen Ejecutivo)

- **Motherboard definitiva — COMPRADA:** **ASUS ROG Strix B550-F Gaming WiFi II** (`B09GP7P1XS`), comprada en Amazon US por **USD 162.00** vía courier PuntoMio (Uruguay).
- **Gabinete definitivo — ELEGIDO:** **Sharkoon AK6 RGB Black** (ATX panorámico doble vidrio, **USD 83** en Banifox Uruguay; pendiente de compra local).
- **Motivo del upgrade:** Reemplazar la `Gigabyte B550M Aorus Elite AX rev. 1.3` (ver `CASO_TECNICO_REINICIOS_PC.md`) y pasar a formato ATX.
- **Estética y ubicación:** Todo en **negro + rojo sólido** (sin efecto arcoíris). La torre va **arriba del escritorio, a la derecha** (el panel I/O lateral abajo-izquierda del Sharkoon queda directo al lado del mouse).
- **Sistemas operativos:** Dual-boot **Windows 11 + CachyOS Linux**.
- **Hardware que se mantiene:**
  - **CPU:** AMD Ryzen 7 5800XT (AM4)
  - **GPU (modelo exacto confirmado):** **Gigabyte Radeon RX 6800 XT GAMING OC 16G** (`GV-R68XTGAMING OC-16GD`, `286 × 118 × 58 mm`, `2× DP 1.4a + 2× HDMI 2.1`, Dual BIOS) *(pendiente reflejar en `build_actual/especificaciones_pc.csv` al completar el armado)*
  - **RAM:** Silicon Power Zenith RGB 32 GB (2×16 GB) DDR4 3600 MHz CL18
  - **Fuente:** DeepCool PN850M 850 W 80+ Gold ATX 3.1 (`140 mm` de largo)
  - **SSD:** Samsung 990 EVO Plus NVMe M.2 PCIe 4.0
  - **Cooler CPU:** ID-Cooling SE-214-XT Black (`150 mm` de alto)
- **Gabinete anterior (para vender):** `Gigabyte C102 Glass` (`45 × 21 × 45 cm`, solo Micro-ATX) + sus `2× ventiladores Gigabyte 3-pin` originales (~USD 30–35 en Uruguay).

---

## 2. Motherboard Definitiva (Comprada) y Seguimiento Amazon + PuntoMio

### Especificaciones clave (`ASUS ROG Strix B550-F Gaming WiFi II`)
- **VRM:** `12+2 teamed 50A DrMOS` (sobrado para Ryzen 7 5800XT).
- **Conectividad trasera:** 8 USB (`2× USB 2.0`, `4× USB 3.2 Gen 1 Type-A`, `1× USB 3.2 Gen 2 Type-A`, `1× USB 3.2 Gen 2 Type-C` 10 Gbps), Intel I225-V 2.5G LAN, Wi-Fi 6E + BT 5.2, audio SupremeFX S1220A, óptico S/PDIF, botón **BIOS FlashBack**.
- **Almacenamiento y extras:** `1× M.2 PCIe 4.0 x4` (`M.2_1`) + `1× M.2 PCIe 3.0 x4` (`M.2_2`), ambos con disipador; `6× SATA III`; Q-LEDs de diagnóstico; escudo I/O preinstalado.
- **Headers internos de ventiladores y RGB:**
  - `1× CPU_FAN` (4-pin PWM) + `1× CPU_OPT` (4-pin PWM) + `1× AIO_PUMP` (4-pin PWM) + `3× CHA_FAN` (4-pin PWM).
  - **`1× ADD_GEN2` (5V 3-pin ARGB)** y **`2× Aura RGB` (12V 4-pin)**.
  - `2× USB 2.0` + `1× USB 3.2 Gen 1` (**sin** cabezal interno USB-C frontal).

*(Por qué ganó: la `MSI MAG B550 Tomahawk MAX WiFi` estaba sin stock directo de Amazon — terceros desde USD 225 fuera de franquicia — y la versión no-MAX reciente es recortada a `8+2+1 50A`).*

### Detalles de la compra (Amazon US + PuntoMio)

| Concepto | Valor |
| :--- | :--- |
| Subtotal producto en Amazon (`Amazon.com`, ASIN `B09GP7P1XS`) | **USD 162.00** |
| Envío Miami (prueba gratis 30 días Amazon Prime) | **USD 0.00** |
| Impuestos Florida (Tax-Free automático PuntoMio) | **USD 0.00** |
| **Total cobrado en Amazon** | **USD 162.00** |
| Cupo restante franquicia (límite USD 200 origen USA, 0% IVA) | **USD 38.00** *(apuntar a USD 35–37 máx. si se agrega algo liviano)* |
| Flete estimado PuntoMio (~1,8–2,0 kg reales: `USD 16/kg + USD 5 + 10% TFSPU`) | **~USD 37–41** (retiro en Av. Rivera 5858) / **+USD 5** envío MVD |
| **Total estimado puesto en Uruguay** | **~USD 199–203** (retiro) / **~USD 204–208** (envío MVD) |
| Comparativa vs Tiendamia estándar | USD 219 → **ahorro ~USD 11–20** y llegada más rápida |

- **Dirección configurada:** Depósito PuntoMio Miami (`1350 NW 121st Ave, Miami, FL`, tu casillero PuntoMio), marcado como **Negocio**, horario **Lun–Vie 10:00–18:30**, cerrado fines de semana y feriados federales. *(Amazon ajustó el ZIP+4 de `33182-1542` a `33182-1536`, manteniendo el Tax-Free en **USD 0.00**).*
- **Cronograma estimado:**
  - Entrega inicial estimada Amazon: sábado 2/01/2027 → reprogramable al **lunes 4/01/2027** (depósito cerrado fin de semana).
  - Ingreso al panel PuntoMio: lunes 4 al miércoles 6/01/2027 (hasta 72 hs hábiles tras entrega).
  - Vuelos MIA → UY: **martes y viernes**.
  - **Llegada estimada en Uruguay:** **11 al 14 de enero de 2027** (mejor caso si engancha vuelo del martes 5: **7–8 de enero**, considerando feriado de Reyes el 6/01).
  - Consume **1 de las 3 franquicias anuales 2027** (Decreto 50/026).
- **Recordatorios activos en el chat (hora Uruguay):**
  - **Sábado 2/01/2027 — 11:00 hs:** revisar si Amazon envió/entregó, bajar PDF si ya salió y cancelar prueba de Prime si corresponde.
  - **Lunes 4/01/2027 — 12:00 hs:** confirmar entrega en Miami, cancelar Prime si sigue activo, bajar PDF final y esperar el mail de PuntoMio.

### Checklist pendiente de envío
- [ ] *(Opcional, durante la ventana de Amazon)* Si se suma algo liviano (ej. PTM7950 / pasta térmica o compra de hermana) por **máx. USD 35–37**: usar **tu tarjeta titular**, origen USA/Prime, envío **USD 0.00**, tax **USD 0.00**, suma total **≤ USD 200.00**. **NO agregar prohibidos MSP/Aduana** (cosméticos, maquillaje, cremas, shampoo, perfumes, lentes de sol, vitaminas/suplementos, alimentos, depiladoras, afeitadoras, sprays → retienen todo el paquete y cobran 60%).
- [ ] En PuntoMio, verificar **CI vigente (con vencimiento)** y preferencia de entrega (retiro gratis Av. Rivera 5858 o envío MVD +USD 5).
- [ ] Cuando Amazon marque **Enviado**, bajar factura final PDF: `Tus pedidos → Ver recibo → Imprima esta página para sus registros → Guardar como PDF`.
- [ ] **Cancelar prueba gratis de Amazon Prime** antes del **29/01/2027** (evita **USD 14.99**): `Cuenta → Prime → Administrar membresía → Finalizar membresía` → elegir **finalizar al término de la prueba** (no *pausar*).
- [ ] Al recibir el mail de PuntoMio (no hay pre-alerta previa): subir el PDF, declarar **USD 162.00** (o suma final) bajo **Franquicia** y pagar el flete.

---

## 3. Gabinete Definitivo — Sharkoon AK6 RGB Black (USD 83, Banifox)

- **Estado:** Elegido como definitivo (pendiente de compra local en Banifox).
- **Dimensiones:** `43,5 prof × 22,5 ancho × 48,5 alto cm` (entra perfecto en el escritorio; 1,5 cm más corto de profundidad que el C102 actual).
- **Clearances verificados:**
  - **GPU:** hasta **410 mm** *(RX 6800 XT = 286 mm → sobran **12,4 cm** + incluye **soporte anti-sag**).*
  - **Cooler CPU:** hasta **170 mm** *(SE-214-XT = 150 mm).*
  - **Fuente:** hasta **235 mm** *(PN850M = 140 mm → deja ~10 cm libres adelante dentro del túnel).*
  - **Radiadores:** techo hasta 360 mm; soporte para mothers ATX, Micro-ATX, Mini-ITX y BTF.
  - **Capacidad de ventiladores:** hasta **9× 120 mm** (`3` lateral, `3` techo, `1` trasero, `2` abajo sobre cubierta de PSU).
- **Incluye de fábrica:**
  - **4× ventiladores 120 mm PWM ARGB reales**: **`3× reverse-blade`** en el lateral (meten aire mostrando la cara linda) + **`1×` normal** atrás.
  - **Hub/controlador integrado:** `4 puertos PWM` + `4 puertos 5V ARGB` (alimentado por SATA, sincronizable con **ASUS Aura Sync** o 22 modos manuales vía botón Reset).
- **Panel I/O lateral abajo-izquierda:** `2× USB 3.0`, `1× USB-C`, audio combo TRRS, Power y Reset/LED. Como el gabinete va arriba del escritorio a la derecha, queda comodísimo al lado del mouse.
  - *Nota:* el cable **USB-C interno** queda desconectado y guardado atrás porque la ROG Strix B550-F no tiene cabezal interno USB-C (los 2 USB 3.0, audio y botones funcionan normal; a futuro se puede habilitar con un adaptador PCIe x1 interno de ~USD 10–15).

---

## 4. Plan Completo de Ventiladores, Airflow y Conexiones (Guía de Armado)

### Inventario total disponible (12 ventiladores)
- `4× Sharkoon ARGB PWM` (de fábrica en el AK6: `3× reverse` + `1×` normal)
- `5× Antec ARGB` (tuyos actuales: 3 al frente, 1 atrás, 1 en cooler CPU)
- `1× ID-Cooling PWM` negro sin luces (tuyo actual, del cooler)
- `2× Gigabyte` negros 3-pin (originales del gabinete C102)

### Configuración definitiva elegida — Armado "Full" (`5 IN / 4 OUT` + 1 CPU = 10 regulables)

| Posición | Cantidad y Modelo | Dirección | RPM sugeridas (BIOS) | Conexión |
| :--- | :--- | :---: | :--- | :--- |
| **Lateral (3 slots)** | `3× Sharkoon Reverse ARGB PWM` | **IN** (entra frío) | Curva estándar | Hub Sharkoon → **`CHA_FAN1`** |
| **Abajo delantero** *(sobre hueco vacío)* | `1× Antec ARGB` | **IN** (directo a GPU) | Curva estándar | Splitter/hub Antec → **`CHA_FAN2`** |
| **Abajo trasero** *(sobre chapa PSU)* | `1× ID-Cooling PWM` negro | **IN** (apoyo GPU) | Moderadas (**~900–1100**) | Directo a **`CHA_FAN3`** |
| **Techo (3 slots)** | `3× Antec ARGB` | **OUT** (sale calor) | **Bajas (~700–900)** | Splitter/hub Antec → **`CHA_FAN2`** |
| **Trasero (1 slot)** | `1× Sharkoon ARGB PWM` | **OUT** (sale calor) | Curva estándar | Hub Sharkoon → **`CHA_FAN1`** |
| **Cooler CPU (SE-214-XT)** | `1× Antec ARGB` | `→` hacia atrás | Curva CPU estándar | Directo a **`CPU_FAN`** |
| **Sobrantes (2)** | `2× Gigabyte` negros 3-pin | — | — | Quedan en el **C102** para venderlo completo |

*(Balance: **`5 IN / 4 OUT` = presión positiva**, entra menos polvo y los 3 Antec del techo a bajas RPM mantienen la estética roja sin robarle aire fresco al cooler del CPU).*

### Esquema rápido del flujo de aire (vista lateral)

```text
           Techo: [ Antec ] [ Antec ] [ Antec ]  -> OUT (bajas RPM ~700-900)
                      ^         ^         ^
   OUT <- [Sharkoon]   [214+Antec] <-  [RAM]      <- [Sharkoon Rev] <- IN
                       [=== RX 6800 XT ===]       <- [Sharkoon Rev] <- IN
                         (~4,5-5 cm libres)       <- [Sharkoon Rev] <- IN
                      [ID-Cool*]   [Antec]
                          ^           ^
          ------------ cubierta PSU (cerrada) ----------------------------
          [ DeepCool PN850M (14 cm) ]   ( espacio vacio ~10 cm )
            ^                   |
     IN frío (abajo)       OUT (atrás)     *ID-Cooling a RPM moderadas
```

### Detalles físicos y advertencias críticas para el armado
1. **No toca la GPU ni sus cables:** En mother ATX sobran 3 slots (~7–7,5 cm) entre la RX 6800 XT y la cubierta de la fuente; un ventilador mide 2,5 cm → quedan **~4,5–5 cm libres**. Los cables PCIe `2× 8-pin` pasan lejos de las aspas.
2. **La fuente NO tira aire caliente hacia arriba:** La `DeepCool PN850M` va con su ventilador **mirando hacia abajo** (toma aire frío de abajo y lo expulsa por atrás). Su tapa superior es cerrada. **Tip:** si no usás discos HDD de 3,5", **sacá la jaula de discos** del túnel inferior para dejar el máximo espacio vacío bajo el fan delantero (`Antec`).
3. **Orden de montaje crítico (cables inferiores):** Enchufá **primero** todos los cables del borde inferior de la ROG Strix (`F_PANEL`, `HD_AUDIO`, `USB 2.0`, `ADD_GEN2`, `CHA_FAN3`) y **recién después** atornillá el `ID-Cooling` inferior trasero.
4. **⚠️ ADVERTENCIA ARGB (5V vs 12V):** La ROG Strix B550-F WiFi II tiene **1 solo cabezal `ADD_GEN2` (5V, 3-pin)** y **`2× Aura RGB` (12V, 4-pin)**.
   - **NUNCA enchufes ventiladores o hubs 5V ARGB en un header de 12V** (quema los LEDs).
   - Para controlar todos en **rojo sólido** por software: uní el cable sync del hub Sharkoon + el splitter/hub Antec en el **mismo cabezal `ADD_GEN2` (5V)** usando un splitter/daisy-chain 5V 3-pin *(o, si falta splitter, dejá los Antec en `ADD_GEN2` y el hub Sharkoon en rojo fijo usando el botón Reset del gabinete)*.
5. **Alternativas rápidas si al armar preferís ajustar algo:**
   - **Alt. 1 (`4 IN / 4 OUT` — 9 fans todos ARGB):** igual al armado "Full" pero dejando libre el lugar inferior trasero (cero riesgo de apretar cables inferiores; sobran `2× Gigabyte` + `1× ID-Cooling`).
   - **Alt. 2 (`5 IN / 3 OUT` — máx. aire fresco CPU/GPU):** techo con solo `2× Antec` atrás/medio (hueco delantero del techo libre para que nada robe aire fresco al CPU) y los 2 lugares de abajo activos.

---

## 5. Checklist del Día del Armado y Puesta a Punto

- [ ] **Eléctrico:** Conectar la jabalina y pasar el cuarto al disyuntor diferencial antes de estrenar la mother nueva (ver `DIAGNOSTICO_ELECTRICO_PC.md`).
- [ ] **Compra local:** Retirar el **Sharkoon AK6 RGB Black** (Banifox, USD 83).
- [ ] **BIOS / CPU:** Probar arranque con el Ryzen 7 5800XT; si requiere versión más nueva de BIOS, usar **BIOS FlashBack** (pendrive FAT32 en el puerto trasero marcado).
- [ ] **Configuración BIOS inicial:**
  - RAM en slots **A2 / B2** + activar **D.O.C.P. 3600 MHz**.
  - **CSM desactivado** (UEFI puro) + **Above 4G Decoding / Re-Size BAR** activado.
  - Curvas PWM: `CHA_FAN2` (techo Antec + abajo delantero) moderado/bajo ~700–900 RPM en reposo/juego suave *(o si querés independencia total entre techo y abajo delantero, pasá el Antec abajo delantero junto al `CHA_FAN3` con un splitter PWM)*; `CHA_FAN3` (`ID-Cooling`) ~900–1100 RPM.
- [ ] **NVMe:** Instalar el Samsung 990 EVO Plus en **`M.2_1`** (slot superior PCIe 4.0) y **retirar el film protector** del pad térmico del disipador.
- [ ] **GPU:** Aprovechar el desarme para **repastear la RX 6800 XT** (hotspot previo 109 °C / delta 35 °C → PTM7950 o pasta densa) e instalar el **soporte anti-sag** que trae el Sharkoon.
- [ ] **RGB rojo sólido:** Configurar vía **Armoury Crate / Aura Sync** (Windows 11) u **OpenRGB** (CachyOS Linux).
- [ ] **Venta gabinete viejo:** Dejar los `2× Gigabyte 3-pin` instalados en el `Gigabyte C102 Glass` y publicarlo completo (~USD 30–35).
- [ ] **Documentación del repo:** Una vez armado y validado, actualizar `build_actual/especificaciones_pc.csv` (y regenerar `Planilla_PC_Mateo.xlsx` solo si se pide expresamente según `AGENTS.md`).
