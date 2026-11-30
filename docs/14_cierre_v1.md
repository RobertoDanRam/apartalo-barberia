# 14. Cierre de la versión 1.0
> Evidencia 2 · Ejercicio 6 · Temas 4 y 11  
> Proyecto: **Apártalo — Barbería Filo**, variante 1  
> Fecha del análisis y segunda fotografía: **30 de noviembre de 2026**

## Parte A — Métricas: Sprint 1 contra Sprint 2 · (6 pts)

**Fuentes:** `metricas/tablero.tsv` (21 filas, fotografía conservada del Sprint 1), `metricas/tablero_s2.tsv` (20 filas, segunda exportación del Project), `metricas/cargar_tablero.py` y las cinco consultas ejecutadas desde `metricas/consultas_s2.sql`. La segunda fotografía fue obtenida el **30/11/2026**, no el lunes 23/11 indicado en la consigna. Los estados se contrastaron con la evidencia técnica antes de marcar historias como liberadas.

**Comando reproducible:**

```powershell
python metricas/cargar_tablero.py metricas/tablero.tsv metricas/tablero_s2.tsv --sql metricas/consultas_s2.sql
```

### a) Puntos comprometidos y entregados — `UNION ALL`

| Periodo | Historias con puntos | Comprometidos (SP) | Entregados (SP) |
|---|---:|---:|---:|
| Sprint 1 | 4 | **14** | **11** |
| Sprint 2 | 4 | **16** | **13** |

**Criterio de SQL:** se consideran comprometidos los puntos de las filas asignadas al sprint y entregados únicamente los de historias con estado `Liberación`. Los requisitos no funcionales sin puntos no incrementan la velocidad.

### b) Velocidad del periodo

| Periodo | Operación | Velocidad del periodo |
|---|---|---:|
| Sprint 1 | `11 ÷ 14 × 100` | **78.57 %** |
| Sprint 2 | `13 ÷ 16 × 100` | **81.25 %** |
| Periodo completo | `(11 + 13) ÷ (14 + 16) × 100` | **80.00 %** |

La mejora de Sprint 1 a Sprint 2 fue de **2.68 puntos porcentuales** de cumplimiento (81.25 − 78.57, con redondeo). La velocidad absoluta de historias aceptadas subió de **11 SP a 13 SP**.

### c) Tiempo de ciclo promedio (`julianday(terminado) - julianday(inicio)`)

| Periodo | Historias liberadas con ambas fechas | Resultado de SQL |
|---|---:|---|
| Sprint 1 | **3** | **0.00 días** |
| Sprint 2 | **0** | **`NULL` / `None`**, no calculable |

**Advertencia de calidad del dato:** en las tres historias consideradas de Sprint 1 se capturó la **misma fecha de Inicio y Terminado**, por lo que la resta arroja cero. Esto **no demuestra** que el desarrollo haya durado cero días. Además, la exportación usada registra fechas de noviembre para historias del periodo nominal anterior. En Sprint 2 no hay ninguna historia liberada con ambas fechas: no se promedia usando ceros ni se inventan fechas. Para medirlo después, se deben registrar fechas auténticas de inicio y terminación en el Project.

### d) Historias trasladadas del Sprint 1 al Sprint 2 (`JOIN` por título)

