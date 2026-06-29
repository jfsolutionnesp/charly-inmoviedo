# SIRACUSA — Pivote a cafetería saludable
## Investigación de mercado y plan de apertura · Informe para comité de inversión

> **Rol del documento:** análisis frío de un fondo especulativo. No es un documento de
> ilusión emprendedora. El objetivo es uno: decidir si se pone capital y dónde, sabiendo
> que la hostelería independiente es uno de los negocios con peor relación riesgo/retorno
> que existen. Si la unidad económica no cierra, está escrito sin rodeos.

---

### Qué se ha pivotado

El refresco funcional en lata se descartó por inviabilidad económica estructural: el envase
pesa entre 2x y 4x el contenido, el coste de lata impresa + llenado industrial + logística
se come el margen antes de llegar al lineal. **El pivote no abandona el producto: lo cambia
de canal.** El mismo refresco funcional Siracusa se sirve **en vaso, al momento, a 2,5–3 €**,
eliminando el coste de envase y de llenado industrial. Servido así es un ancla de margen
(estimación: 75–85 % de margen bruto), no un lastre. Alrededor de ese ancla se monta un local
de hostelería saludable con la misma filosofía innegociable: pocos ingredientes, 100 % natural,
sin harinas refinadas, sin aceites vegetales refinados, sin conservantes, elaboración al momento.

---

### Índice de entregables

| # | Documento | Contenido |
|---|-----------|-----------|
| 1 | [Estrategia de investigación de mercado](01-estrategia-investigacion-mercado.md) | Metodología de validación antes de comprometer capital |
| 2 | [Análisis de competencia](02-analisis-competencia.md) | Competidores reales por ciudad, modelo, posicionamiento, hueco |
| 3 | [Selección de ciudad](03-seleccion-ciudad.md) | 5 candidatas (España + Australia), scoring, riesgos |
| 4 | [Blueprint del negocio](04-blueprint-negocio.md) | Concepto operativo, carta tipo, flujo, dayparts |
| 5 | [Costes de apertura](05-costes-apertura.md) | 3 escenarios × 2 países, con diagramas |
| 6 | [DAFO + unit economics](06-dafo-unit-economics.md) | Dónde se pierde el dinero, punto de equilibrio, payback |

Diagramas: carpeta [`img/`](img/). Script reproducible: [`generar_diagramas.py`](generar_diagramas.py).

---

### Metodología: qué es verificable y qué es estimación

Regla del proyecto: **solo datos reales y verificables; si no existe el dato, se declara.**

**Verificable (con fuente citada en cada documento):**
- Demografía, densidad y población extranjera de las ciudades (INE, ABS, fuentes municipales).
- Flujo turístico (Visit València, Experience Gold Coast, datos autonómicos/estatales).
- Rangos de alquiler comercial por zona (Idealista y portales comerciales australianos).
- Nombres, formato y posicionamiento de competidores reales (sus propias webs y guías locales).
- Tasas de cierre, márgenes y estructura de costes del sector (Delectatech, prensa sectorial,
  Fair Work Australia, convenios de hostelería).
- Coste laboral de referencia (convenio de hostelería España; Hospitality Industry Award Australia).

**Estimación declarada (construida sobre los rangos verificados, NO cotización cerrada):**
- Coste de servir el refresco Siracusa en vaso (ingredientes + carbonatación in situ + vaso).
- Coste y margen por plato (la receta aún no está definida).
- Presupuestos de apertura por escenario.
- Punto de equilibrio y plazo de recuperación.

Cada cifra estimada aparece marcada como tal. Los diagramas de costes llevan el descargo
*"Estimación sobre rangos sectoriales verificados. No es cotización cerrada."*

---

### Datos que faltan y bloquean el cierre definitivo del modelo

Declarados como pendientes, por exigencia del propio encargo:

1. **Inversión disponible real.** No se ha fijado. Por eso el presupuesto se modela en tres
   escenarios con rango, no en una cifra a priori.
2. **Receta y coste real de los platos.** Sin definir. El food cost se asume en el 30–34 %
   (objetivo de gestión del sector) y se declara como supuesto.
3. **Coste real de servir el refresco Siracusa en vaso.** Estimado en 0,40–0,70 € por vaso
   (ingredientes + carbonatación + vaso). Es estimación, no medición.

---

### Veredicto en una línea (desarrollado en el documento 6)

La hostelería saludable independiente **puede** hacer dinero, pero el margen de error es
estrecho y el sector tiene una tasa de cierre alta. La unidad económica cierra con holgura
razonable en **España (Valencia / Málaga)** en el escenario *Equilibrado*; en **Australia**
cierra a un ticket más alto pero el coste laboral (award + recargos de fin de semana) y el
coste de obra (*fitout*) elevan el listón y el riesgo. La recomendación del fondo y el porqué
están en el [documento 6](06-dafo-unit-economics.md).
