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

## 11.2 R3 con TDD

Función: `reglas.<nombre>()`

| Ciclo | Commit ROJO | Commit VERDE | Commit REFACTOR (si hubo) |
|---|---|---|---|
| 1 | | | |
| 2 | | | |

Decisiones de PO sobre dudas de R3:

## 11.3 R3 de escenario a prueba

- `.feature`: `features/<archivo>.feature`
- Prueba de aceptación: `tests/aceptacion/<archivo>.py`

## 11.4 Un requisito no funcional más

- **Restricción:** #
- **Por qué esta y no otra:**
- **Prueba:** `tests/rnf/<archivo>.py`
- **Cómo quedó mi DoD:**

## 11.5 Cobertura de R3

- **Caminos** (cada `return` y cada `raise`):
- **Caminos que recorren mis pruebas:**
- **Cobertura:**
- **Resultado final de `pytest`:** ___ passed
