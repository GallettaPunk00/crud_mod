-- Crear la base de datos
CREATE DATABASE IF NOT EXISTS usuarios_db;
USE usuarios_db;

-- Crear la tabla de usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Insertar datos de ejemplo (opcional)
INSERT INTO usuarios (nombre, apellido, email) VALUES
('Ricky', 'Martin', 'ricky@codingdojo.com'),
('Enrique', 'Iglesias', 'enrique@codingdojo.com'),
('Celia', 'Cruz', 'celia@codingdojo.com'),
('Ricardo', 'Montaner', 'ricardo@codingdojo.com');
