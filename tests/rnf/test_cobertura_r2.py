
import pytest
from apartalo import reglas


@pytest.mark.rnf
@pytest.mark.parametrize(
    "total,horas,inasistencia,esperado",
    [
        # Cancelacion gratuita: 24 horas o mas.
        (200, 48, False, 0),
        (200, 24, False, 0),

        # Cancelacion intermedia: 30 %.
        (200, 2, False, 60),

        # Cancelacion tardia: 100 %.
        (200, 1.99, False, 200),

        # Inasistencia: 100 %.
        (200, None, True, 200),
    ],
    ids=[
        "cancelacion_48_horas",
        "cancelacion_24_horas",
        "cancelacion_2_horas",
        "cancelacion_menos_2_horas",
        "inasistencia",
    ],
)
def test_rnf03_resultados_validos(
    total, horas, inasistencia, esperado
):
    # Dado: una solicitud de cancelacion o inasistencia.
    # Cuando: se aplica la regla R2.
    resultado = reglas.cargo_cancelacion(
        total,
        horas,
        inasistencia=inasistencia,
    )

    # Entonces: se devuelve la penalizacion correcta.
    assert resultado == esperado


@pytest.mark.rnf
@pytest.mark.parametrize(
    "total,horas",
    [
        (-1, 2),
        (200, -1),
        (200, None),
    ],
    ids=[
        "total_negativo",
        "horas_negativas",
        "horas_no_informadas",
    ],
)
def test_rnf03_rechaza_entradas_invalidas(
    total, horas
):
    # Dado: una solicitud con entradas invalidas.
    # Cuando: se intenta calcular el cargo.
    # Entonces: la regla debe lanzar ValueError.
    with pytest.raises(ValueError):
        reglas.cargo_cancelacion(total, horas)
