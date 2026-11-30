# 11. TDD del Sprint 2
> Evidencia 2 · Ejercicio 3 · Temas 8 y 9 · 🎩 desarrollador


## 11.1 Regresión real: cambio del cliente en R2

**Sombrero:** Desarrollador.

**Historia:** [H16 — Reducir al 30 % el cargo por cancelación (#23)](https://github.com/RobertoDanRam/apartalo-barberia/issues/23).

**Regla original:** cancelar con al menos 2 horas y menos de 24 horas de anticipación generaba un cargo del 50 %.

**Regla nueva:** el cargo para ese intervalo es del 30 %.

### Fase ROJA: primero modificar las pruebas

Se actualizó el `parametrize` del archivo `tests/aceptacion/test_r2_aceptacion.py` para exigir el cargo del 30 %, sin modificar inicialmente el código de `cargo_cancelacion()`.

Se ejecutó:

```powershell
python -m pytest -v
```

**Salida real de pytest:**

```text
FAILED tests/aceptacion/test_r2_aceptacion.py::test_cancelacion_r2[23.99-60] - assert 100.0 == 60
FAILED tests/aceptacion/test_r2_aceptacion.py::test_cancelacion_r2[23-60] - assert 100.0 == 60
FAILED tests/aceptacion/test_r2_aceptacion.py::test_cancelacion_r2[2.01-60] - assert 100.0 == 60
FAILED tests/aceptacion/test_r2_aceptacion.py::test_cancelacion_r2[2-60] - assert 100.0 == 60

4 failed, 36 passed in 0.28s
```

**Resultado:** ROJO confirmado. Las cuatro pruebas fallaron porque el código seguía calculando $100 en lugar de $60 para una reservación de $200.

**Commit ROJO:** [5808785 — pruebas con la regla nueva de cancelación](https://github.com/RobertoDanRam/apartalo-barberia/commit/5808785).

**Commit VERDE:** [b7885b1 — Aplicar nueva política de cancelación del 30 %](https://github.com/RobertoDanRam/apartalo-barberia/commit/b7885b1).

**Archivo de evidencia:** `evidencias/sprint2_cambio_rojo.txt`.

### Comparación con la predicción FIT

| Anticipación | Resultado esperado | Resultado con código anterior | ¿Coincidió la predicción? |
|---|---:|---:|---|
| 23.99 horas | $60 | $100 | Sí, falló |
| 23 horas | $60 | $100 | Sí, falló |
| 2.01 horas | $60 | $100 | Sí, falló |
| 2 horas | $60 | $100 | Sí, falló |

La predicción del Ejercicio 1 fue correcta: se anticiparon cuatro fallos y se observaron exactamente cuatro.

### Fase VERDE: corregir la implementación

Una vez registrado el commit ROJO, se modificó `src/apartalo/reglas.py`.

En el intervalo de cancelación de al menos 2 horas y menos de 24 horas, se sustituyó el multiplicador `0.50` por `0.30`.

Además, se actualizaron las pruebas unitarias de `tests/unitarias/test_r2.py`, que todavía esperaban el porcentaje anterior.

Se conservaron sin cambios las condiciones de cancelación gratuita desde 24 horas, penalización del 100 % antes de 2 horas e inasistencia.

**Salida real de pytest:**

```text
43 passed in 0.18s
```

**Resultado:** VERDE confirmado. Toda la suite disponible después del cambio aprobó sin fallos.

**Evidencia:** `evidencias/sprint2_cambio_verde.txt`.

**Historial:** [Commits del repositorio](https://github.com/RobertoDanRam/apartalo-barberia/commits/main).

### ¿El defecto estaba en la prueba o en el código?

Cuando el Product Owner acepta un cambio de requisito, las pruebas deben actualizarse para representar el nuevo comportamiento solicitado.

En este caso, el fallo esperado no significaba que la nueva prueba estuviera equivocada. Significaba que la implementación anterior ya no cumplía la política actual de Don Rogelio.

Las pruebas unitarias antiguas que esperaban el 50 % también tuvieron que actualizarse, porque sus expectativas representaban un requisito reemplazado.

Si se modificaran las pruebas únicamente para que aprobaran sin consultar al PO, se ocultaría el incumplimiento del requisito y se produciría una falsa sensación de calidad.

Por ello, el orden correcto fue: actualizar los criterios comprobables, ejecutar y registrar el ROJO, corregir el código y verificar el VERDE.

### Conclusión del ciclo

El ciclo ROJO → VERDE demostró que las pruebas automatizadas detectan una regresión ocasionada por un cambio del cliente.

Se comprobaron las cuatro diferencias previstas y después se logró una ejecución completamente verde, sin modificar las reglas de R1 ni los límites restantes de R2.


## 11.2 R3 con TDD: dos ciclos ROJO y VERDE

**Sombrero:** Desarrollador.

Se implementó la regla R3 mediante la función
`reserva_permitida()` en `src/apartalo/reglas.py`.

La función recibe el identificador del cliente, la fecha,
la hora y las reservaciones existentes.

Devuelve `True` cuando la reservación cumple las restricciones,
`False` cuando alguna restricción impide reservar y lanza
`ValueError` si recibe datos inválidos.

### Decisiones del Product Owner

**H09 — Una cita por cliente al día**

Se considera el mismo día cuando dos reservaciones tienen
la misma fecha de calendario (AAAA-MM-DD), aunque sus
horarios sean diferentes.

Un cliente no puede realizar una segunda reservación
en esa misma fecha.

**H10 — Máximo tres reservaciones por horario**

La barbería dispone de tres sillas, por lo que admite
un máximo de tres reservaciones para una misma fecha
y hora.

Una cuarta solicitud debe rechazarse. Las citas de
otros horarios o fechas no ocupan las sillas del horario
solicitado.

Estas decisiones se aplicaron a las pruebas y a los
criterios de aceptación de las historias correspondientes.

### Ciclo 1: H09

**ROJO:** Se escribieron cinco pruebas unitarias antes de
implementar `reserva_permitida()`. Las cinco fallaron porque
la función todavía no existía.

Commit ROJO:
[a70ae61](https://github.com/RobertoDanRam/apartalo-barberia/commit/a70ae61)

**VERDE:** Se implementó la validación de una cita por
cliente y fecha.

Resultado: 48 pruebas aprobadas en la suite completa.

Commit VERDE:
[c39e9bb](https://github.com/RobertoDanRam/apartalo-barberia/commit/c39e9bb)

### Ciclo 2: H10

**ROJO:** Se agregaron ocho pruebas unitarias para comprobar
la disponibilidad de las tres sillas.

Resultado del archivo H10: seis pruebas aprobadas y dos
fallidas. Fallaron los casos con tres y cuatro sillas
ocupadas, porque aún no se había implementado ese límite.

Commit ROJO:
[7a99522](https://github.com/RobertoDanRam/apartalo-barberia/commit/7a99522)

**VERDE:** Se incorporó un contador de reservaciones por
fecha y hora. Cuando hay tres o más reservaciones,
la función devuelve `False`.

Resultado: 56 pruebas aprobadas en la suite completa.

Commit VERDE:
[50671f4](https://github.com/RobertoDanRam/apartalo-barberia/commit/50671f4)

### Resumen de los ciclos

| Historia | ROJO | VERDE | Resultado |
|---|---|---|---|
| H09 | a70ae61 | c39e9bb | Una cita por cliente y día |
| H10 | 7a99522 | 50671f4 | Máximo tres citas por horario |

Los cuatro commits son visibles en el historial del repositorio.

## 11.3 R3: de escenario Gherkin a prueba de aceptación

Se creó el archivo `features/03_reservaciones.feature`
con escenarios de H09 y H10 y sus respectivas tablas
de Ejemplos.

Los escenarios contemplan estos valores límite:

**H09:** ausencia de reservaciones anteriores, una
reservación del mismo cliente y fecha, una reservación
del mismo cliente en otra fecha y reservaciones de
otros clientes.

**H10:** cero, una, dos, tres y cuatro reservaciones
para el mismo horario, además de citas correspondientes
a otras fechas y horas.

Posteriormente se convirtieron los escenarios en pruebas
automatizadas con `@pytest.mark.parametrize` y comentarios
`# Dado`, `# Cuando` y `# Entonces`.

Archivo:
`tests/aceptacion/test_r3_aceptacion.py`

Resultado obtenido:

- 13 pruebas de aceptación R3 aprobadas.
- 69 pruebas aprobadas en la suite completa.
- Ninguna prueba fallida.

Evidencia:
[evidencias/sprint2_r3_aceptacion.txt](../evidencias/sprint2_r3_aceptacion.txt)

Commit:
[fe11b2a](https://github.com/RobertoDanRam/apartalo-barberia/commit/fe11b2a)

## 11.4 Requisito no funcional adicional: RNF03

**Requisito seleccionado:** RNF03 — Cobertura de las
salidas de la regla de cancelación R2.

Se incorporó al Definition of Done (DoD) del Sprint 2
la comprobación de las salidas normales y de error
de `cargo_cancelacion()` mediante pruebas automatizadas.

Para cumplirlo se creó:
`tests/rnf/test_cobertura_r2.py`

Las pruebas utilizan la marca `@pytest.mark.rnf`
y verifican cancelaciones gratuitas, cargos del 30 %,
cargos del 100 %, inasistencia y entradas inválidas.

Resultados:

- 8 pruebas nuevas de RNF03 aprobadas.
- 11 pruebas aprobadas al ejecutar `pytest -m rnf`.
- 77 pruebas aprobadas en la suite completa después
  de incorporar RNF03.

La función `cargo_cancelacion()` contiene seis
instrucciones de salida explícitas:

| Salida | Comportamiento | Comprobada |
|---|---|---|
| raise 1 | Total inválido | Sí |
| return 1 | Inasistencia | Sí |
| raise 2 | Horas inválidas | Sí |
| return 2 | Cancelación con 24 horas o más | Sí |
| return 3 | Cargo del 30 % entre 2 y menos de 24 horas | Sí |
| return 4 | Cargo del 100 % con menos de 2 horas | Sí |

Se comprobaron las seis salidas explícitas de R2.

Evidencia:
[evidencias/sprint2_rnf03.txt](../evidencias/sprint2_rnf03.txt)

Commit:
[26c2580](https://github.com/RobertoDanRam/apartalo-barberia/commit/26c2580)

## 11.5 Cobertura de caminos de R3

Se revisó el código de `reserva_permitida()` junto con
su validador interno `validar_datos()`.

Para este ejercicio se contabilizó cada instrucción
explícita `return` y `raise`.

### Inventario de salidas

| N.º | Salida | Condición | Prueba |
|---|---|---|---|
| 1 | raise | Identificador de cliente inválido | cliente_vacio |
| 2 | raise | Formato de fecha inválido | formato_fecha_invalido |
| 3 | raise | Fecha de calendario inexistente | fecha_inexistente |
| 4 | raise | Formato de hora inválido | hora_invalida |
| 5 | raise | Colección de reservas inválida | lista_reservas_invalida |
| 6 | raise | Elemento de reserva que no es diccionario | elemento_reserva_invalido |
| 7 | return False | El cliente ya tiene cita ese día (H09) | mismo_cliente_mismo_dia |
| 8 | return False | Las tres sillas están ocupadas (H10) | tres_sillas_ocupadas |
| 9 | return True | La reservación cumple H09 y H10 | cero_sillas_ocupadas |

**Total de instrucciones de salida explícitas:** 9.

**Salidas comprobadas por pruebas:** 9.

**Cobertura de salidas explícitas:** 9 / 9 = 100 %.

Este cálculo corresponde únicamente a las instrucciones
`return` y `raise` solicitadas en el ejercicio, no a
una medición automatizada de cobertura total de
líneas, ramas o combinaciones de condiciones.

Para verificar los errores se creó:
`tests/unitarias/test_r3_invalidos.py`

Las seis pruebas de datos inválidos aprobaron.

También se eliminó código duplicado e inalcanzable
que había quedado después del `return True` de R3,
sin modificar el comportamiento de las reglas.

### Ejecución final de pytest

Se ejecutó la suite completa después de incorporar
las pruebas de aceptación, las pruebas RNF y las
pruebas de entradas inválidas de R3.

Comando ejecutado:

    python -m pytest -v

Resultado real:

    ============================= 83 passed in 0.36s =============================

**Resultado final: 83 pruebas aprobadas, 0 fallidas.**

Evidencia:
[evidencias/sprint2_r3_cobertura.txt](../evidencias/sprint2_r3_cobertura.txt)

Commit:
[26c2580](https://github.com/RobertoDanRam/apartalo-barberia/commit/26c2580)

### Conclusión del Ejercicio 3

Se realizó una regresión auténtica de R2, se
completaron dos ciclos ROJO → VERDE para R3, se
transformaron los escenarios Gherkin en pruebas
de aceptación y se comprobó RNF03.

La suite terminó en verde y las nueve instrucciones
de salida explícitas de R3 quedaron comprobadas.
