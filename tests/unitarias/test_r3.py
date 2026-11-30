
import pytest
from apartalo import reglas


@pytest.mark.unitaria
@pytest.mark.parametrize(
    "reservas_existentes,esperado",
    [
        # Sin citas previas: se permite reservar.
        ([], True),

        # Mismo cliente, misma fecha, diferente hora.
        # Debe rechazarse la segunda reservacion.
        (
            [
                {
                    "cliente": "C001",
                    "fecha": "2026-12-01",
                    "hora": "09:00",
                }
            ],
            False,
        ),

        # El cliente tiene una cita, pero otro dia.
        (
            [
                {
                    "cliente": "C001",
                    "fecha": "2026-12-02",
                    "hora": "10:00",
                }
            ],
            True,
        ),

        # Otro cliente tiene una cita el mismo dia.
        (
            [
                {
                    "cliente": "C002",
                    "fecha": "2026-12-01",
                    "hora": "11:00",
                }
            ],
            True,
        ),

        # El mismo cliente intenta reservar
        # exactamente el mismo horario.
        (
            [
                {
                    "cliente": "C001",
                    "fecha": "2026-12-01",
                    "hora": "10:00",
                }
            ],
            False,
        ),
    ],
    ids=[
        "sin_citas_previas",
        "mismo_cliente_mismo_dia",
        "mismo_cliente_otro_dia",
        "otro_cliente_mismo_dia",
        "mismo_cliente_misma_hora",
    ],
)
def test_r3_limite_por_cliente(
    reservas_existentes,
    esperado,
):
    # Dado: un cliente que solicita una nueva cita
    cliente = "C001"
    fecha = "2026-12-01"
    hora = "10:00"

    # Cuando: se comprueba la disponibilidad R3
    permitido = reglas.reserva_permitida(
        cliente,
        fecha,
        hora,
        reservas_existentes,
    )

    # Entonces: no se permiten dos citas
    # del mismo cliente en un mismo dia.
    assert permitido is esperado
