-- ════════════════════════════════════════════════════════════
-- Servicios informativos y agendables de MotoPlanetSBK
-- Ejecutar después de 03_roles_citas.sql
-- Reemplaza los servicios de ejemplo de 02_seed.sql por contenido real
-- ════════════════════════════════════════════════════════════

delete from servicios where categoria in ('mantenimiento', 'personalizacion');

insert into servicios (nombre, slug, descripcion, precio_desde, duracion_minutos, categoria, imagen_url) values
(
  'Cambio de aceite y filtro',
  'cambio-de-aceite',
  'Cambiamos el aceite de motor por uno sintético de alto rendimiento y reemplazamos el filtro. Incluye revisión de niveles de líquidos, presión de llantas y estado general de la moto. Ideal cada 3.000 km o según lo recomendado por el fabricante.',
  80000, 45, 'mantenimiento', '/static/img/motoplanetsbk/post-2.jpg'
),
(
  'Revisión y cambio de frenos',
  'revision-de-frenos',
  'Inspección completa del sistema de frenos: pastillas, discos, líquido y purgado de aire. Cambiamos las piezas desgastadas y dejamos tu frenada firme y segura, fundamental para tu seguridad en cada ruta.',
  120000, 60, 'mantenimiento', '/static/img/motoplanetsbk/post-3.jpg'
),
(
  'Sincronización y diagnóstico de motor',
  'sincronizacion-de-motor',
  'Diagnóstico computarizado y puesta a punto del motor: bujías, carburación o inyección, válvulas y filtro de aire. Recuperamos el rendimiento y la suavidad de tu moto, y detectamos fallas antes de que se conviertan en un problema mayor.',
  150000, 90, 'mantenimiento', '/static/img/motoplanetsbk/post-4.jpg'
),
(
  'Cambio de llantas y balanceo',
  'cambio-de-llantas',
  'Montaje de llantas nuevas (las que elijas) con balanceo incluido para una rodada estable y segura. Te asesoramos sobre la mejor llanta según tu estilo de manejo: ciudad, carretera o uso deportivo.',
  220000, 50, 'mantenimiento', '/static/img/motoplanetsbk/post-5.jpg'
),
(
  'Personalización estética: pintura y gráficas',
  'personalizacion-estetica',
  'Diseñamos y aplicamos pintura completa o gráficas personalizadas según tu estilo. Trabajamos con acabados de alta calidad y materiales resistentes para que tu moto luzca única en cada salida.',
  600000, 240, 'personalizacion', '/static/img/motoplanetsbk/post-6.jpg'
),
(
  'Instalación de accesorios y escape deportivo',
  'instalacion-accesorios',
  'Montaje profesional de escapes deportivos, parrillas, luces LED, protecciones y demás accesorios. Incluye mapeo de inyección cuando el accesorio lo requiere, para que el cambio no afecte el desempeño del motor.',
  450000, 90, 'personalizacion', '/static/img/motoplanetsbk/post-7.jpg'
);
