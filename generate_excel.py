import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# Styles
font_title = Font(name="Segoe UI", size=16, bold=True, color="1E293B")
font_subtitle = Font(name="Segoe UI", size=10, italic=True, color="64748B")
font_section = Font(name="Segoe UI", size=12, bold=True, color="FFFFFF")
font_header = Font(name="Segoe UI", size=11, bold=True, color="FFFFFF")
font_body = Font(name="Segoe UI", size=10, color="0F172A")
font_body_bold = Font(name="Segoe UI", size=10, bold=True, color="0F172A")
font_badge_ok = Font(name="Segoe UI", size=9, bold=True, color="065F46")
font_badge_warn = Font(name="Segoe UI", size=9, bold=True, color="92400E")

fill_header = PatternFill(start_color="1E293B", end_color="1E293B", fill_type="solid")
fill_zebra = PatternFill(start_color="F8FAFC", end_color="F8FAFC", fill_type="solid")
fill_white = PatternFill(start_color="FFFFFF", end_color="FFFFFF", fill_type="solid")
fill_badge_ok = PatternFill(start_color="D1FAE5", end_color="D1FAE5", fill_type="solid")
fill_badge_warn = PatternFill(start_color="FEF3C7", end_color="FEF3C7", fill_type="solid")
fill_accent = PatternFill(start_color="2563EB", end_color="2563EB", fill_type="solid")
fill_card = PatternFill(start_color="EEF2F6", end_color="EEF2F6", fill_type="solid")

thin_border_side = Side(style='thin', color="CBD5E1")
thin_border = Border(left=thin_border_side, right=thin_border_side, top=thin_border_side, bottom=thin_border_side)

align_center = Alignment(horizontal="center", vertical="center")
align_left = Alignment(horizontal="left", vertical="center")
align_right = Alignment(horizontal="right", vertical="center")
align_wrap_left = Alignment(horizontal="left", vertical="center", wrap_text=True)

# ----------------- SHEET 1: Ficha Técnica -----------------
ws1 = wb.active
ws1.title = "Ficha Técnica"
ws1.views.sheetView[0].showGridLines = True

# Header Title Block
ws1.merge_cells("A2:G2")
ws1["A2"] = "INVENTARIO Y ESPECIFICACIONES DE HARDWARE - PC MATEO (100% COMPLETO)"
ws1["A2"].font = font_title
ws1["A2"].alignment = align_left

ws1.merge_cells("A3:G3")
ws1["A3"] = "Configuración actual confirmada, características clave, consumo energético y estado de montaje."
ws1["A3"].font = font_subtitle
ws1["A3"].alignment = align_left

headers_s1 = ["Categoría", "Componente", "Marca", "Modelo Exacto", "Especificaciones Clave", "TDP / Consumo Est.", "Estado"]
row_h = 5
for col_idx, h in enumerate(headers_s1, 1):
    cell = ws1.cell(row=row_h, column=col_idx, value=h)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center if col_idx in [1, 3, 6, 7] else align_left
    cell.border = thin_border
ws1.row_dimensions[row_h].height = 28

