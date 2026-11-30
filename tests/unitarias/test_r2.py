
import pytest
from apartalo import reglas


@pytest.mark.unitaria
@pytest.mark.parametrize("horas,esperado", [
    (48, 0),
    (24, 0),
    (23.99, 60),
    (23, 60),
    (2.01, 60),
    (2, 60),
    (1.99, 200),
    (1, 200),
    (0, 200),
])
def test_cargos_cancelacion(horas, esperado):
    # Comprobar la nueva politica del 30 %
    # sin modificar los limites de R2.
    assert reglas.cargo_cancelacion(200, horas) == esperado


@pytest.mark.unitaria
def test_inasistencia():
    # La inasistencia mantiene el cargo del 100 %.
    assert reglas.cargo_cancelacion(
        200, inasistencia=True
    ) == 200


@pytest.mark.unitaria
@pytest.mark.parametrize("total,horas", [
    (-1, 2),
    (200, -1),
    (200, None),
])
def test_r2_rechaza_datos_invalidos(total, horas):
    # Los datos invalidos deben seguir rechazandose.
    with pytest.raises(ValueError):
        reglas.cargo_cancelacion(total, horas)
