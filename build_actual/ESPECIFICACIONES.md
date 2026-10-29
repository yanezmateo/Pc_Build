# 🖥️ Ficha Técnica y Planilla de Hardware - PC Mateo (100% Confirmado)

Configuración completa de hardware, análisis térmico del disipador **ID-Cooling SE-214-XT Black**, configuración de los 7 ventiladores de chasis, balance energético y checklist de armado.

---

## 📊 1. Ficha Técnica Completa

| Categoría | Componente | Marca | Modelo Exacto | Especificaciones Clave | Consumo Est. | Estado |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: |
| **Procesador** | CPU | AMD | **Ryzen 7 5800XT** | 8 Núcleos / 16 Hilos • 3.8 GHz Base / 4.8 GHz Boost • 32 MB L3 Cache • Socket AM4 | 105 W | ✅ Confirmado |
| **Placa Madre** | Motherboard | Gigabyte | **B550M Aorus Elite AX** | Micro-ATX • Socket AM4 • Wi-Fi 6E + Bluetooth • 2x M.2 PCIe 4.0 • Q-Flash Plus | 35 W | ✅ Confirmado |
| **Tarjeta Gráfica** | GPU | AMD | **Radeon RX 6800 XT** | 16 GB GDDR6 • Bus 256-bit • RDNA 2 • 72 CUs • 128 MB Infinity Cache • Ray Tracing | 300 W | ✅ Confirmado |
| **Memoria RAM** | RAM DDR4 | Silicon Power | **Zenith RGB 32GB (2x16GB)** | 32 GB (2x16GB) • DDR4 3600 MHz • CL18 (1.35V) • Dual Channel • Disipador Aluminio + RGB | 8 W | ✅ Confirmado |
| **Fuente de Poder** | PSU | DeepCool | **PN850M 80+ Gold** | 850 Watts continuos • Certificación 80 Plus Gold • Full Modular • ATX 3.1 / PCIe 5.1 | 850 W Cap. | ✅ Confirmado |
| **Almacenamiento** | SSD M.2 NVMe | Samsung | **990 EVO Plus** | M.2 2280 PCIe 4.0 x4 / PCIe 5.0 x2 • Hasta 7.250 MB/s lectura • V-NAND TLC | 6 W | ✅ Confirmado |
| **Gabinete** | Case / Chasis | Gigabyte | **C102 Glass Mesh** | Mid Tower • Frontal de Malla (Mesh) de alto flujo • Vidrio templado lateral • GPU max 410mm | 5 W | ✅ Confirmado |
| **Disipador CPU** | Cooler Torre | ID-Cooling | **SE-214-XT Black** | Torre individual • 4 heatpipes direct touch de cobre • Ventilador 120mm PWM ARGB (500-1500 RPM) | 5 W | ✅ Confirmado |
| **Ventilación** | Fans de Chasis | Configuración 7x | **3 IN Front / 3 OUT Top / 1 OUT Rear** | 3x frontales admisión + 3x superiores extracción + 1x trasero extracción | 15 W | ✅ Confirmado |

---

## ❄️ 2. Diagnóstico Térmico: ¿Es Buena Tu Refrigeración?

### ✅ Lo Bueno:
- **Disipador ID-Cooling SE-214-XT Black:** Es uno de los coolers con mejor relación precio/rendimiento del mercado. Tiene 4 heatpipes de contacto directo de cobre y aletas de aluminio con un ventilador de 120mm PWM. Para **gaming** mantendrá al Ryzen 7 5800XT en temperaturas perfectamente seguras de **68°C a 76°C**.
- **Gabinete Gigabyte C102 Glass Mesh:** Su frontal perforado tipo rejilla (mesh) permite que los 3 ventiladores frontales aspiren abundante aire fresco del exterior sin restricciones.

