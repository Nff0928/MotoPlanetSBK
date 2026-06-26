-- ════════════════════════════════════════════════════════════
-- Datos de ejemplo (seed) para MotoPlanetSBK
-- Ejecutar después de 01_schema.sql
-- ════════════════════════════════════════════════════════════

insert into servicios (nombre, descripcion, precio_desde, categoria, imagen_url) values
('Cambio de aceite y filtro', 'Cambio de aceite sintético y filtro con revisión de niveles incluida.', 80000, 'mantenimiento', '/static/img/motoplanetsbk/post-2.jpg'),
('Revisión general de frenos', 'Cambio de pastillas, purgado de líquido y ajuste de discos.', 120000, 'mantenimiento', '/static/img/motoplanetsbk/post-3.jpg'),
('Sincronización de motor', 'Diagnóstico y puesta a punto de motor para óptimo rendimiento.', 150000, 'mantenimiento', '/static/img/motoplanetsbk/post-4.jpg'),
('Pintura y gráficas personalizadas', 'Diseño y aplicación de gráficas o pintura completa a la medida.', 600000, 'personalizacion', '/static/img/motoplanetsbk/post-5.jpg'),
('Instalación de escape deportivo', 'Montaje de escape de alto flujo con mapeo de inyección incluido.', 450000, 'personalizacion', '/static/img/motoplanetsbk/post-6.jpg'),
('Ajuste de suspensión deportiva', 'Calibración de suspensión delantera y trasera para uso urbano o pista.', 280000, 'personalizacion', '/static/img/motoplanetsbk/post-7.jpg');

insert into repuestos (nombre, descripcion, precio, stock, marca, imagen_url) values
('Kit de pastillas de freno', 'Pastillas delanteras y traseras de cerámica, alto rendimiento.', 95000, 25, 'Brembo', '/static/img/motoplanetsbk/post-1.jpg'),
('Cadena de transmisión 520', 'Cadena reforzada 520 de 120 eslabones para uso intensivo.', 180000, 14, 'DID', '/static/img/motoplanetsbk/post-2.jpg'),
('Filtro de aire deportivo', 'Filtro de alto flujo lavable y reutilizable.', 65000, 30, 'K&N', '/static/img/motoplanetsbk/post-3.jpg'),
('Batería de gel 12V', 'Batería libre de mantenimiento, 12V 9Ah.', 140000, 18, 'Yuasa', '/static/img/motoplanetsbk/post-4.jpg'),
('Llantas deportivas (par)', 'Juego de llantas radiales para uso mixto ciudad/carretera.', 520000, 8, 'Michelin', '/static/img/motoplanetsbk/post-5.jpg');

insert into contactos (nombre, email, telefono, mensaje, servicio_interes) values
('Juan Pérez', 'juan.perez@example.com', '3001234567', 'Quiero cotizar un cambio de aceite para mi moto.', 'mantenimiento'),
('María Gómez', 'maria.gomez@example.com', '3017654321', 'Busco repuestos para una Yamaha FZ 2020.', 'repuestos'),
('Carlos Ramírez', 'carlos.ramirez@example.com', '3029876543', 'Me interesa personalizar la pintura de mi moto.', 'personalizacion'),
('Laura Torres', 'laura.torres@example.com', '3034567890', 'Quiero información sobre motos disponibles para venta.', 'venta'),
('Andrés Salazar', 'andres.salazar@example.com', '3045678901', 'Necesito instalar un escape deportivo, ¿tienen disponibilidad?', 'personalizacion');
