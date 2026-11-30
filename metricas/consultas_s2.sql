-- Evidencia 2 · Ejercicio 6, Parte A · Barbería Filo
-- Datos: tablero = fotografía del Sprint 1; tablero_s2 = exportación actual del Project.
-- Una historia se cuenta como entregada SOLO si está en estado "Liberación".
-- Los NULL en fechas significan falta de dato, no cero días.
-- Ejecutar: python metricas/cargar_tablero.py metricas/tablero.tsv metricas/tablero_s2.tsv --sql metricas/consultas_s2.sql

-- a) Puntos comprometidos y entregados por sprint, con UNION ALL.
SELECT 'Sprint 1' AS periodo,
       COUNT(CASE WHEN sprint = 'Sprint 1' AND puntos IS NOT NULL THEN 1 END) AS historias_con_puntos,
       COALESCE(SUM(CASE WHEN sprint = 'Sprint 1' THEN puntos ELSE 0 END), 0) AS comprometidos_sp,
       COALESCE(SUM(CASE WHEN sprint = 'Sprint 1' AND estado LIKE 'Liberaci%' THEN puntos ELSE 0 END), 0) AS entregados_sp
FROM tablero
UNION ALL
SELECT 'Sprint 2' AS periodo,
       COUNT(CASE WHEN sprint = 'Sprint 2' AND puntos IS NOT NULL THEN 1 END),
       COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' THEN puntos ELSE 0 END), 0),
       COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' AND estado LIKE 'Liberaci%' THEN puntos ELSE 0 END), 0)
FROM tablero_s2;

-- b) Velocidad del período de cada sprint y del período completo.
WITH resumen AS (
    SELECT 'Sprint 1' AS periodo,
           COALESCE(SUM(CASE WHEN sprint = 'Sprint 1' THEN puntos ELSE 0 END), 0) AS comprometidos,
           COALESCE(SUM(CASE WHEN sprint = 'Sprint 1' AND estado LIKE 'Liberaci%' THEN puntos ELSE 0 END), 0) AS entregados
    FROM tablero
    UNION ALL
    SELECT 'Sprint 2',
           COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' THEN puntos ELSE 0 END), 0),
           COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' AND estado LIKE 'Liberaci%' THEN puntos ELSE 0 END), 0)
    FROM tablero_s2
), periodos AS (
    SELECT periodo, comprometidos, entregados FROM resumen
    UNION ALL
    SELECT 'Periodo completo', SUM(comprometidos), SUM(entregados) FROM resumen
)
SELECT periodo, comprometidos AS comprometidos_sp,
       entregados AS entregados_sp,
       ROUND(100.0 * entregados / NULLIF(comprometidos, 0), 2) AS velocidad_periodo_pct
FROM periodos;

-- c) Tiempo de ciclo promedio por sprint (solo historias liberadas con fechas completas).
SELECT 'Sprint 1' AS periodo,
       COUNT(CASE WHEN sprint = 'Sprint 1' AND estado LIKE 'Liberaci%' AND puntos IS NOT NULL AND inicio IS NOT NULL AND terminado IS NOT NULL THEN 1 END) AS historias_con_fechas,
       ROUND(AVG(CASE WHEN sprint = 'Sprint 1' AND estado LIKE 'Liberaci%' AND puntos IS NOT NULL AND inicio IS NOT NULL AND terminado IS NOT NULL THEN julianday(terminado) - julianday(inicio) END), 2) AS ciclo_promedio_dias
FROM tablero
UNION ALL
SELECT 'Sprint 2',
       COUNT(CASE WHEN sprint = 'Sprint 2' AND estado LIKE 'Liberaci%' AND puntos IS NOT NULL AND inicio IS NOT NULL AND terminado IS NOT NULL THEN 1 END),
       ROUND(AVG(CASE WHEN sprint = 'Sprint 2' AND estado LIKE 'Liberaci%' AND puntos IS NOT NULL AND inicio IS NOT NULL AND terminado IS NOT NULL THEN julianday(terminado) - julianday(inicio) END), 2)
FROM tablero_s2;

-- d) Historias no liberadas en Sprint 1 que se trasladaron a Sprint 2.
SELECT a.titulo AS historia, a.estado AS estado_sprint1, b.estado AS estado_sprint2,
       COALESCE(b.puntos, a.puntos) AS puntos
FROM tablero AS a
INNER JOIN tablero_s2 AS b ON a.titulo = b.titulo
WHERE a.sprint = 'Sprint 1' AND b.sprint = 'Sprint 2'
  AND a.estado NOT LIKE 'Liberaci%'
ORDER BY a.titulo;

-- e) Backlog conocido no liberado; recuperar con aviso los ítems omitidos de la exportación S2.
-- H07A y H07B aparecen en tablero.tsv pero faltan en tablero_s2.tsv actual.
-- Este respaldo es provisional: debe exportarse después una vista S2 con TODOS los ítems.
WITH fotografia_completa AS (
    SELECT titulo, estado, prioridad, puntos, 0 AS recuperado_de_s1
    FROM tablero_s2
    UNION ALL
    SELECT a.titulo, a.estado, a.prioridad, a.puntos, 1 AS recuperado_de_s1
    FROM tablero AS a
    WHERE NOT EXISTS (SELECT 1 FROM tablero_s2 AS b WHERE b.titulo = a.titulo)
), pendientes AS (
    SELECT COALESCE(SUM(CASE WHEN estado NOT LIKE 'Liberaci%' OR estado IS NULL THEN puntos ELSE 0 END), 0) AS puntos_restantes,
           COUNT(CASE WHEN (estado NOT LIKE 'Liberaci%' OR estado IS NULL)
                           AND puntos IS NULL AND titulo LIKE 'H%' THEN 1 END) AS historias_sin_estimar,
           COALESCE(SUM(recuperado_de_s1), 0) AS items_omitidos_de_exportacion_s2
    FROM fotografia_completa
    WHERE COALESCE(prioridad, '') NOT LIKE 'Won%'
), velocidad AS (
    SELECT COALESCE(SUM(CASE WHEN sprint = 'Sprint 2' AND estado LIKE 'Liberaci%' THEN puntos ELSE 0 END), 0) AS puntos_entregados_s2
    FROM tablero_s2
)
SELECT pendientes.puntos_restantes AS backlog_pendiente_sp,
       pendientes.historias_sin_estimar,
       pendientes.items_omitidos_de_exportacion_s2,
       velocidad.puntos_entregados_s2 AS velocidad_sprint2_sp,
       CASE WHEN velocidad.puntos_entregados_s2 > 0
            THEN CAST(pendientes.puntos_restantes / velocidad.puntos_entregados_s2 AS INTEGER)
                 + CASE WHEN pendientes.puntos_restantes % velocidad.puntos_entregados_s2 > 0 THEN 1 ELSE 0 END
            ELSE NULL END AS sprints_minimos_teoricos,
       CASE WHEN velocidad.puntos_entregados_s2 = 0 THEN 'No calculable: Sprint 2 sin puntos liberados'
            WHEN pendientes.historias_sin_estimar > 0 THEN 'Minimo provisional: hay historias sin estimar'
            ELSE 'Minimo aritmetico, no simulacion por historia' END AS observacion
FROM pendientes CROSS JOIN velocidad;