components_data = [
    ("Procesador (CPU)", "CPU", "AMD", "Ryzen 7 5800XT", "8 Núcleos / 16 Hilos • 3.8 GHz Base / 4.8 GHz Boost • 32 MB L3 Cache • Socket AM4", 105, "Confirmado"),
    ("Placa Madre", "Motherboard", "Gigabyte", "B550M Aorus Elite AX", "Chipset AMD B550 • Factor Micro-ATX • Socket AM4 • Wi-Fi 6E + Bluetooth • 2x M.2 PCIe 4.0 • Q-Flash Plus", 35, "Confirmado"),
    ("Tarjeta Gráfica", "GPU", "AMD", "Radeon RX 6800 XT", "16 GB GDDR6 • Bus 256-bit • Arquitectura RDNA 2 • 72 CUs • 128 MB Infinity Cache • Ray Tracing", 300, "Confirmado"),
    ("Memoria RAM", "RAM DDR4", "Silicon Power", "Zenith RGB 32GB (2x16GB)", "32 GB (2x16 GB) DDR4 • 3600 MHz • CL18 (1.35V) • Dual Channel • Disipador aluminio + RGB • XMP 2.0", 8, "Confirmado"),
    ("Fuente de Poder", "PSU", "DeepCool", "PN850M 80+ Gold", "850 Watts de potencia continua • Certificación 80 Plus Gold • Full Modular • Soporte ATX 3.1 / PCIe 5.1", "Capacidad: 850W", "Confirmado"),
    ("Almacenamiento", "SSD M.2", "Samsung", "990 EVO Plus", "NVMe M.2 2280 PCIe 4.0 x4 / PCIe 5.0 x2 • Hasta 7.250 MB/s lectura • V-NAND TLC con DRAM-less HMB", 6, "Confirmado"),
    ("Gabinete", "Chasis / Case", "Gigabyte", "C102 Glass Mesh", "Mid Tower • Frontal de Malla (Mesh) de alto flujo de aire • Lateral Vidrio Templado • GPU hasta 410mm", 5, "Confirmado"),
    ("Cooler de CPU", "Disipador Aire", "ID-Cooling", "SE-214-XT Black", "Disipador torre individual • 4 heatpipes direct touch de cobre • Ventilador 120mm PWM ARGB (500-1500 RPM)", 5, "Confirmado"),
    ("Ventilación Chasis", "Fans Gabinete", "Configuración 7x", "3 IN Frontal / 3 OUT Top / 1 OUT Rear", "Flujo de aire continuo: 3x 120mm frontales admisión + 3x superiores extracción + 1x trasero extracción", 15, "Confirmado")
]

start_row = 6
for idx, item in enumerate(components_data):
    curr_row = start_row + idx
    fill_to_use = fill_zebra if idx % 2 == 0 else fill_white
    ws1.row_dimensions[curr_row].height = 26
    
    cat, comp, brand, model, specs, tdp, status = item
    
    c1 = ws1.cell(row=curr_row, column=1, value=cat)
    c2 = ws1.cell(row=curr_row, column=2, value=comp)
    c3 = ws1.cell(row=curr_row, column=3, value=brand)
    c4 = ws1.cell(row=curr_row, column=4, value=model)
    c5 = ws1.cell(row=curr_row, column=5, value=specs)
    c6 = ws1.cell(row=curr_row, column=6, value=f"{tdp} W" if isinstance(tdp, (int, float)) else str(tdp))
    c7 = ws1.cell(row=curr_row, column=7, value=status)
    
    for c in [c1, c2, c3, c4, c5, c6, c7]:
        c.fill = fill_to_use
        c.border = thin_border
        c.font = font_body
        
    c1.alignment = align_left
    c2.alignment = align_left
    c3.alignment = align_center
    c4.font = font_body_bold
    c4.alignment = align_left
    c5.alignment = align_wrap_left
    c6.alignment = align_center
    c7.alignment = align_center
    
    if status == "Confirmado":
        c7.fill = fill_badge_ok
        c7.font = font_badge_ok
    else:
        c7.fill = fill_badge_warn
        c7.font = font_badge_warn

# Summary Block below
sum_row = start_row + len(components_data) + 1
ws1.merge_cells(f"A{sum_row}:E{sum_row}")
ws1[f"A{sum_row}"] = "Consumo Máximo Estimado de la Configuración en Carga Completa:"
ws1[f"A{sum_row}"].font = font_body_bold
ws1[f"A{sum_row}"].alignment = align_right
ws1[f"A{sum_row}"].fill = fill_card
ws1[f"A{sum_row}"].border = thin_border

ws1[f"F{sum_row}"] = "~480 - 510 W"
ws1[f"F{sum_row}"].font = Font(name="Segoe UI", size=11, bold=True, color="1E293B")
ws1[f"F{sum_row}"].alignment = align_center
ws1[f"F{sum_row}"].fill = fill_card
ws1[f"F{sum_row}"].border = thin_border

ws1[f"G{sum_row}"] = "OK (Margen +40%)"
ws1[f"G{sum_row}"].font = font_badge_ok
ws1[f"G{sum_row}"].alignment = align_center
ws1[f"G{sum_row}"].fill = fill_badge_ok
ws1[f"G{sum_row}"].border = thin_border
ws1.row_dimensions[sum_row].height = 24

