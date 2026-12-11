PRAGMA integrity_check;

DROP VIEW IF EXISTS sp_resumen_metricas_ciclista;
CREATE VIEW sp_resumen_metricas_ciclista AS
SELECT 
    u.id AS usuario_id,
    u.username AS ciclista,
    u.email AS correo,
    u.rol AS rol_sistema,
    COUNT(r.id) AS total_recorridos,
    ROUND(COALESCE(SUM(r.distancia_km), 0), 2) AS distancia_total_km,
    COALESCE(SUM(r.duracion_min), 0) AS tiempo_total_min,
    ROUND(COALESCE(AVG(r.cadencia_promedio), 0), 1) AS cadencia_media_rpm
FROM usuarios_usuario u
LEFT JOIN usuarios_recorrido r ON u.id = r.usuario_id
GROUP BY u.id, u.username, u.email, u.rol;

DROP VIEW IF EXISTS sp_auditoria_gobernanza_mapa;
CREATE VIEW sp_auditoria_gobernanza_mapa AS
SELECT 'RutaOficial' AS entidad, estado, COUNT(*) AS cantidad_registros
FROM usuarios_rutaoficial GROUP BY estado
UNION ALL
SELECT 'PuntoRiesgo' AS entidad, estado, COUNT(*) AS cantidad_registros
FROM usuarios_puntoriesgo GROUP BY estado;

BEGIN TRANSACTION;
UPDATE usuarios_recorrido SET distancia_km = 0.01 WHERE distancia_km IS NULL OR distancia_km <= 0;
UPDATE usuarios_recorrido SET duracion_min = 1 WHERE duracion_min IS NULL OR duracion_min <= 0;
UPDATE usuarios_recorrido SET estado_sincronizacion = 'sincronizado' WHERE estado_sincronizacion IS NULL OR estado_sincronizacion = '';
COMMIT;

BEGIN TRANSACTION;
DELETE FROM usuarios_puntoriesgo WHERE estado = 'rechazado';
COMMIT;

VACUUM;
