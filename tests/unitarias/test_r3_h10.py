
import pytest
from apartalo import reglas


@pytest.mark.unitaria
@pytest.mark.parametrize(
    "mismo_horario,otro_horario,otro_dia,esperado",
    [
        # Cero reservas: hay tres sillas libres.
        (0, 0, 0, True),

        # Una reserva: quedan dos sillas.
        (1, 0, 0, True),

        # Dos reservas: queda una silla.
        (2, 0, 0, True),

        # Tres reservas: ninguna silla libre.
        (3, 0, 0, False),

        # Cuatro reservas: tampoco se permite.
        (4, 0, 0, False),

        # Otras horas no ocupan este horario.
        (2, 2, 0, True),

        # Otras fechas no ocupan este horario.
        (2, 0, 2, True),

        # Otros dias y horas no bloquean la cita.
        (0, 3, 3, True),
    ],
    ids=[
        "cero_sillas_ocupadas",
        "una_silla_ocupada",
        "dos_sillas_ocupadas",
        "tres_sillas_ocupadas",
        "cuatro_sillas_ocupadas",
        "otras_horas_no_cuentan",
        "otras_fechas_no_cuentan",
        "otros_dias_y_horas_no_cuentan",
    ],
)
def test_r3_limite_tres_sillas(
    mismo_horario,
    otro_horario,
    otro_dia,
    esperado,
):
    # Dado: una barberia con tres sillas
    # y una lista de reservaciones existentes.
    reservas_existentes = []

    # Reservaciones del mismo dia y horario.
    for i in range(mismo_horario):
        reservas_existentes.append({
            "cliente": f"C1{i:02d}",
            "fecha": "2026-12-01",
            "hora": "10:00",
        })

    # Reservaciones de otra hora.
    for i in range(otro_horario):
        reservas_existentes.append({
            "cliente": f"C2{i:02d}",
            "fecha": "2026-12-01",
            "hora": "11:00",
        })

    # Reservaciones de otra fecha.
    for i in range(otro_dia):
        reservas_existentes.append({
            "cliente": f"C3{i:02d}",
            "fecha": "2026-12-02",
            "hora": "10:00",
        })

    # Cuando: otro cliente quiere reservar
    # el 1 de diciembre a las 10:00.
    permitido = reglas.reserva_permitida(
        "C999",
        "2026-12-01",
        "10:00",
        reservas_existentes,
    )

    # Entonces: la cuarta reserva del mismo
    # horario debe ser rechazada.
    assert permitido is esperado