| Historia | Estado Sprint 1 | Estado Sprint 2 | Puntos |
|---|---|---|---:|
| [H06 — Registrar inasistencias (#6)](https://github.com/RobertoDanRam/apartalo-barberia/issues/6) | Desarrollo | Desarrollo | **3** |

H06 sigue sin aceptarse: el código calcula el cargo del 100 % por inasistencia, pero no acredita el registro completo del estado de la cita ni todos los criterios del Issue. No se suman sus 3 SP a los entregados del Sprint 2.

### e) Puntos pendientes y pronóstico

| Indicador obtenido de SQL | Valor |
|---|---:|
| Puntos conocidos sin liberar | **44 SP** |
| Velocidad real Sprint 2 usada para estimar | **13 SP/sprint** |
| Operación del mínimo aritmético | `ceil(44 ÷ 13)` |
| Mínimo teórico | **4 sprints** |
| Historias sin estimación | **1** |
| Ítems ausentes de la segunda exportación, recuperados desde Sprint 1 | **2 (H07A y H07B)** |

El cálculo es **provisional**: H15 aún no tiene estimación, y la segunda fotografía omitió dos historias; la consulta recupera esos dos registros de la primera fotografía para no perder sus puntos conocidos. Esto no prueba que sus estados estén actualizados al 30/11. El pronóstico supone una velocidad constante de 13 SP por sprint y no evalúa si cada historia, dependencia o corte por prioridad cabe en la capacidad del sprint.

**¿Mejoró el Sprint 2?** Sí, en historias terminadas y cumplimiento de la planeación: de 11/14 a 13/16 SP, con R3 y el ajuste de cancelaciones comprobados mediante TDD. **No** mejoró de forma demostrable el seguimiento: siguen faltando datos diarios y fechas de ciclo, y H06 quedó sin completar por segundo sprint.

**¿Coincide con el pronóstico del Ejercicio 2?** No exactamente. En [`docs/10_sprint2_planeacion.md`](10_sprint2_planeacion.md) se pronosticaron **cinco sprints** (Sprint 3–7) para **41 SP estimados**, usando 11 SP/sprint y respetando el orden de prioridad y el corte al llegar a la capacidad; se supuso que las historias comprometidas del Sprint 2 estarían resueltas. El SQL actual encuentra **44 SP** porque H06 (3 SP) sigue pendiente, pero divide aritméticamente entre la velocidad mayor de 13 SP/sprint, de modo que obtiene **un mínimo de cuatro**. Las diferencias surgen de la nueva velocidad, el alcance pendiente y el hecho de que `ceil(44/13)` no reproduce los cortes por historias; H15 sigue sin estimar. No se garantiza terminar realmente en cuatro sprints.

## Parte B — Revisión del Sprint 2 · 🎩 Product Owner · (3 pts)

**Alcance planificado:** H06 (3 SP), H16 (3 SP), H09 (5 SP), H10 (5 SP) y RNF03 (0 SP). **Revisión técnica individual:** contrasté criterios con las pruebas automatizadas, el historial ROJO → VERDE y los estados del Project. La aceptación siguiente corresponde al rol simulado de PO de la actividad: **no representa una firma real de Don Rogelio**.

| Historia | ¿Cumple los criterios comprobables? | Decisión como PO | Evidencia |
|---|---|---|---|
| [H16, cambio al 30 % (#23)](https://github.com/RobertoDanRam/apartalo-barberia/issues/23), **3 SP** | **Sí.** Con 2 a menos de 24 h se cobra 30 %; se protegen los límites y las demás bandas de cancelación. | **Aceptada** | [ROJO `5808785`](https://github.com/RobertoDanRam/apartalo-barberia/commit/5808785), [VERDE `b7885b1`](https://github.com/RobertoDanRam/apartalo-barberia/commit/b7885b1), [`docs/11_tdd_sprint2.md`](11_tdd_sprint2.md) |
| [H09, una cita por cliente y día (#9)](https://github.com/RobertoDanRam/apartalo-barberia/issues/9), **5 SP** | **Sí.** Se rechaza una segunda reservación del mismo cliente para la misma fecha, aunque cambie la hora. | **Aceptada** | [ROJO `a70ae61`](https://github.com/RobertoDanRam/apartalo-barberia/commit/a70ae61), [VERDE `c39e9bb`](https://github.com/RobertoDanRam/apartalo-barberia/commit/c39e9bb), [aceptación R3](../evidencias/sprint2_r3_aceptacion.txt) |
| [H10, límite de tres sillas (#10)](https://github.com/RobertoDanRam/apartalo-barberia/issues/10), **5 SP** | **Sí.** La cuarta reservación para la misma fecha y hora es rechazada. | **Aceptada** | [ROJO `7a99522`](https://github.com/RobertoDanRam/apartalo-barberia/commit/7a99522), [VERDE `50671f4`](https://github.com/RobertoDanRam/apartalo-barberia/commit/50671f4), [aceptación R3](../evidencias/sprint2_r3_aceptacion.txt) |
| [H06, registrar inasistencias (#6)](https://github.com/RobertoDanRam/apartalo-barberia/issues/6), **3 SP** | **Parcial.** Existe el cálculo del cargo por inasistencia, pero no el registro completo de la cita con ese estado. | **No aceptada; vuelve al backlog** | [Revisión Sprint 1](05_sprint1.md) y estado `Desarrollo` en el Project |
| [RNF03, cobertura R2 (#22)](https://github.com/RobertoDanRam/apartalo-barberia/issues/22), **0 SP** | **Sí.** Se verifican las seis salidas explícitas de `cargo_cancelacion()` con pruebas RNF. | **Aceptado** | [Resultado RNF03](../evidencias/sprint2_rnf03.txt), [`docs/11_tdd_sprint2.md`](11_tdd_sprint2.md) |

**Resultado:** 13/16 SP funcionales aceptados según la revisión técnica individual; RNF03 aprobado sin puntos. La suite completa documentada tiene **83 pruebas aprobadas y 0 fallidas** ([evidencia](../evidencias/sprint2_r3_cobertura.txt)). La suite debe ejecutarse una vez más antes de crear la etiqueta de versión.

### Comentario de Don Rogelio e historia nueva para Sprint 3

**Reacción hipotética, no testimonio real:** «Está mejor que cobren solo 30 %, pero quiero que el cliente vea exactamente cuánto va a pagar **antes de confirmar** la cancelación».

**Historia propuesta H17 — Mostrar el cargo antes de confirmar la cancelación** *(propuesta para el Product Backlog; todavía sin número de Issue ni estimación aprobada)*.

- **Como** cliente de Barbería Filo, **quiero** visualizar el porcentaje, el importe y las horas de anticipación antes de confirmar la cancelación, **para** decidir con información clara.
- **Criterio 1:** una cancelación entre 2 y menos de 24 horas muestra **30 % del total** y su equivalente en pesos antes de que el usuario confirme.
- **Criterio 2:** una cancelación de 24 horas o más muestra **$0**, y la que tenga menos de 2 horas informa el cargo del **100 %**.
- **Criterio 3:** si el usuario rechaza la confirmación, la reservación se mantiene sin modificación.
- **Priorización propuesta:** **Should**; el PO deberá estimarla y decidir si entra en el Sprint 3.

Esta historia se distingue de H15 (comprobante **después** de cancelar): H17 presenta la información **antes** de confirmar. No se incluye en los 44 SP calculados porque aún no tiene estimación ni aceptación como parte del backlog.

## Parte C — Retrospectiva del Sprint 2 · 🎩 Scrum Master · (2 pts)

### ¿Funcionaron las dos acciones del Sprint 1?

| Acción comprometida en [`docs/05_sprint1.md`](05_sprint1.md) | Evaluación con evidencia |
|---|---|
| **1. Rutina diaria de seguimiento, tres preguntas y control WIP.** | **Parcial / insuficiente.** Se organizó el Project, se trasladó H06 y se conservaron estados de trabajo; sin embargo, el burndown no posee horas restantes reales de cada jornada ni cinco commits diarios verificables. No se puede afirmar que la rutina fuera sostenida. |
| **2. Integrar pruebas desde el inicio, TDD y revisión de criterios.** | **Sí en el componente técnico.** Se registraron ciclos ROJO → VERDE de H16, H09 y H10, escenarios Gherkin, 13 pruebas de aceptación R3 y RNF03; la suite completa documentada alcanzó 83 pruebas verdes. **Parcial en aceptación:** H06 siguió incompleta y requiere criterios pendientes. |

**Qué salió bien:** responder el cambio solicitado por el cliente sin romper los límites de R2, cubrir R3 con ciclos TDD reproducibles, detectar entradas inválidas y conservar evidencias de pruebas y commits.

**Qué hay que mejorar:** disciplina de actualización del tablero y del burndown durante el sprint; registro auténtico de fechas de inicio/terminación; no comprometer más puntos de los que permite la velocidad; revisar criterios de aceptación completos antes de mover historias a Liberación.

**Dos acciones concretas para Sprint 3:**

1. **Registrar seguimiento diario verificable.** Al terminar cada día hábil, anotar horas restantes por tarea y fechas reales de las historias; revisar WIP y registrar impedimentos. Realizar **al menos cinco commits distribuidos en días reales** y verificar la gráfica dos veces por semana. *Indicador:* días efectivamente registrados y estados con fechas completas.
2. **Completar H06 y validar el incremento con el PO antes de ampliar el compromiso.** Implementar el registro persistente o explícito de inasistencia, escribir escenarios y pruebas de aceptación primero, ejecutar regresión y obtener una decisión escrita de aceptación/rechazo por historia. *Indicador:* H06 pasa a Liberación solo con criterios verificables y pytest verde.

## Parte D — La versión 1.0 · 🎩 Desarrollador · (4 pts)

- **Registro de cambios:** [`CHANGELOG.md`](../CHANGELOG.md), con **v0.1 (Sprint 1)** y **v1.0 (Sprint 2)** separados en Agregado, Cambiado y Corregido.
- **Verificación técnica:** `python -m pytest -v` debe terminar sin fallos antes de etiquetar. El último resultado documentado es de **83 pruebas aprobadas**.
- **Liberación parcial del Sprint 2:** H16, H09, H10 y RNF03; **H06 no forma parte de las funcionalidades liberadas**.
- **Etiqueta anotada:** `v1.0` — **pendiente de crear después de la última ejecución de pruebas y del commit final**.

**Comandos de publicación (ejecutar al final, una sola vez):**

```powershell
python -m pytest -v
git add metricas/consultas_s2.sql metricas/tablero_s2.tsv docs/14_cierre_v1.md CHANGELOG.md ENTREGA2.md
git commit -m "DOCS: cerrar Sprint 2 con metricas y revision de v1.0"
git push origin main
git tag -a v1.0 -m "Versión 1.0: Sprint 2 de Apártalo"
git push origin v1.0
```

**Página del tag, cuando exista:** <https://github.com/RobertoDanRam/apartalo-barberia/releases/tag/v1.0> (antes de publicarlo puede no estar disponible). El tag marca el estado verificable del repositorio; no implica que H06 esté completa ni que el burndown disponga de días no registrados.