### ⚠️ Ajustes Cruciales de Flujo de Aire (Airflow):
1. **Presión de Aire Negativa vs Positiva:**
   - Actualmente tienes **3 ventiladores metiendo aire (IN)** y **4 ventiladores sacando aire (OUT)** (3 arriba + 1 atrás).
   - Cuando hay más extracción que admisión se genera **presión negativa**, lo cual succiona polvo microscópico por cada ranura y rendija no filtrada del gabinete.
   - **Solución Recomendada:** En la BIOS (apartado *Smart Fan 6* de Gigabyte) o por software, configura los **3 ventiladores frontales a una velocidad moderada-alta (ej. 55-70%)** y los **superiores a una velocidad más lenta (ej. 40-50%)**. De ese modo entra más aire del que sale (presión positiva) y mantendrás el gabinete libre de polvo.
2. **Cuidado con el ventilador superior delantero:**
   - Si colocas un ventilador arriba en la posición más cercana al frente sacando aire, **puede expulsar el aire frío que acaba de meter el ventilador frontal superior antes de que llegue al cooler del CPU**. Si notas que el CPU levanta temperatura, considera dejar los 2 ventiladores superiores traseros en extracción y el primero apagado o a revoluciones mínimas.
3. **El Secreto para el Ryzen 7 5800XT: Undervolt con PBO Curve Optimizer:**
   - El Ryzen 7 5800XT concentra 8 núcleos en un solo chiplet (CCD) muy pequeño, por lo que suele tener picos térmicos agresivos.
   - Entra al BIOS -> *Precision Boost Overdrive (PBO)* -> *Curve Optimizer* -> Selecciona **All Cores, Negative, valor 15 o 20**.
   - Esto le quita un exceso de voltaje milimétrico sin bajar las frecuencias: **baja entre 6°C y 9°C la temperatura** y permite que mantenga sus 4.8 GHz de Boost por más tiempo.

---

## 🔌 3. ¿Falta Algo Más? Checklist Final para el Armado

Antes de cerrar y encender, verifica los siguientes puntos:

1. **Hub o Splitters para los 7 Ventiladores:**
   - Tu placa madre **Gigabyte B550M Aorus Elite AX** cuenta con:
     - 1x cabezal `CPU_FAN` (para el ID-Cooling)
     - 1x cabezal `CPU_OPT` (opcional/bomba)
     - 3x cabezales `SYS_FAN` (para ventiladores de gabinete)
     - 2x cabezales `D_LED` (ARGB 5V de 3 pines)
   - Para conectar **7 ventiladores de gabinete**, necesitarás que tus ventiladores tengan conectores puente (daisy-chain) o disponer de un **Fan Hub PWM + ARGB** (generalmente incluido en packs de ventiladores o accesible por pocos dólares).
2. **Plástico de la Base del Cooler:**
   - **¡MUY IMPORTANTE!** Retira la pegatina/film transparente de plástico que protege la base de cobre del ID-Cooling SE-214-XT antes de colocar la pasta térmica sobre el procesador.
3. **Pasta Térmica:**
   - El cooler ID-Cooling incluye un tubito de pasta térmica. Aplica una cantidad del tamaño de una arveja en el centro del procesador.
4. **Cables PCIe Individuales:**
   - Conecta **2 cables PCIe de 8 pines separados** desde la fuente DeepCool PN850M hacia la RX 6800 XT (evita usar un solo cable bifurcado).
5. **Memoria RAM en Dual Channel:**
   - Conecta los módulos de la RAM Silicon Power en las ranuras **DDR4_A2 y DDR4_B2** (las ranuras 2 y 4 desde el procesador).
   - En el primer encendido, entra a la BIOS y activa **XMP** para fijarlas a 3600MHz CL18.
6. **Slot M.2:**
   - Instala el Samsung 990 EVO Plus en el slot superior (`M2A_CPU`) con su disipador térmico metálico atornillado.
7. **Periféricos y Software:**
   - Cable DisplayPort 1.4 conectado a la **tarjeta gráfica RX 6800 XT** (no a la placa madre, ya que el 5800XT no tiene video integrado).
   - Pendrive USB con el instalador de Windows 11.
