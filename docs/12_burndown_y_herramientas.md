# 12. El burndown y las herramientas
> Evidencia 2 · Ejercicio 4 · Temas 12, 13 y 14  
> Proyecto: **Apártalo — Barbería Filo** · Variante 1  
> Fecha de elaboración: **30 de noviembre de 2026**

## Parte A — El burndown del Sprint 2 · 🎩 Scrum Master

**Archivo:** [`burndown_sprint2.xlsx`](../burndown_sprint2.xlsx).  
**Plantilla original conservada:** [`evidencia2/burndown_sprint2_plantilla.xlsx`](../evidencia2/burndown_sprint2_plantilla.xlsx).

![Burndown del Sprint 2: línea ideal y ausencia de registros diarios verificables](img/burndown_sprint2.png)

### 12.1 Datos de planeación y seguimiento

El Sprint 2 oficial comprende **nueve días hábiles, del 11 al 23 de noviembre de 2026**. La capacidad nominal fue de 45 horas y se estimaron **33 horas de trabajo** en 22 tareas correspondientes a H06, H16, H09, H10 y RNF03. La capacidad nominal no equivale a horas reales trabajadas.

| Elemento | Dato |
|---|---:|
| Capacidad nominal del sprint | 45 h |
| Trabajo inicialmente estimado | 33 h |
| Tareas planificadas | 22 |
| Historias funcionales | H06 (3 SP), H16 (3 SP), H09 (5 SP), H10 (5 SP) |
| Requisito no funcional | RNF03 (0 SP, 4 h) |
| Puntos comprometidos | 16 SP |

Las hojas **Sprint** y **Backlog** contienen la planeación y las horas estimadas por tarea. Se eliminó la fila de ejemplo del archivo original. La hoja **Burndown** conserva la fórmula de la línea ideal: `33 × (1 − día / 9)`. Por ello, al **día 3** la línea ideal indica **22 h** pendientes, al **día 5** aproximadamente **14.7 h** y al **día 9** **0 h**.

**Limitación del registro real:** no se cuenta con cortes diarios verificables de horas restantes para los días 1 a 9. Por eso la línea real **no tiene valores medidos** en esos días; `#N/A` representa *dato no registrado*, no cero horas. Tampoco se hicieron cinco commits del Excel durante el periodo original. No es correcto fabricar un historial retroactivo.

El historial verificable de trabajo se concentra en el **29 y 30 de noviembre de 2026**, durante la ampliación del plazo, con commits de regresión de R2, dos ciclos ROJO → VERDE de R3, pruebas de aceptación, RNF03 y documentación. La hoja **Corte verificable** distingue **26 h originalmente estimadas en tareas cuyos entregables tienen evidencia técnica** de **7 h estimadas para H06 sin cierre integral acreditado**. Esas 26 h **no son horas trabajadas ni mediciones de burndown**. Tampoco equivalen automáticamente a puntos aceptados por el PO.

### 12.2 Perfil de Layton y justificación

**Perfil más cercano: _Not participating_ (no participación en el seguimiento diario).** Según el Tema 12, este perfil alerta cuando el equipo no actualiza el burndown o no registra avance. En este caso **no se puede clasificar la forma de una curva real**, porque faltan las mediciones; se usa la categoría únicamente para describir la **ausencia de actualización diaria**, no para afirmar que no se programó.

- **Día 0:** el compromiso inicial fue de **33 h**; es la referencia de la planeación.
- **Día 3 (viernes 13 de noviembre):** el objetivo ideal era **22 h restantes**, pero no existe un corte real verificable para compararlo.
- **Día 5 (martes 17 de noviembre):** el objetivo ideal era **14.7 h restantes**; tampoco existe un valor real respaldado por registro.
- **Día 9 (lunes 23 de noviembre):** la línea ideal llega a **0 h**, pero no hay evidencia para afirmar que el trabajo real llegó a cero.
- **29–30 de noviembre:** el historial de commits y las **83 pruebas aprobadas** confirman trabajo técnico posterior, no nueve registros diarios históricos.

El resultado **no debe clasificarse como _Expected_, _More complicated_ o _Less complicated_**, porque esas categorías requieren observar cómo evoluciona una línea real de trabajo pendiente. No se afirma que la gráfica se haya mantenido horizontal: simplemente **faltan datos**.

### 12.3 Decisión del Product Owner sobre el alcance

Durante la planeación se reconoció un riesgo de sobrecompromiso: **16 SP seleccionados frente a 11 SP de velocidad real previa**. Para proteger el objetivo del sprint, el PO decidió no incluir la historia opcional **H15** ni funcionalidades de interfaz ajenas a la demostración de R2 y R3. Se priorizaron el cambio **H16**, las restricciones **H09 y H10**, **RNF03** y la historia arrastrada **H06**.

