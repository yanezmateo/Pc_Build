# Análisis Multicausal del Fallo de Reinicios

---

## 1. Hipótesis ordenadas por probabilidad

| # | Hipótesis | Probabilidad (≈) | Evidencia a favor | Evidencia en contra / Comentario |
|---|-----------|------------------|-------------------|-----------------------------------|
| 1 | **Falla en la placa madre (VRM, fase, chipset o trazas de alimentación)** | ★★★★★ (alto) | • Todas las pruebas de componentes críticos (CPU, GPU, PSU, RAM) fueron descartadas.<br>• Eventos **Kernel‑Power 41** sin dump indican pérdida de energía a nivel de placa.<br>• El bucle de ventiladores y el *POST* reiniciado ocurre antes de que el BIOS pueda inicializar dispositivos, típico de *VRM* o *POWER GOOD* que falla bajo carga.<br>• `WHEA` y `INTERRUPT_EXCEPTION_NOT_HANDLED` aparecen con carga alta, señal de errores en el bus/VRM.<br>• El hecho de que el equipo arranque limpiamente después de un *cold reset* (10 s) sugiere que los condensadores o reguladores recuperan carga suficiente solo cuando se descarga por completo. | • La placa madre **no ha sido cambiada** (único componente original).<br>• No hay evidencia directa de daño visible (p. ej., quemaduras). |
| 2 | **Problemas de referencia o ruido de tierra / desfase eléctrico externo** | ★★★★☆ (medio‑alto) | • Se indica **ausencia total de puesta a tierra** y “tensión flotante” al tocar el chasis.<br>• La instalación de la habitación pasa por una derivación antigua, con posibles fluctuaciones de neutro/phase.<br>• Los cortes aparecen bajo alta carga (GPU/CPU) que demandan corriente **pico**; una red sin tierra puede inducir transientes que provocan reinicios instantáneos. | • La prueba con **UPS 375 W** no mostró pérdida de energía ni pitidos, aunque la carga supera el rating.<br>• Cambiar de enchufe dentro de la misma fase no alteró el comportamiento.
| 3 | **Fallos intermitentes del SSD M.2 (controlador PCIe)** | ★★☆☆☆ (bajo) | • El SSD está en el *slot M2A_CPU* entre CPU y GPU, el cual comparte la pista PCIe. Un controlador defectuoso podría causar *bus errors* que disparen un reset del sistema. | • No hay eventos de *NVMe* o *disk* en los logs. <br>• Cambios de frecuencia PCIe a Gen 3 no modificaron el fallo.
| 4 | **Problemas de cableado o conectores (cables PCIe, alimentación SATA, etc.)** | ★★☆☆☆ (bajo) | • Conexiones sueltas pueden causar caídas de V‑rails bajo carga. | • Se probaron cables PCIe independientes y la PSU nueva tiene conectores seguros. <br>• La caída ocurre también con solo un monitor y sin periféricos extra.
| 5 | **Sobrecalentamiento de VRM o del MOSFET del regulador** | ★★☆☆☆ (bajo) | • El BIOS entra en reset rápidamente (≈10 s) después del apagón, típico de *thermal shutdown* de VRM. | • Se reportan **temperaturas normales** en CPU/GPU y no hay datos de temperatura de VRM. <br>• Reinicios ocurren de forma aleatoria, no después de un tiempo constante.

---

## 2. Veredicto personal

> **Causa raíz más probable:** una **defectuosa fase de alimentación / VRM** de la **placa madre**. La combinación de pérdida de tierra y una placa que ya muestra historial de advertencias `WHEA` y eventos de bus sugiere que bajo cargas pico el regulador no entrega voltaje estable, provocando el *Kernel‑Power 41* y el reinicio instantáneo antes de que el BIOS pueda terminar el POST.

---

## 3. Preguntas de refinamiento

1. ¿Has probado la placa madre con una **fuente de poder diferente y certificada en 80 Plus Platinum** (ej. 1000 W) usando cables *directos* sin pasar por el hub de la zapatilla? 
2. ¿Tienes acceso a un **multímetro o osciloscopio** para medir la **tensión en los 12 V y 5 V del conector ATX** mientras la máquina está bajo carga (por ejemplo, con *Prime95* o *FurMark*)?
3. ¿Hay alguna **actualización de firmware del BIOS** posterior a la versión F7 (por ejemplo, F8 o F9) que incluya mejoras de *VRM* o *Power Good*?
4. En los logs de `Event Viewer` bajo *System → Power‑Trails* o *AMD EPYC* (si existe), ¿aparecen eventos de **Power Supply Failure** o “**VRM Over Temperature**”?
5. ¿Se ha notado alguna **chispa, olor a quemado** al tocar los condensadores de la placa madre o al encender la máquina después de varios reinicios?

---

## 4. Próxima prueba “de oro” (sin gasto adicional significativo)

**Objetivo:** confirmar si el *VRM* de la placa madre pierde regulación bajo carga.

1. **Instala una herramienta de carga continua de CPU/GPU** (por ejemplo, *Prime95* + *FurMark* simultáneos) para forzar el consumo de ~400‑500 W.
2. **Conecta un multímetro (en modo DC) o un medidor de potencia con registro** a los rieles de **12 V ATX** y **12 V PCIe** directamente en la placa (pines del conector ATX). Registra la tensión cada 0.5 s.
3. **Observa si la tensión cae por debajo de los límites de spec** (‑5 % para 12 V) justo antes del momento del reinicio (evento 41). Si la caída ocurre, la placa madre es el culpable.
4. **Si la tensión se mantiene estable**, la siguiente prueba sería **añadir una conexión a tierra adecuada** (cable de puesta a tierra a una varilla metálica) y volver a repetir la carga; cualquier cambio en la frecuencia de reinicios indicará influencia externa.

> Esta prueba solo necesita un multímetro (costo mínimo) y no requiere comprar piezas nuevas.

---

*Una vez respondas a las preguntas, podré afinar más el diagnóstico o sugerir el paso siguiente.*

