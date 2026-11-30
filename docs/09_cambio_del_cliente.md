# 9. El cliente cambió de opinión

> Evidencia 2 · Ejercicio 1 · Temas 5, 6 y 7 · 🎩 Product Owner (PO) y desarrollador

**Proyecto:** Apártalo — Barbería Filo  
**Variante:** 1 — Barbería Filo  
**Fecha de elaboración:** 30 de noviembre de 2026

**El aviso de mi cliente (copiado tal cual):**

> Don Rogelio: "El 50 % espanta a la gente. Mejor que les cueste menos, pero que avisen."

**Regla que cambia:** R2 — Política de cancelaciones.

**Regla anterior:** cancelar con al menos 2 horas y menos de 24 horas de anticipación generaba un cargo del 50 % del total reservado.

**Regla nueva:** cancelar con al menos 2 horas y menos de 24 horas de anticipación genera un cargo del 30 % del total reservado.

Las cancelaciones con 24 horas o más siguen siendo gratuitas. Las cancelaciones con menos de 2 horas y las inasistencias siguen generando un cargo del 100 %.

## 9.1 La historia del cambio

**Sombrero:** 🎩 Product Owner.

- **Issue nuevo:** [H16 — Reducir al 30 % el cargo por cancelación anticipada (#23)](https://github.com/RobertoDanRam/apartalo-barberia/issues/23).
- **Historia original:** [H05 — Calcular cargo de cancelación (R2) (#5)](https://github.com/RobertoDanRam/apartalo-barberia/issues/5).

### Historia H16

**Como:** Administrador de Barbería Filo.

**Quiero:** reducir del 50 % al 30 % el cargo de cancelación para los clientes que avisen con al menos 2 horas y menos de 24 horas de anticipación.

**Para:** incentivar a los clientes a informar sus cancelaciones oportunamente, manteniendo una penalización más accesible.

### Criterios de aceptación

1. Si el cliente cancela con 24 horas o más de anticipación, el cargo es del 0 %.
2. Si cancela con al menos 2 horas y menos de 24 horas, el cargo es del 30 %.
3. Si cancela con menos de 2 horas, el cargo es del 100 %.
4. Si el cliente no se presenta, el cargo es del 100 %.
5. Para una reservación de $200, cancelar exactamente con 2 horas de anticipación genera un cargo de $60.
6. Los precios de servicios y descuentos de R1 no se modifican.

La historia H05 permanece como evidencia histórica del requisito original del Sprint 1. H16 registra la solicitud nueva del cliente para el Sprint 2.

## 9.2 Análisis de impacto

**Sombreros:** 🎩 Product Owner y desarrollador.

| Elemento | ¿Cambia, se queda igual o hay que revisarlo? | Por qué |
|---|---|---|
| H16 — Nueva política (#23) | **Cambia / Nuevo** | Registra el requerimiento del cliente y el porcentaje del 30 %. |
| H05 — Cargo de cancelación (#5) | **Se queda igual** | Documenta la historia original de R2 durante el Sprint 1. |
| H06 — Registrar inasistencias (#6) | **Se queda igual** | La penalización por inasistencia permanece en el 100 %. |
| H12 — Consultar política de cancelaciones (#12) | **Hay que revisarlo** | Cuando se implemente, deberá informar el porcentaje actualizado. |
| H15 — Generar comprobante de cancelación (#19) | **Hay que revisarlo** | El comprobante deberá mostrar el cargo calculado con la política vigente. |
| `features/02_cancelacion.feature` | **Cambia** | Se actualizan los ejemplos que anteriormente tenían el 50 %. |
| `features/01_total_servicio.feature` | **Se queda igual** | Corresponde a R1, que no cambia. |
| `tests/aceptacion/test_r2_aceptacion.py` | **Cambia en el Ejercicio 3** | Las expectativas de 23 y 2 horas pasarán de $100 a $60, incluyendo nuevos límites. |
| `tests/unitarias/test_r2.py` | **Hay que revisarlo en el Ejercicio 3** | Las pruebas unitarias deben verificar el nuevo porcentaje y los límites originales. |
| `tests/unitarias/test_regresion.py` | **Se queda igual** | El caso de cancelación exactamente a las 24 horas sigue siendo gratuito. |
| `tests/rnf/test_robustez.py` | **Se queda igual** | El rechazo de entradas inválidas no depende del porcentaje. |
| Función `cargo_cancelacion()` en `src/apartalo/reglas.py` | **Cambia en el Ejercicio 3** | Para el intervalo intermedio, el multiplicador deberá pasar de 0.50 a 0.30. |
| Función `calcular_total()` en `src/apartalo/reglas.py` | **Se queda igual** | Los precios y descuentos de R1 no cambian. |
| `docs/04_refinamiento.md` | **Se queda igual** | Conserva la documentación histórica del Sprint 1. |
| `docs/05_sprint1.md` | **Se queda igual** | Mantiene el compromiso y cierre originales del Sprint 1. |
| `docs/06_tdd.md` | **Se queda igual** | Conserva la evidencia de los ciclos ROJO y VERDE anteriores. |
| `docs/07_rnf.md` | **Se queda igual** | Los requisitos no funcionales anteriores no cambian por el nuevo porcentaje. |
| `docs/09_cambio_del_cliente.md` | **Cambia** | Documenta el aviso, su impacto, refinamiento, escenarios y tabla FIT. |
| `docs/10_sprint2_planeacion.md` | **Hay que revisarlo en el Ejercicio 2** | Debe incluir H16 y su estimación en el Sprint 2. |
| `docs/11_tdd_sprint2.md` | **Hay que revisarlo en el Ejercicio 3** | Registrará la regresión ROJA, la corrección VERDE y sus resultados reales. |
| `CHANGELOG.md` | **Hay que revisarlo en el Ejercicio 6** | La versión 1.0 deberá mencionar el cambio de R2. |

**Conclusión del impacto:** el cambio se concentra en el porcentaje del intervalo intermedio de R2, pero requiere actualizar los criterios de aceptación, escenarios y pruebas correspondientes. El comportamiento de R1, la cancelación gratuita y la inasistencia no deben alterarse.

## 9.3 Refinamiento

**Sombrero:** 🎩 Product Owner.

- **Prioridad MoSCoW:** Must.
- **Puntos estimados:** 3 story points.
- **Issue:** [H16 (#23)](https://github.com/RobertoDanRam/apartalo-barberia/issues/23).
- **Historia original:** [H05 (#5)](https://github.com/RobertoDanRam/apartalo-barberia/issues/5).

### Justificación de la prioridad

Se asigna prioridad Must porque el cliente solicitó expresamente modificar su política de cancelaciones. La nueva versión de R2 debe cumplir esta condición antes de considerarse aceptada para el Sprint 2.

### Justificación de los puntos

Se estiman inicialmente 3 puntos porque ya existe una implementación de `cargo_cancelacion()` y el cambio se concentra en una condición específica.

Sin embargo, el trabajo incluye modificar escenarios, actualizar pruebas de aceptación y unitarias, comprobar límites y demostrar que las demás condiciones de R2 no se rompieron.


### ¿Cabe en mi carga máxima actualizada?

**Sí. H16 cabe dentro de la carga máxima actualizada del Sprint 2.**

Para obtenerla se utilizaron las dos últimas velocidades de referencia de Barbería Filo (18 y 16 SP) y la velocidad real del Sprint 1 (11 SP).

**Operación:**

Velocidad promedio = (18 + 16 + 11) / 3 = 15 SP.

Carga máxima por historia = 15 / 2 = **7.5 SP**.

La historia H16 tiene una estimación de **3 story points**, por lo que no supera el límite actualizado de 7.5 SP.

En la Evidencia 1 la carga máxima era de 8 SP. Ahora disminuye a 7.5 SP, debido a la incorporación de la velocidad real obtenida durante el Sprint 1.

**Conclusión:** H16 cumple la restricción de tamaño y puede desarrollarse como una sola historia durante el Sprint 2.

### División de la historia

**No fue necesario dividir H16**, porque sus 3 SP se encuentran por debajo de la carga máxima actualizada de 7.5 SP.

Además, representa un cambio funcional concreto: sustituir el porcentaje intermedio de cancelación del 50 % por el 30 %, conservando los demás límites de R2.


### División de la historia

La historia no se ha dividido inicialmente porque representa un cambio funcional concreto. La decisión definitiva depende del cálculo de la carga máxima actualizada.

### Revisión INVEST

- **I — Independiente:** puede verificarse sobre R2 sin modificar los precios de R1.
- **N — Negociable:** el porcentaje de penalización puede discutirse con Don Rogelio.
- **V — Valiosa:** incentiva avisos de cancelación con una penalización menor.
- **E — Estimable:** se identificaron la función, las pruebas y los documentos afectados.
- **S — Pequeña:** la historia tiene 3 story points y cumple la carga máxima actualizada de 7.5 SP, por lo que no requiere división.
- **T — Con pruebas:** se verifica mediante ejemplos con los límites de 24 y 2 horas.

## 9.4 Escenarios actualizados

**Sombrero:** 🎩 Desarrollador.

**Archivo modificado:** `features/02_cancelacion.feature`.

Se actualizó el escenario de cálculo de cancelaciones para reflejar el porcentaje del 30 %.

### Valores límite incluidos

| Anticipación | Porcentaje esperado | Cargo sobre $200 |
|---|---:|---:|
| 48 horas | 0 % | $0 |
| 24 horas | 0 % | $0 |
| 23.99 horas | 30 % | $60 |
| 23 horas | 30 % | $60 |
| 2.01 horas | 30 % | $60 |
| 2 horas exactas | 30 % | $60 |
| 1.99 horas | 100 % | $200 |
| 1 hora | 100 % | $200 |
| 0 horas | 100 % | $200 |

El escenario de inasistencia permanece separado y genera un cargo del 100 %.

Cada escenario comprueba una sola operación: calcular el cargo por cancelación o calcular el cargo por inasistencia.

Los escenarios de R1 permanecen sin modificaciones.

## 9.5 Tabla FIT: antes y después

**Sombreros:** 🎩 Product Owner y desarrollador.

Esta tabla se elaboró antes de modificar el código de la regla R2. La columna de predicción indica si el código anterior aprobaría una prueba que exija el comportamiento nuevo.

El importe reservado para todos los casos es de $200.

| Total reservado | Horas o condición | Esperado antes del aviso | Esperado ahora | ¿Mi código actual pasaría? (predicción) | Resultado real |
|---|---|---|---|---|---|
| $200 | 48 horas | $0 | $0 | ✅ | Pendiente Ej. 3 |
| $200 | 24 horas | $0 | $0 | ✅ | Pendiente Ej. 3 |
| $200 | 23.99 horas | $100 | $60 | ❌ | Pendiente Ej. 3 |
| $200 | 23 horas | $100 | $60 | ❌ | Pendiente Ej. 3 |
| $200 | 2.01 horas | $100 | $60 | ❌ | Pendiente Ej. 3 |
| $200 | 2 horas | $100 | $60 | ❌ | Pendiente Ej. 3 |
| $200 | 1.99 horas | $200 | $200 | ✅ | Pendiente Ej. 3 |
| $200 | 1 hora | $200 | $200 | ✅ | Pendiente Ej. 3 |
| $200 | 0 horas | $200 | $200 | ✅ | Pendiente Ej. 3 |
| $200 | Inasistencia | $200 | $200 | ✅ | Pendiente Ej. 3 |

### Predicción

Se espera que fallen cuatro casos: 23.99, 23, 2.01 y 2 horas. El código de la Evidencia 1 devuelve $100 para esas entradas, mientras que el nuevo requisito exige $60.

Los demás casos deberían aprobar porque sus condiciones permanecen iguales.

En el Ejercicio 3 se actualizarán primero las pruebas de aceptación sin modificar la implementación. Se ejecutará pytest para documentar los fallos y realizar el commit ROJO.

Después se modificará `cargo_cancelacion()` para aplicar el nuevo porcentaje, se volverán a ejecutar las pruebas y se realizará el commit VERDE.

La última columna se completará con los resultados reales de esa ejecución.

## 9.6 Reflexión: ¿por qué en cascada sería caro?

En cascada, modificar R2 después de aprobar el análisis y las pruebas podría exigir rehacer documentación, diseño y validaciones de etapas anteriores.  
En nuestro proyecto ágil conservamos H05 como evidencia histórica y registramos el nuevo requisito en H16, identificando exactamente qué elementos cambiarán.  
Aplicamos el valor del Manifiesto Ágil **«Respuesta ante el cambio sobre seguir un plan»**, porque priorizamos la necesidad actual de Don Rogelio.  
Las pruebas automatizadas y el ciclo ROJO–VERDE permitirán incorporar el 30 % sin romper las reglas de cancelación que ya funcionaban.