Al cierre de las evidencias técnicas, **H16, H09, H10 y RNF03** cuentan con pruebas y documentación; **H06** aún necesita demostrar el registro de una cita como inasistencia y cumplir sus criterios completos antes de considerarla aceptada. El PO no debe declarar entregados sus 3 SP solo porque el cálculo de penalización ya exista. La aceptación y la velocidad real se confirmarán en la revisión del Sprint 2.

### 12.4 Impedimento y actuación del Scrum Master

Al trabajar en los ciclos TDD de R3, **el archivo de pruebas H09 (`tests/unitarias/test_r3.py`) fue modificado accidentalmente con escenarios de H10**. Esto amenazaba con perder la separación de los dos ciclos que solicitaba el profesor.

Como SM, se identificó el problema mediante `git status` y `git diff`, se recuperó la versión correcta de H09 con `git restore -- tests/unitarias/test_r3.py`, y se ejecutaron las pruebas de H09 y H10. El resultado fue **11 pruebas aprobadas y dos fallos esperados** de H10 antes de implementar el VERDE. Después, la suite completa concluyó con **83 pruebas aprobadas**.

**Mejora acordada:** mantener archivos de prueba separados por historia, revisar `git diff` antes de cada commit y registrar diariamente las horas restantes cuando se disponga de un sprint futuro completo.

