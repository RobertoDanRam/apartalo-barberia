
# language: es

Característica: R3 - Restricciones de reservaciones en Barbería Filo
  Como administrador de Barbería Filo
  Quiero validar las reservas por cliente y por horario
  Para evitar citas duplicadas y respetar las tres sillas disponibles

  # Decisión del PO:
  # Un mismo día significa la misma fecha de calendario,
  # independientemente del horario.
  # Cada horario dispone de tres sillas.
  # El texto NINGUNA indica que no hay una reserva previa.

  Esquema del escenario: H09 - Una cita por cliente al día
    Dado que el cliente "C001" solicita una cita para "2026-12-01" a las "10:00"
    Y el historial tiene el cliente "<cliente_previo>" en la fecha "<fecha_previa>" y hora "<hora_previa>"
    Cuando se valida la solicitud mediante R3
    Entonces el resultado debe ser "<permitida>"

    Ejemplos:
      | cliente_previo | fecha_previa | hora_previa | permitida |
      | NINGUNA        | NINGUNA      | NINGUNA     | True      |
      | C001           | 2026-12-01   | 09:00       | False     |
      | C001           | 2026-12-02   | 10:00       | True      |
      | C002           | 2026-12-01   | 11:00       | True      |
      | C001           | 2026-12-01   | 10:00       | False     |

  Esquema del escenario: H10 - Máximo tres citas por horario
    Dado que existen "<mismo_horario>" citas el "2026-12-01" a las "10:00"
    Y existen "<otro_horario>" citas a las "11:00" del mismo día
    Y existen "<otro_dia>" citas a las "10:00" del día siguiente
    Cuando un cliente nuevo solicita reservar el "2026-12-01" a las "10:00"
    Entonces el resultado debe ser "<permitida>"

    Ejemplos:
      | mismo_horario | otro_horario | otro_dia | permitida |
      | 0             | 0            | 0        | True      |
      | 1             | 0            | 0        | True      |
      | 2             | 0            | 0        | True      |
      | 3             | 0            | 0        | False     |
      | 4             | 0            | 0        | False     |
      | 2             | 2            | 0        | True      |
      | 2             | 0            | 2        | True      |
      | 0             | 3            | 3        | True      |