# ----------------- SHEET 2: Balance Energético -----------------
ws2 = wb.create_sheet(title="Balance Energético")
ws2.views.sheetView[0].showGridLines = True

ws2.merge_cells("A2:E2")
ws2["A2"] = "ANÁLISIS DE CONSUMO ENERGÉTICO Y FUENTE DE PODER (PSU)"
ws2["A2"].font = font_title
ws2["A2"].alignment = align_left

ws2.merge_cells("A3:E3")
ws2["A3"] = "Evaluación de la DeepCool PN850M (850W 80+ Gold) frente a la demanda del sistema con 7 ventiladores y cooler."
ws2["A3"].font = font_subtitle
ws2["A3"].alignment = align_left

headers_s2 = ["Componente / Riel", "Consumo en Reposo (Idle)", "Consumo Típico Gaming", "Consumo Pico / Estrés", "Comentarios"]
row_h2 = 5
for col_idx, h in enumerate(headers_s2, 1):
    cell = ws2.cell(row=row_h2, column=col_idx, value=h)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center if col_idx in [2, 3, 4] else align_left
    cell.border = thin_border
ws2.row_dimensions[row_h2].height = 28

power_data = [
    ("AMD Ryzen 7 5800XT (CPU)", "18 W", "75 - 90 W", "142 W (PBO máx)", "TDP base de 105W, con boost puede demandar hasta ~142W"),
    ("AMD Radeon RX 6800 XT (GPU)", "10 W", "260 - 290 W", "320 W", "Mayor consumidor del ensamble. 16GB VRAM, picos transitorios normales"),
    ("Silicon Power Zenith RGB 32GB (2x16GB)", "3 W", "6 W", "8 W", "DDR4 3600MHz CL18 con iluminación RGB"),
    ("Motherboard B550M Aorus + Wi-Fi", "15 W", "25 W", "35 W", "Alimentación de chipset, Wi-Fi 6E, audio y circuitos VRM"),
    ("Samsung 990 EVO Plus SSD", "1 W", "4 W", "6.5 W", "Muy eficiente bajo lectura/escritura PCIe 4.0"),
    ("Cooler ID-Cooling SE-214-XT + 7x Fans", "8 W", "18 W", "25 W", "Consumo combinado de 8 ventiladores de 120mm PWM + LEDs ARGB"),
]

for idx, (comp, idle, game, peak, comm) in enumerate(power_data):
    r = 6 + idx
    fill_to_use = fill_zebra if idx % 2 == 0 else fill_white
    ws2.row_dimensions[r].height = 24
    
    c1 = ws2.cell(row=r, column=1, value=comp)
    c2 = ws2.cell(row=r, column=2, value=idle)
    c3 = ws2.cell(row=r, column=3, value=game)
    c4 = ws2.cell(row=r, column=4, value=peak)
    c5 = ws2.cell(row=r, column=5, value=comm)
    
    for c in [c1, c2, c3, c4, c5]:
        c.fill = fill_to_use
        c.border = thin_border
        c.font = font_body
    c1.alignment = align_left
    c2.alignment = align_center
    c3.alignment = align_center
    c4.alignment = align_center
    c4.font = font_body_bold
    c5.alignment = align_wrap_left

# Totals row
ws2.row_dimensions[13].height = 26
ws2.cell(row=13, column=1, value="TOTAL ESTIMADO").font = font_header
ws2.cell(row=13, column=1).fill = fill_header
ws2.cell(row=13, column=1).alignment = align_left
ws2.cell(row=13, column=1).border = thin_border

ws2.cell(row=13, column=2, value="~55 W").font = font_header
ws2.cell(row=13, column=2).fill = fill_header
ws2.cell(row=13, column=2).alignment = align_center
ws2.cell(row=13, column=2).border = thin_border

ws2.cell(row=13, column=3, value="~390 - 440 W").font = font_header
ws2.cell(row=13, column=3).fill = fill_header
ws2.cell(row=13, column=3).alignment = align_center
ws2.cell(row=13, column=3).border = thin_border

