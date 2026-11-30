# 10. Planeación del Sprint 2 (11 – 23 nov 2026)

> Evidencia 2 · Ejercicio 2 · Temas 4, 7, 13 y 14  
> 🎩 Scrum Master (SM) facilita · 🎩 Product Owner (PO) presenta · 🎩 Desarrollador se compromete

**Proyecto:** Apártalo — Barbería Filo  
**Variante:** 1 — Barbería Filo  
**Fecha de elaboración:** 30 de noviembre de 2026  
**Repositorio:** [apartalo-barberia](https://github.com/RobertoDanRam/apartalo-barberia)  
**GitHub Project:** [Apártalo — Barbería Filo](https://github.com/users/RobertoDanRam/projects/1)

**Nota sobre las fechas:** se conserva el Sprint 2 oficial del 11 al 23 de noviembre de 2026 y la iteración configurada en GitHub Projects del 10 al 23 de noviembre. Debido a la ampliación del plazo de entrega, la planificación y el trabajo efectivo se están documentando el 29 y 30 de noviembre. No se presentan actividades posteriores como si hubieran ocurrido en fechas anteriores.

## 10.1 Cierre del Sprint 1 en números

**Sombreros:** 🎩 SM facilita y 🎩 PO revisa.

Los resultados provienen de las consultas SQL realizadas en el Ejercicio 8 de la Evidencia 1.

| Dato | Valor |
|---|---:|
| Puntos comprometidos en el Sprint 1 | **14 SP** |
| Puntos entregados (mi velocidad real) | **11 SP** |
| Puntos pendientes | **3 SP** |
| Porcentaje de cumplimiento | **78.57 %** |
| Historias aceptadas | **3 de 4** |

**Velocidad real del Sprint 1 = 11 story points.**

Las historias H02 (3 SP), H03 (3 SP) y H05 (5 SP) llegaron a Liberación y fueron aceptadas.

**Historias que no terminé y pasan al Sprint 2:**

| Historia | Puntos | Por qué no terminó |
|---|---:|---|
| [H06 — Registrar inasistencias (#6)](https://github.com/RobertoDanRam/apartalo-barberia/issues/6) | 3 | Se implementó el cargo del 100 % por inasistencia, pero quedó pendiente registrar una cita como inasistencia y verificar todos sus criterios de aceptación. |
| **Total pendiente** | **3** | |

H06 se trasladó al Sprint 2 en GitHub Projects, conservando su estado Desarrollo y su estimación de 3 puntos.

**Evidencias:**

- [Métricas del Sprint 1](08_metricas.md).
- [Revisión y retrospectiva del Sprint 1](05_sprint1.md).
- [Issue H06](https://github.com/RobertoDanRam/apartalo-barberia/issues/6).

La fotografía `metricas/tablero.tsv` no se modifica, porque debe conservar el estado histórico del Sprint 1.

## 10.2 Carga máxima actualizada

**Sombrero:** 🎩 Scrum Master.

Según la regla del Tema 7, la carga máxima recomendada por historia se obtiene dividiendo entre dos la velocidad promedio.

Se utilizan las dos últimas velocidades de referencia de Barbería Filo y la velocidad real del Sprint 1.

- **Dos últimas velocidades de referencia:** 18 y 16 SP.
- **Mi velocidad real del Sprint 1:** 11 SP.

**Operación:**

Velocidad promedio = (18 + 16 + 11) / 3

Velocidad promedio = 45 / 3 = **15 SP**

Carga máxima por historia = 15 / 2 = **7.5 SP**

Como las estimaciones del backlog se manejan en puntos enteros, el límite práctico recomendado es de **7 puntos por historia**, sin redondear 7.5 hacia arriba para aceptar historias de 8 puntos.

| Comparación | Evidencia 1 | Evidencia 2 |
|---|---:|---:|
| Carga máxima por historia | 8 SP | 7.5 SP |
| Límite práctico con puntos enteros | 8 SP | 7 SP |

**¿Qué cambia?**

La nueva carga máxima es ligeramente menor debido a que nuestra velocidad real de 11 puntos fue inferior a las referencias utilizadas inicialmente.

Esto indica que debemos ser más conservadores y dividir las historias de 8 puntos antes de comprometernos a desarrollarlas en un futuro sprint.

**Revisión de las historias seleccionadas:**

| Historia | Puntos | ¿Cabe individualmente? |
|---|---:|---|
| H06 — Registrar inasistencias | 3 | Sí |
| H16 — Cambio del cliente | 3 | Sí |
| H09 — Limitar citas por cliente | 5 | Sí |
| H10 — Limitar citas por horario | 5 | Sí |

La historia H16 no necesita dividirse, porque sus 3 puntos están por debajo del límite actualizado de 7.5 puntos.

Las historias pendientes H07B y H11, ambas de 8 puntos, requieren refinamiento o división antes de comprometerse en un sprint posterior.

**Importante:** la carga máxima por historia no equivale a la capacidad total del sprint. Aunque todas las historias seleccionadas caben individualmente, sus 16 puntos acumulados superan la velocidad real anterior de 11 puntos.

## 10.3 Objetivo y compromiso

**Sombreros:** 🎩 PO presenta, 🎩 SM facilita y 🎩 desarrollador se compromete.

### Objetivo del Sprint 2

**Actualizar la política de cancelaciones solicitada por Don Rogelio, implementar y probar las restricciones de agenda R3, completar el registro de inasistencias pendiente del Sprint 1 y fortalecer la cobertura de pruebas de la regla R2, conservando el funcionamiento de R1 y R2.**

### Historias seleccionadas en el Project

| Historia | Tipo | Puntos | Horas de sus tareas |
|---|---|---:|---:|
| [H06 — Registrar inasistencias (#6)](https://github.com/RobertoDanRam/apartalo-barberia/issues/6) | Pendiente del Sprint 1 | 3 | 7 h |
| [H16 — Reducir cargo al 30 % (#23)](https://github.com/RobertoDanRam/apartalo-barberia/issues/23) | Cambio del cliente | 3 | 6 h |
| [H09 — Limitar citas por cliente (#9)](https://github.com/RobertoDanRam/apartalo-barberia/issues/9) | R3 — límite por cliente | 5 | 8 h |
| [H10 — Limitar citas por horario (#10)](https://github.com/RobertoDanRam/apartalo-barberia/issues/10) | R3 — tres sillas | 5 | 8 h |
| [RNF03 — Cobertura de R2 (#22)](https://github.com/RobertoDanRam/apartalo-barberia/issues/22) | Requisito no funcional interno | Sin SP | 4 h |
| **Total** | **4 historias funcionales y 1 RNF** | **16 SP** | **33 h** |

Las cinco tarjetas se asignaron a Sprint 2 dentro de GitHub Projects.

El RNF03 no recibe puntos de historia, pero sus tareas sí consumen capacidad en horas.

### Tareas estimadas por historia

Todas las tareas están registradas como listas de verificación dentro de sus respectivos Issues.

**H06 — Registrar inasistencias: 7 horas**

- Pruebas de aceptación del registro y penalización: 2 h.
- Implementación del registro de inasistencia: 3 h.
- Integración con el cálculo existente: 1 h.
- Documentación de resultados: 1 h.

**H16 — Cambio del 50 % al 30 %: 6 horas**

- Actualización de pruebas de aceptación: 2 h.
- Ejecución y evidencia de la regresión ROJA: 1 h.
- Corrección de la función R2: 2 h.
- Tabla FIT y documentación ROJO/VERDE: 1 h.

**H09 — Una cita por cliente al día: 8 horas**

- Diseño de pruebas unitarias y de aceptación: 2 h.
- Implementación con TDD: 3 h.
- Validación de casos límite: 1 h.
- Integración con R3: 1 h.
- Documentación y escenarios: 1 h.

**H10 — Máximo tres citas por horario: 8 horas**

- Diseño de pruebas: 2 h.
- Implementación con TDD: 3 h.
- Validación de los límites 0, 2, 3 y 4: 1 h.
- Integración con R3: 1 h.
- Documentación y escenarios: 1 h.

**RNF03 — Cobertura de salidas de R2: 4 horas**

- Revisión de las seis salidas de la función: 1 h.
- Ampliación de pruebas automatizadas: 1 h.
- Ejecución y comprobación de pytest: 1 h.
- Documentación y actualización de la DoD: 1 h.

### Evaluación del compromiso

**Velocidad anterior: 11 SP.**

**Trabajo funcional seleccionado: 16 SP.**

Diferencia = 16 - 11 = **5 SP adicionales**.

El alcance representa aproximadamente el 145.45 % de la velocidad anterior, por lo que existe un riesgo de sobrecompromiso.

Se incluyen ambas historias de R3 porque la regla de Barbería Filo tiene dos restricciones: una cita por cliente al día y tres citas por horario.

**Decisión del PO:**

Se mantiene el alcance funcional mínimo solicitado para R3, H16 y H06, pero se evita agregar historias opcionales como H15 y funcionalidades de interfaz no necesarias para demostrar las reglas mediante Python y pytest.

El compromiso inicial de 16 SP se reconoce como exigente. No se considerará entregado ningún punto de una historia hasta que cumpla todos sus criterios de aceptación.

Si aparece un impedimento de capacidad, el PO deberá renegociar y registrar las historias que no se terminen como trabajo pendiente, sin declararlas artificialmente liberadas.

### Definition of Done del Sprint 2

Una historia se considera terminada cuando:

1. Cumple todos sus criterios de aceptación.
2. Su funcionalidad está implementada y es verificable.
3. Tiene pruebas automatizadas de los casos normales y límites.
4. La suite completa de pytest termina sin fallos.
5. Su documentación y evidencia están vinculadas.
6. Se cumple RNF03: las pruebas recorren las seis salidas identificadas de `cargo_cancelacion()`.
7. El PO acepta la historia y puede pasar a Liberación.

## 10.4 Capacidad (como la pestaña Capacity de TFS)

**Sombrero:** 🎩 Scrum Master.

La capacidad se calcula mediante:

**Capacidad = horas por día × (días hábiles - días libres).**

El profesor define un periodo nominal de nueve días hábiles. Para elaborar esta planeación se utiliza un escenario de referencia de cinco horas disponibles por día, distribuidas entre desarrollo, pruebas y documentación.

Se presupuestan cero días libres en el escenario nominal. Es una hipótesis de capacidad, no una afirmación de que se hayan trabajado efectivamente nueve días.

| Actividad | Horas por día | Días hábiles | Días libres | Capacidad (h) | Trabajo asignado (h) | ¿Verde o rojo? |
|---|---:|---:|---:|---:|---:|---|
| Desarrollo | 2 | 9 | 0 | 18 | 15 | 🟢 Verde |
| Pruebas | 2 | 9 | 0 | 18 | 13 | 🟢 Verde |
| Documentación | 1 | 9 | 0 | 9 | 5 | 🟢 Verde |
| **Total** | **5** | **9** | **0** | **45** | **33** | **🟢 Verde nominal** |

**Comprobaciones:**

- Desarrollo: 2 × (9 - 0) = 18 h; asignadas 15 h.
- Pruebas: 2 × (9 - 0) = 18 h; asignadas 13 h.
- Documentación: 1 × (9 - 0) = 9 h; asignadas 5 h.
- Capacidad total: 18 + 18 + 9 = **45 h**.
- Trabajo total asignado: 15 + 13 + 5 = **33 h**.
- Margen nominal: 45 - 33 = **12 h**.

### Mis días libres y por qué

El escenario de referencia no descuenta días libres porque no se estableció una relación verificable de ausencias dentro de los nueve días hábiles originales.

Sin embargo, esta tabla representa una planificación nominal del periodo oficial. El trabajo efectivo comenzó posteriormente, durante la ampliación de entrega del 29 y 30 de noviembre de 2026.

Por ello, los 45 h no deben interpretarse como horas efectivamente disponibles en esas dos fechas. La disponibilidad real es menor y requiere priorizar los entregables esenciales.

### Si quedó algo en rojo, ¿qué negoció el PO?

Por horas, el escenario nominal no tiene actividades en rojo. Sin embargo, **el compromiso por velocidad sí presenta riesgo** porque se planificaron 16 SP frente a una velocidad real de 11 SP.

Como PO, se decidió:

1. No incorporar H15 al compromiso funcional del Sprint 2.
2. Limitar el desarrollo al núcleo comprobable de R2, R3 y el registro de inasistencias.
3. Conservar las pruebas automatizadas como criterio indispensable de aceptación.
4. Mantener un máximo de una historia activa en Desarrollo, conforme a la política WIP.
5. Registrar cualquier historia incompleta como pendiente en lugar de marcarla como entregada.

Estas decisiones reducen el trabajo accesorio, aunque no eliminan completamente el riesgo del compromiso de 16 puntos.

## 10.5 La retrospectiva del Sprint 1, aplicada

**Sombrero:** 🎩 Scrum Master.

Las dos acciones se recuperan de la sección D de [la retrospectiva del Sprint 1](05_sprint1.md).

| Acción de la retrospectiva del Sprint 1 | Qué hice en este sprint | Dónde se ve (enlace) |
|---|---|---|
| **1. Establecer una rutina diaria de seguimiento:** revisar Kanban, registrar las tres preguntas de seguimiento e impedimentos y mantener WIP de una historia en Desarrollo. | Se revisó y reorganizó el tablero, se trasladó H06 y se asignaron las historias de Sprint 2. Se conservaron los estados iniciales para evitar declarar trabajo terminado antes de implementarlo. El registro diario y la comprobación continuada del WIP deberán completarse durante la ejecución. | [GitHub Project — Board](https://github.com/users/RobertoDanRam/projects/1/views/2) · [H06 — trabajo pendiente](https://github.com/RobertoDanRam/apartalo-barberia/issues/6) |
| **2. Integrar pruebas desde el inicio de cada historia:** activar `.venv`, escribir pruebas antes del código y comprobar criterios de aceptación. | Se descompuso cada historia en tareas explícitas de pruebas, desarrollo y documentación. Se reservó una regresión ROJA y posterior corrección VERDE para H16, además de ciclos TDD para R3. La ejecución y sus resultados se documentarán en el Ejercicio 3. | [H16 — tareas de TDD](https://github.com/RobertoDanRam/apartalo-barberia/issues/23) · [H09 — tareas de R3](https://github.com/RobertoDanRam/apartalo-barberia/issues/9) · [H10 — tareas de R3](https://github.com/RobertoDanRam/apartalo-barberia/issues/10) |

**Evaluación al planificar:**

Ambas acciones se incorporaron a la organización del Sprint 2. La primera ya se refleja en la reorganización del Project; la segunda se refleja en las tareas de prueba planificadas.

Su cumplimiento definitivo no se presume: deberá comprobarse con el historial de trabajo, los registros del burndown y las ejecuciones de pytest.

## 10.6 Pronóstico (Figura 7 del Tema 14)

**Sombreros:** 🎩 PO prioriza, 🎩 SM facilita.

**Velocidad utilizada para el pronóstico: 11 SP por sprint**, correspondiente a la velocidad real del Sprint 1.

El pronóstico se construye recorriendo las historias del backlog pendiente en orden de prioridad MoSCoW: primero Must, después Should y finalmente Could.

Se excluyen:

- H02, H03 y H05, ya entregadas durante el Sprint 1.
- H06, H16, H09 y H10, seleccionadas para el Sprint 2.
- Los requisitos no funcionales sin puntos de historia.
- Las épicas Won't, que no forman parte del alcance previsto.

Se incluyen las demás historias pendientes.

### Refinamiento necesario

H07B y H11 tienen 8 SP cada una y superan la carga máxima actualizada de 7.5 SP por historia.

Para poder realizar un pronóstico respetando el límite, se simula su división en partes de 5 y 3 puntos:

- H07B-A: validación de cita, 5 SP.
- H07B-B: registro de cita, 3 SP.
- H11-A: generación de exportación, 5 SP.
- H11-B: entrega y comprobación del archivo exportado, 3 SP.

**Estas divisiones son propuestas para pronóstico, no Issues creados ni puntos formalmente aprobados por el PO.** Las estimaciones deberán confirmarse durante el refinamiento correspondiente.

### Backlog pendiente estimado

| Historia | Prioridad | Puntos |
|---|---|---:|
| H07A — Seleccionar servicio y horario | Must | 5 |
| H07B — Validar y registrar una cita | Must | 8 |
| H01 — Consultar servicios y precios | Should | 2 |
| H04 — Consultar desglose del total | Should | 3 |
| H08 — Consultar agenda diaria | Should | 5 |
| H12 — Consultar política de cancelaciones | Should | 2 |
| H13 — Recibir confirmación | Should | 3 |
| H11 — Exportar agenda diaria | Could | 8 |
| H14 — Consultar citas asignadas | Could | 5 |
| H15 — Generar comprobante de cancelación | Could | Pendiente de estimación |
| **Total conocido** | | **41 SP** |

H15 todavía no tiene puntos estimados y por ello no puede incorporarse de manera exacta al cálculo numérico.

### Pronóstico con líneas de corte

Se aplica la regla: recorrer las historias en orden y cerrar un sprint cuando la siguiente historia no cabe dentro de los 11 puntos disponibles.

| Sprint | Historias (en orden de prioridad) | Puntos |
|---|---|---:|
| **Sprint 3** | H07A (5) + H07B-A propuesta (5). **Corte:** la siguiente parte, de 3 puntos, no cabe. | **10** |
| **Sprint 4** | H07B-B propuesta (3) + H01 (2) + H04 (3). **Corte:** H08 tiene 5 puntos y solo quedan 3 disponibles. | **8** |
| **Sprint 5** | H08 (5) + H12 (2) + H13 (3). **Corte:** H11-A requiere 5 y queda 1 disponible. | **10** |
| **Sprint 6** | H11-A propuesta (5) + H11-B propuesta (3). **Corte:** H14 requiere 5 y solo quedan 3 disponibles. | **8** |
| **Sprint 7** | H14 (5). Se reserva la capacidad restante para H15, sujeta a estimación. | **5 + H15, si cabe** |
| **Total estimado sin H15** | Historias pendientes con estimación conocida. | **41 SP** |

### ¿Cuántos sprints más necesito para vaciar el backlog?

**Se proyectan cinco sprints adicionales, del Sprint 3 al Sprint 7, para las historias pendientes que ya tienen puntos estimados.**

Esto supone que las divisiones propuestas de H07B y H11 son aprobadas y que el Sprint 2 entrega las historias actualmente comprometidas.

El número definitivo depende de H15: si se estima en seis puntos o menos, podría caber en el espacio disponible del Sprint 7. Si no cabe, necesitará otro sprint o una nueva división.

Por lo tanto, el pronóstico es **cinco sprints para el backlog conocido**, sujeto a refinamiento de H15 y a los resultados reales del Sprint 2.

### Interpretación del pronóstico

El uso de la velocidad real de 11 SP produce un pronóstico más conservador que utilizar únicamente las velocidades históricas de referencia.

El backlog se ordena priorizando las funciones esenciales de reservación y agenda antes de las características secundarias.

Se evita asumir que una historia de 8 SP cabe dentro del nuevo límite de 7.5, por lo que esas historias se señalan expresamente para dividirse antes de desarrollarse.

Si el Sprint 2 no entrega los 16 puntos seleccionados, las historias que queden pendientes deberán reincorporarse al backlog y el pronóstico tendrá que actualizarse.

## Conclusión

La planeación del Sprint 2 parte de datos reales: 14 puntos comprometidos y 11 entregados en el Sprint 1, con una velocidad real de 11 SP.

La carga máxima actualizada es de 7.5 SP por historia, lo que permite mantener H16 como una sola historia de 3 puntos y exige refinar las historias futuras de 8 puntos.

Se prepararon cuatro historias funcionales, un requisito no funcional y 33 horas estimadas de trabajo. Aunque la capacidad nominal del calendario original permitiría cubrir esas horas, el compromiso de 16 SP presenta riesgo frente a la velocidad anterior.

Como respuesta, se limita el alcance a las reglas esenciales, se excluyen funcionalidades opcionales y se mantienen los criterios de aceptación y las pruebas automatizadas como condiciones obligatorias de entrega.

Finalmente, el pronóstico muestra cinco sprints adicionales para las historias pendientes con estimación conocida, sujeto a la evolución de la velocidad, la descomposición de historias grandes y la estimación de H15.