**Evidencias:** [historial Git](https://github.com/RobertoDanRam/apartalo-barberia/commits/main), [TDD Sprint 2](11_tdd_sprint2.md) y [planeación Sprint 2](10_sprint2_planeacion.md).

## Parte B — Mi proyecto en otras herramientas

### 12.5 Tabla de equivalencias

| Concepto | En mi GitHub Project | En TFS (Tema 14) | En HP Agile Manager (Tema 13) |
|---|---|---|---|
| Product backlog | Vista **Table** filtrada por pendientes, Issues y prioridad | **Product Backlog**, ordenado y priorizado | **Backlog** del workspace, con features e historias |
| Historia de usuario | **Issue** H06, H09, H10, H16; campos Prioridad y Puntos | **Work item** de User Story o Product Backlog Item según plantilla | **User Story** asociada a una feature, release y equipo |
| Tarea | Listas `- [ ]` con horas dentro de cada Issue | **Task** hija de historia, con trabajo restante | **Task** de la historia en el equipo/sprint |
| Sprint / iteración | Campo personalizado **Sprint**, iteración Sprint 2 | **Iteration Path** y calendario del equipo | **Sprint** dentro de un **Release** |
| Release (versión) | **Git tag** y **GitHub Release** (se prepara `v1.0`) | Versiones/builds y procesos de liberación vinculados al Team Project | **Release** con fechas, backlog y sprints |
| Capacidad del equipo | No hay pestaña equivalente a **Capacity** de TFS; se calculó en `docs/10_sprint2_planeacion.md` y Excel | **Capacity** por integrante, actividad y días libres | Capacidad/velocidad configurada para el equipo y el release |
| Tablero de tareas | Vista **Board**, estados y políticas WIP documentadas | **Taskboard** del sprint | **Storyboard** con columnas y WIP |
| Burndown | Archivo **`burndown_sprint2.xlsx`**; Insights no sustituye el registro diario en horas | Gráfica de **Sprint Burndown** | **Release Burn Down** en Dashboard; enfoque de liberación completa |
| Velocidad esperada | Campos Puntos/Sprint y cálculo en documento o Excel | Reporte de **Velocity** y pronóstico del backlog | Velocidad del equipo/sprint y widget **Group Velocity** |
| Tablero de indicadores (*dashboard*) | **Insights** y gráficos personalizables; vistas Table/Board | **Team Dashboard**, widgets de burndown y capacidad | **Dashboard** con seis widgets, incluido Group Velocity y Release Forecast |

**Diferencias importantes:** GitHub Projects sí ofrece gráficos de Insights, pero para esta evidencia no proporcionó la tabla de capacidad por actividad ni el registro diario de horas requerido; por ello se emplearon el documento de planeación y Excel. En TFS, ambas funciones están integradas con Capacity y Sprint Burndown. El HP Agile Manager mostrado en el Tema 13 se estudia **históricamente**: fue descontinuado y el docente identifica a **ALM Octane** como su sucesor; no se propone instalarlo actualmente.

### 12.6 Matriz de decisión para Apártalo

**Sombrero:** Scrum Master, con criterios revisados para la dirección.

**Condiciones del caso:** el código ya vive en GitHub; no hay convenio previo con un proveedor; el presupuesto es ajustado; parte del equipo trabaja desde Guadalajara; los datos personales y clínicos de los pacientes de **Sonrisa** no deben registrarse en las herramientas de gestión.

La escala es **1 = poco conveniente** y **5 = muy conveniente**. Los pesos suman **100 puntos**. Las calificaciones son un juicio comparativo para **este caso** y no representan una certificación de seguridad ni una cotización comercial.

| Criterio | Peso | Excel | Jira Cloud | Azure DevOps Services | GitHub Projects |
|---|---:|---:|---:|---:|---:|
| Propósito (funciones de Scrum) | 20 | 2 | 5 | 5 | 4 |
| Políticas y seguridad | 25 | 2 | 5 | 5 | 4 |
| Equipos distribuidos | 10 | 2 | 5 | 5 | 5 |
| Costo y licencias | 20 | 5 | 3 | 3 | 5 |
| Soporte e integración | 15 | 2 | 4 | 4 | 5 |
| Curva de aprendizaje | 10 | 5 | 3 | 2 | 5 |
| **Puntaje ponderado** | **100** | **2.90** | **4.25** | **4.15** | **4.55** |

**Fórmula:** `Σ (peso × calificación) / 100`.

**Operación de la opción ganadora, GitHub Projects:**

`(20 × 4 + 25 × 4 + 10 × 5 + 20 × 5 + 15 × 5 + 10 × 5) / 100 = (80 + 100 + 50 + 100 + 75 + 50) / 100 = 4.55 / 5`.

**Justificación de las calificaciones:** Jira y Azure DevOps ofrecen funciones de Scrum, capacidad y reportes más integrados, pero implicarían introducir otro sistema de gestión. GitHub Projects conserva los Issues, la historia de commits, las revisiones y el repositorio en un mismo ecosistema, lo que reduce la adopción y migración inicial. Excel es económico y familiar, aunque sus registros manuales y control de cambios no escalan bien para equipos distribuidos. En políticas de seguridad, ninguna opción sustituye las reglas de acceso, la minimización de datos y la revisión de licencias conforme crezca la startup.

**Protección de Sonrisa:** en los Issues y tableros solo se permitirán identificadores ficticios o pseudónimos, descripción de requisitos y criterios de aceptación; **no nombres, diagnósticos, correos ni información clínica de pacientes**. Los datos reales deberán mantenerse fuera de la herramienta de gestión, en los sistemas autorizados para ello. Si en un futuro se usa información sensible de la operación, deberán evaluarse permisos y repositorios/proyectos privados según las políticas de la empresa. Los repositorios académicos públicos no deben contener datos reales de pacientes.

**Frase para el director:** «Recomiendo **GitHub Projects** para coordinar los equipos de Apártalo: obtuvo **4.55/5**, aprovecha la plataforma donde ya vive el código, permite colaborar desde Guadalajara y evita introducir ahora el costo operativo de una segunda herramienta».

**Riesgo:** la capacidad, los WIP y el burndown en horas requieren convenciones y seguimiento complementario; si no se registran a tiempo, los reportes serán incompletos. **Mitigación:** estandarizar estados y campos por equipo, automatizar lo que sea posible, mantener un registro verificable de horas restantes y revisar semanalmente permisos y exclusión de datos de pacientes.

### Fuentes para comparar herramientas

- Temas 12, 13 y 14 de **Proyecto de ingeniería de software**, materiales de clase del profesor Ariel Plasencia Díaz.
- [GitHub Docs — Planning and tracking with Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects).
- [GitHub Docs — Insights for Projects](https://docs.github.com/en/issues/planning-and-tracking-with-projects/viewing-insights-from-your-project/about-insights-for-projects).
- [Microsoft Learn — Scrum and sprints in Azure Boards](https://learn.microsoft.com/en-us/azure/devops/boards/sprints/scrum-key-concepts?view=azure-devops).
- [Microsoft Learn — Sprint Burndown](https://learn.microsoft.com/en-us/azure/devops/report/dashboards/configure-sprint-burndown?view=azure-devops).
- [Atlassian — Jira Cloud burndown chart](https://support.atlassian.com/jira-software-cloud/docs/view-and-understand-the-burndown-chart/).

## Conclusión del Ejercicio 4

La planeación del Sprint 2 registra **33 horas**, pero no existen nueve mediciones históricas verificables para dibujar la tendencia real; el burndown presenta expresamente esa limitación. La mejora prioritaria es institucionalizar el seguimiento diario en próximos sprints. Para la coordinación de la startup se elige **GitHub Projects (4.55/5)**, complementado con Excel cuando se necesitan datos de capacidad y horas que el Project no registra por sí solo.
