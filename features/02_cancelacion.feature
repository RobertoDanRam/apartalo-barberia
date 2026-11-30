
# language: es

Característica: Calcular cargos por cancelación en Barbería Filo
  Como Administrador de Barbería Filo
  quiero calcular cargos aplicando la nueva política de cancelaciones
  para incentivar que los clientes avisen con anticipación.

  # H16 (#23): Cambio solicitado por Don Rogelio.
  # Entre 2 y menos de 24 horas, la penalización pasa del 50 % al 30 %.
  # Las demás condiciones de R2 permanecen iguales.

  Esquema del escenario: Calcular el cargo de una cancelación
    Dado que existe una reserva con total de <total> pesos
    Y faltan <horas> horas para la cita
    Cuando se calcula el cargo por cancelación
    Entonces el cargo debe ser de <cargo> pesos

    Ejemplos:
      | total | horas | cargo |
      | 200   | 48    | 0     |
      | 200   | 24    | 0     |
      | 200   | 23.99 | 60    |
      | 200   | 23    | 60    |
      | 200   | 2.01  | 60    |
      | 200   | 2     | 60    |
      | 200   | 1.99  | 200   |
      | 200   | 1     | 200   |
      | 200   | 0     | 200   |

  Escenario: Calcular el cargo por inasistencia
    Dado que existe una reserva con total de 200 pesos
    Y el cliente no se presentó a la cita
    Cuando se calcula el cargo por inasistencia
    Entonces el cargo debe ser de 200 pesos
