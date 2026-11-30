def calcular_total(servicio: str, visitas_mes: int = 0) -> int:
    if servicio not in ("corte", "barba", "ambos"):
        raise ValueError("Servicio no válido")

    if (
        not isinstance(visitas_mes, int)
        or isinstance(visitas_mes, bool)
        or visitas_mes < 0
    ):
        raise ValueError("Las visitas deben ser un entero no negativo")

    if servicio == "ambos":
        precio = round((180 + 120) * 0.85)
    elif servicio == "corte":
        precio = 180
    else:
        precio = 120

    if visitas_mes >= 5:
        return precio - 20

    return precio

# función cargo cancelación

def cargo_cancelacion(
    total: float,
    horas_anticipacion: float | None = None,
    inasistencia: bool = False,
) -> float:
    if (
        not isinstance(total, (int, float))
        or isinstance(total, bool)
        or total < 0
    ):
        raise ValueError("El total debe ser un número no negativo")

    if inasistencia:
        return total

    if (
        not isinstance(horas_anticipacion, (int, float))
        or isinstance(horas_anticipacion, bool)
        or horas_anticipacion < 0
    ):
        raise ValueError("Las horas deben ser un número no negativo")

    if horas_anticipacion >= 24:
        return 0

    if horas_anticipacion >= 2:
        return total * 0.30

    return total

# ---------------------------Segunda parte---------------------------
# función reserva permitida

def reserva_permitida(cliente, fecha, hora, reservas_existentes):
    """
    R3 - Validar si una nueva reservacion se permite.

    H09: maximo una cita por cliente en la misma fecha.
    H10: maximo tres citas en la misma fecha y hora.

    Devuelve True si cumple ambas restricciones.
    Devuelve False si incumple alguna.
    Lanza ValueError si los datos son invalidos.
    """
    import re
    from datetime import date

    def validar_datos(cliente_id, fecha_cita, hora_cita):
        if not isinstance(cliente_id, str) or not cliente_id.strip():
            raise ValueError(
                "El cliente debe tener un identificador valido"
            )

        if (
            not isinstance(fecha_cita, str)
            or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha_cita)
        ):
            raise ValueError(
                "La fecha debe tener formato AAAA-MM-DD"
            )

        try:
            date.fromisoformat(fecha_cita)
        except ValueError as error:
            raise ValueError("La fecha no existe") from error

        if (
            not isinstance(hora_cita, str)
            or not re.fullmatch(
                r"(?:[01]\d|2[0-3]):[0-5]\d",
                hora_cita,
            )
        ):
            raise ValueError(
                "La hora debe tener formato HH:MM"
            )

    # Validar la nueva reservacion.
    validar_datos(cliente, fecha, hora)

    if not isinstance(reservas_existentes, (list, tuple)):
        raise ValueError(
            "Las reservas existentes deben ser una lista"
        )

    reservas_mismo_horario = 0
    cliente_ya_reservo = False

    for reserva in reservas_existentes:
        if not isinstance(reserva, dict):
            raise ValueError(
                "Cada reserva debe ser un diccionario"
            )

        validar_datos(
            reserva.get("cliente"),
            reserva.get("fecha"),
            reserva.get("hora"),
        )

        # H09: detectar si el cliente ya tiene
        # una reservacion en esa fecha.
        if (
            reserva["cliente"] == cliente
            and reserva["fecha"] == fecha
        ):
            cliente_ya_reservo = True

        # H10: contar citas que ocupan una silla
        # en la fecha y hora solicitadas.
        if (
            reserva["fecha"] == fecha
            and reserva["hora"] == hora
        ):
            reservas_mismo_horario += 1

    # H09: una cita por cliente al dia.
    if cliente_ya_reservo:
        return False

    # H10: no permitir una cuarta cita
    # en el mismo horario.
    if reservas_mismo_horario >= 3:
        return False

    return True


    def validar_datos(cliente_id, fecha_cita, hora_cita):
        if not isinstance(cliente_id, str) or not cliente_id.strip():
            raise ValueError("El cliente debe tener un identificador valido")

        if (
            not isinstance(fecha_cita, str)
            or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fecha_cita)
        ):
            raise ValueError("La fecha debe tener formato AAAA-MM-DD")

        try:
            date.fromisoformat(fecha_cita)
        except ValueError as error:
            raise ValueError("La fecha no existe") from error

        if (
            not isinstance(hora_cita, str)
            or not re.fullmatch(
                r"(?:[01]\d|2[0-3]):[0-5]\d",
                hora_cita,
            )
        ):
            raise ValueError("La hora debe tener formato HH:MM")

    # Validar la solicitud nueva.
    validar_datos(cliente, fecha, hora)

    # Validar la lista de reservaciones.
    if not isinstance(reservas_existentes, (list, tuple)):
        raise ValueError("Las reservas existentes deben ser una lista")

    for reserva in reservas_existentes:
        if not isinstance(reserva, dict):
            raise ValueError("Cada reserva debe ser un diccionario")

        validar_datos(
            reserva.get("cliente"),
            reserva.get("fecha"),
            reserva.get("hora"),
        )

        # H09: un mismo cliente no puede reservar
        # dos veces en la misma fecha.
        if (
            reserva["cliente"] == cliente
            and reserva["fecha"] == fecha
        ):
            return False

    return True