ws2.cell(row=13, column=4, value="~540 W").font = font_header
ws2.cell(row=13, column=4).fill = fill_header
ws2.cell(row=13, column=4).alignment = align_center
ws2.cell(row=13, column=4).border = thin_border

ws2.cell(row=13, column=5, value="Excelente margen frente a la fuente de 850W (+340W libres)").font = font_header
ws2.cell(row=13, column=5).fill = fill_header
ws2.cell(row=13, column=5).alignment = align_left
ws2.cell(row=13, column=5).border = thin_border

# Metrics boxes
metrics = [
    ("Capacidad Total PSU", "850 Watts (DeepCool PN850M Gold)"),
    ("Carga en Gaming Real", "Aprox. 45% - 51% de la capacidad total"),
    ("Punto Óptimo de Eficiencia", "La certificación 80 Plus Gold logra su máxima eficiencia (~92%) justo al 50% de carga"),
    ("Margen de Seguridad Libre", "Aprox. 310 - 350 Watts libres (ideal para picos de GPU y longevidad de la fuente)")
]

for idx, (m_title, m_desc) in enumerate(metrics):
    mr = 16 + idx
    ws2.row_dimensions[mr].height = 22
    ws2.merge_cells(start_row=mr, start_column=1, end_row=mr, end_column=2)
    cell_t = ws2.cell(row=mr, column=1, value=m_title)
    cell_t.font = font_body_bold
    cell_t.fill = fill_card
    cell_t.border = thin_border
    cell_t.alignment = align_left
    
    ws2.merge_cells(start_row=mr, start_column=3, end_row=mr, end_column=5)
    cell_d = ws2.cell(row=mr, column=3, value=m_desc)
    cell_d.font = font_body
    cell_d.fill = fill_white
    cell_d.border = thin_border
    cell_d.alignment = align_left

# ----------------- SHEET 3: Compatibilidad y Recomendaciones -----------------
ws3 = wb.create_sheet(title="Compatibilidad y Notas")
ws3.views.sheetView[0].showGridLines = True

ws3.merge_cells("A2:E2")
ws3["A2"] = "DIAGNÓSTICO TÉCNICO, CLAVES DE MONTAJE Y RECOMENDACIONES"
ws3["A2"].font = font_title
ws3["A2"].alignment = align_left

ws3.merge_cells("A3:E3")
ws3["A3"] = "Revisión completa de la refrigeración, flujo de aire, conexiones y optimizaciones para el primer encendido."
ws3["A3"].font = font_subtitle
ws3["A3"].alignment = align_left

headers_s3 = ["Área", "Aspecto a Considerar", "Estado Actual", "Recomendación / Solución Técnica", "Prioridad"]
row_h3 = 5
for col_idx, h in enumerate(headers_s3, 1):
    cell = ws3.cell(row=row_h3, column=col_idx, value=h)
    cell.font = font_header
    cell.fill = fill_header
    cell.alignment = align_center if col_idx in [1, 3, 5] else align_left
    cell.border = thin_border
ws3.row_dimensions[row_h3].height = 28

