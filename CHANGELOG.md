# Registro de cambios — Apártalo, Barbería Filo

Se conservan las fechas nominales de los sprints. La evidencia de implementación del Sprint 2 se documentó durante la ampliación del plazo, principalmente el **29 y 30 de noviembre de 2026**; no se atribuyen esos commits a fechas anteriores.

## [v1.0] — Sprint 2 (periodo nominal: 11–23 nov 2026)

### Agregado
- **R3, H09:** validación de una sola reservación por cliente y fecha, incluso cuando se solicita otro horario (`reserva_permitida()`).
- **R3, H10:** límite de tres reservaciones simultáneas por fecha y horario; una cuarta solicitud se rechaza.
- Escenarios Gherkin de R3 y **13 pruebas de aceptación**, además de pruebas unitarias y de datos inválidos.
- **RNF03:** pruebas automatizadas marcadas `rnf` para comprobar las seis salidas explícitas de `cargo_cancelacion()`.
- Evidencia de dos ciclos ROJO → VERDE de R3 y cobertura de **9/9 salidas explícitas** de la función de reservaciones.

### Cambiado
- **H16, R2:** por solicitud de Don Rogelio, el cargo por cancelar con **al menos 2 y menos de 24 horas** cambió del **50 % al 30 %**.
- Se actualizaron las expectativas de pruebas unitarias, de aceptación y la tabla FIT sin alterar las reglas de cancelación gratuita (24 horas o más), cancelación tardía (menos de 2 horas) e inasistencia (100 %).

### Corregido
- Se eliminó código repetido e inalcanzable de `reserva_permitida()`.
- Se validan identificadores, fechas, horarios y estructuras de reservas inválidos mediante `ValueError`.
- **83 pruebas aprobadas, ninguna fallida** en la última ejecución documentada (`evidencias/sprint2_r3_cobertura.txt`).

### Pendiente fuera de esta liberación
- **H06 — Registrar inasistencias:** está implementada la penalización por inasistencia, pero no se ha acreditado el registro completo de una cita como inasistencia ni todos sus criterios de aceptación. No se declara liberada ni se contabilizan sus 3 SP como entregados.
- H15 y las demás historias no aceptadas continúan en el backlog.

> **Control de liberación:** crear el tag `v1.0` únicamente después de revisar y aceptar las historias implementadas, sincronizar el Project, ejecutar pytest en verde y actualizar el cierre del Sprint 2.

## [v0.1] — Sprint 1 (periodo nominal: 27 oct–9 nov 2026)

### Agregado
- **H02, R1:** cálculo del precio combinado de corte y barba con descuento del 15 % ($255 sobre $300).
- **H03, R1:** descuento adicional de $20 al acumular al menos cinco visitas mensuales.
- **H05, R2:** política original de cargos por cancelación: gratis con 24 horas o más, 50 % en el intervalo intermedio y 100 % en menos de 2 horas o por inasistencia.
- **RNF02:** pruebas de robustez y rechazo de entradas inválidas.
- **11 de 14 story points** entregados, con H06 pendiente para el Sprint 2.
