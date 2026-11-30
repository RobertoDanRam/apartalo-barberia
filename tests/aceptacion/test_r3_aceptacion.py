
import pytest
from apartalo import reglas


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "reserva_previa,esperado",
    [
        (None, True),
        (
            {
                "cliente": "C001",
                "fecha": "2026-12-01",
                "hora": "09:00",
            },
            False,
        ),
        (
            {
                "cliente": "C001",
                "fecha": "2026-12-02",
                "hora": "10:00",
            },
            True,
        ),
        (
            {
                "cliente": "C002",
                "fecha": "2026-12-01",
                "hora": "11:00",
            },
            True,
        ),
        (
            {
                "cliente": "C001",
                "fecha": "2026-12-01",
                "hora": "10:00",
            },
            False,
        ),
    ],
    ids=[
        "h09_sin_reserva_previa",
        "h09_mismo_cliente_mismo_dia",
        "h09_mismo_cliente_otro_dia",
        "h09_otro_cliente",
        "h09_mismo_cliente_misma_hora",
    ],
)
def test_aceptacion_r3_por_cliente(reserva_previa, esperado):
    # Dado: un cliente que quiere reservar
    # el 1 de diciembre a las 10:00.
    cliente = "C001"
    fecha = "2026-12-01"
    hora = "10:00"

    reservas = (
        [] if reserva_previa is None else [reserva_previa]
    )

    # Cuando: se comprueba la restriccion H09.
    resultado = reglas.reserva_permitida(
        cliente, fecha, hora, reservas
    )

    # Entonces: solo se permite una cita
    # por cliente en la misma fecha.
    assert resultado is esperado


@pytest.mark.aceptacion
@pytest.mark.parametrize(
    "mismo_horario,otro_horario,otro_dia,esperado",
    [
        (0, 0, 0, True),
        (1, 0, 0, True),
        (2, 0, 0, True),
        (3, 0, 0, False),
        (4, 0, 0, False),
        (2, 2, 0, True),
        (2, 0, 2, True),
        (0, 3, 3, True),
    ],
    ids=[
        "h10_cero_ocupadas",
        "h10_una_ocupada",
        "h10_dos_ocupadas",
        "h10_tres_ocupadas",
        "h10_cuatro_ocupadas",
        "h10_otras_horas",
        "h10_otras_fechas",
        "h10_otras_horas_y_fechas",
    ],
)
def test_aceptacion_r3_tres_sillas(
    mismo_horario,
    otro_horario,
    otro_dia,
    esperado,
):
    # Dado: una barberia con tres sillas
    # y una agenda de reservas existentes.
    reservas = []

    for i in range(mismo_horario):
        reservas.append({
            "cliente": f"C1{i:02d}",
            "fecha": "2026-12-01",
            "hora": "10:00",
        })

    for i in range(otro_horario):
        reservas.append({
            "cliente": f"C2{i:02d}",
            "fecha": "2026-12-01",
            "hora": "11:00",
        })

    for i in range(otro_dia):
        reservas.append({
            "cliente": f"C3{i:02d}",
            "fecha": "2026-12-02",
            "hora": "10:00",
        })

    # Cuando: un cliente nuevo solicita
    # el horario del 1 de diciembre a las 10:00.
    resultado = reglas.reserva_permitida(
        "C999",
        "2026-12-01",
        "10:00",
        reservas,
    )

    # Entonces: se permite reservar solamente
    # si quedan sillas disponibles.
    assert resultado is esperado