notes_data = [
    ("Refrigeración CPU", "ID-Cooling SE-214-XT Black", "100% Compatible", "Cooler suficiente para gaming (mantendrá el 5800XT en 68-76°C). Recomendación pro: En el BIOS activa PBO Curve Optimizer en -15 o -20 All Core. Esto reduce temperaturas en 6-8°C sin perder rendimiento. ¡Recuerda retirar el film plástico de la base del cooler antes de montarlo!", "Importante"),
    ("Flujo de Aire (Airflow)", "Presión de 7 Ventiladores (3 IN / 4 OUT)", "Optimizable", "Tienes 3 ventiladores de entrada y 4 de salida (presión negativa que atrae polvo). Ajusta la curva en el BIOS: los 3 frontales un poco más rápidos que los superiores, o desactiva el ventilador superior delantero para que no robe aire fresco al cooler.", "Media"),
    ("Conexión Eléctrica Fans", "Cabezales PWM y ARGB en Motherboard", "Verificar", "La placa B550M tiene 3 cabezales SYS_FAN y 1 CPU_FAN. Para conectar 7 fans necesitarás un Fan Hub o cables splitter en Y / daisy chain para conectarlos todos y sincronizar el RGB con Gigabyte RGB Fusion.", "Importante"),
    ("Memoria RAM", "Silicon Power Zenith RGB 32GB 3600MHz", "100% Compatible", "Instalar en las ranuras DDR4_A2 y DDR4_B2 (slots 2 y 4) para habilitar Dual Channel. Activar el perfil XMP/DOCP a 3600MHz en BIOS para lograr sincronía 1:1 con el Infinity Fabric a 1800MHz.", "Verificado"),
    ("Procesador / BIOS", "Compatibilidad CPU 5800XT con B550", "Requiere BIOS reciente", "Si la placa viene con una versión de BIOS anterior a la salida del 5800XT, usa el botón trasero Q-Flash Plus con un pendrive USB para actualizar la BIOS sin requerir CPU previa.", "Media"),
    ("Almacenamiento M.2", "Ranura M.2 para Samsung 990 EVO Plus", "100% Compatible", "Instalar el SSD en el slot superior M2A_CPU con su disipador térmico para operar a velocidad PCIe 4.0 x4 nativa directa (hasta 7.250 MB/s).", "Verificado"),
    ("Alimentación Tarjeta", "Cables PCIe para Radeon RX 6800 XT", "100% Compatible", "Conectar dos cables PCIe de 8 pines individuales (no usar un solo cable bifurcado en daisy chain) desde la DeepCool PN850M para evitar caídas de voltaje en picos gráficos.", "Verificado"),
    ("Pasta Térmica", "Aplicación en el Ryzen 7 5800XT", "Incluida con Cooler", "El ID-Cooling SE-214-XT incluye un tubito de pasta térmica. Aplicar un punto del tamaño de una arveja en el centro del procesador o método cruzado para cobertura total del IHS.", "Verificado")
]

for idx, (area, aspect, status, reco, prio) in enumerate(notes_data):
    r = 6 + idx
    fill_to_use = fill_zebra if idx % 2 == 0 else fill_white
    ws3.row_dimensions[r].height = 36
    
    c1 = ws3.cell(row=r, column=1, value=area)
    c2 = ws3.cell(row=r, column=2, value=aspect)
    c3 = ws3.cell(row=r, column=3, value=status)
    c4 = ws3.cell(row=r, column=4, value=reco)
    c5 = ws3.cell(row=r, column=5, value=prio)
    
    for c in [c1, c2, c3, c4, c5]:
        c.fill = fill_to_use
        c.border = thin_border
        c.font = font_body
        
    c1.alignment = align_left
    c2.font = font_body_bold
    c2.alignment = align_left
    c3.alignment = align_center
    c4.alignment = align_wrap_left
    c5.alignment = align_center
    
    if prio == "Alta":
        c5.fill = PatternFill(start_color="FEE2E2", end_color="FEE2E2", fill_type="solid")
        c5.font = Font(name="Segoe UI", size=9, bold=True, color="991B1B")
    elif prio == "Verificado":
        c5.fill = fill_badge_ok
        c5.font = font_badge_ok
    elif prio == "Importante":
        c5.fill = PatternFill(start_color="DBEAFE", end_color="DBEAFE", fill_type="solid")
        c5.font = Font(name="Segoe UI", size=9, bold=True, color="1E40AF")
    else:
        c5.fill = fill_badge_warn
        c5.font = font_badge_warn

# Column Auto-fit with margins
sheets = [
    (ws1, [20, 16, 14, 25, 48, 20, 16]),
    (ws2, [32, 22, 22, 22, 45]),
    (ws3, [22, 30, 22, 50, 16])
]

for ws, widths in sheets:
    for idx, width in enumerate(widths, 1):
        col_letter = get_column_letter(idx)
        ws.column_dimensions[col_letter].width = width

output_path = r"c:\Users\im5490490\Desktop\Mateo\PC\Planilla_PC_Mateo.xlsx"
wb.save(output_path)
print("Excel guardado exitosamente en:", output_path)
