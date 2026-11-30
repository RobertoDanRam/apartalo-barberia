
import pytest
from apartalo import reglas


@pytest.mark.unitaria
@pytest.mark.parametrize(
    "cliente,fecha,hora,reservas",
    [
        # 1. Identificador de cliente vacio.
        (
            "",
            "2026-12-01",
            "10:00",
            [],
        ),

        # 2. Formato de fecha incorrecto.
        (
            "C001",
            "01-12-2026",
            "10:00",
            [],
        ),

        # 3. Fecha de calendario inexistente.
        (
            "C001",
            "2026-02-30",
            "10:00",
            [],
        ),

        # 4. Hora fuera del rango permitido.
        (
            "C001",
            "2026-12-01",
            "25:00",
            [],
        ),

        # 5. Las reservas deben ser una lista o tupla.
        (
            "C001",
            "2026-12-01",
            "10:00",
            {},
        ),

        # 6. Cada reserva debe ser un diccionario.
        (
            "C001",
            "2026-12-01",
            "10:00",
            [123],
        ),
    ],
    ids=[
        "cliente_vacio",
        "formato_fecha_invalido",
        "fecha_inexistente",
        "hora_invalida",
        "lista_reservas_invalida",
        "elemento_reserva_invalido",
    ],
)
def test_r3_rechaza_datos_invalidos(
    cliente,
    fecha,
    hora,
    reservas,
):
    # Dado: una solicitud con datos invalidos.

    # Cuando: se intenta validar la reservacion.

    # Entonces: R3 debe lanzar ValueError.
    with pytest.raises(ValueError):
        reglas.reserva_permitida(
            cliente,
            fecha,
            hora,
            reservas,
        )
