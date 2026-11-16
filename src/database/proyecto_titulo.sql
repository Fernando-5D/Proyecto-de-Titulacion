-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versión del servidor:         10.4.32-MariaDB - mariadb.org binary distribution
-- SO del servidor:              Win64
-- HeidiSQL Versión:             12.13.0.7147
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Volcando estructura de base de datos para proyecto_titulo
CREATE DATABASE IF NOT EXISTS `proyecto_titulo` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci */;
USE `proyecto_titulo`;

-- Volcando estructura para tabla proyecto_titulo.pedidos
CREATE TABLE IF NOT EXISTS `pedidos` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `email_usuario` varchar(255) NOT NULL,
  `fecha` datetime NOT NULL DEFAULT current_timestamp(),
  `pedido` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`pedido`)),
  `estado` enum('Cancelado','En espera','Preparando','Terminado','Entregado') NOT NULL DEFAULT 'En espera',
  PRIMARY KEY (`id`),
  KEY `FK_pedidos_usuarios` (`email_usuario`),
  CONSTRAINT `FK_pedidos_usuarios` FOREIGN KEY (`email_usuario`) REFERENCES `usuarios` (`email`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- Volcando datos para la tabla proyecto_titulo.pedidos: ~0 rows (aproximadamente)

-- Volcando estructura para tabla proyecto_titulo.productos
CREATE TABLE IF NOT EXISTS `productos` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `imagen` varchar(50) NOT NULL,
  `precio` decimal(5,2) NOT NULL,
  `categoria` enum('Burritos','Hamburguesas','Snacks','Bebidas') DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `nombre` (`nombre`),
  UNIQUE KEY `imagen` (`imagen`)
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- Volcando datos para la tabla proyecto_titulo.productos: ~20 rows (aproximadamente)
REPLACE INTO `productos` (`id`, `nombre`, `imagen`, `precio`, `categoria`) VALUES
	(1, 'Burrito de Frijoles con Queso', 'burrito_frijolesCqueso.png', 49.99, 'Burritos'),
	(2, 'Burrito de Rajas con Queso', 'burrito_rajasCqueso.png', 69.99, 'Burritos'),
	(3, 'Burrito de Picadillo', 'burrito_picadillo.png', 59.99, 'Burritos'),
	(4, 'Burrito de Deshebrada', 'burrito_deshebrada.png', 59.99, 'Burritos'),
	(5, 'Burrito de Winnie', 'burrito_winnie.png', 69.99, 'Burritos'),
	(6, 'Hamburguesa Clasica', 'hamburguesa_clasica.png', 69.99, 'Hamburguesas'),
	(7, 'Hamburguesa de Pollo', 'hamburguesa_pollo.png', 59.99, 'Hamburguesas'),
	(8, 'Hamburguesa Vegetariana', 'hamburguesa_vegetariana.png', 69.99, 'Hamburguesas'),
	(9, 'Sabritas', 'sabritas.png', 18.00, 'Snacks'),
	(10, 'Crujitos', 'crujitos.png', 20.00, 'Snacks'),
	(11, 'Cheetos Flaming', 'flamingHot.png', 22.00, 'Snacks'),
	(12, 'Prispas', 'prispas.png', 20.00, 'Snacks'),
	(13, 'Fritos', 'fritos.png', 18.00, 'Snacks'),
	(14, 'Doritos Dinamita', 'dinamita.png', 22.00, 'Snacks'),
	(15, 'Agua Ciel', 'agua.png', 20.00, 'Bebidas'),
	(16, 'Manzanita Sol', 'manzanita_sol.png', 22.00, 'Bebidas'),
	(17, 'Coca Cola', 'coca_cola.png', 25.00, 'Bebidas'),
	(18, 'Pepsi', 'pepsi.png', 25.00, 'Bebidas'),
	(19, 'Sprite', 'sprite.png', 25.00, 'Bebidas'),
	(20, 'Jarritos', 'jarritos.png', 25.00, 'Bebidas');

-- Volcando estructura para tabla proyecto_titulo.usuarios
CREATE TABLE IF NOT EXISTS `usuarios` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nombres` varchar(255) NOT NULL,
  `apellidos` varchar(255) DEFAULT NULL,
  `email` varchar(255) NOT NULL,
  `passw` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

-- Volcando datos para la tabla proyecto_titulo.usuarios: ~0 rows (aproximadamente)
REPLACE INTO `usuarios` (`id`, `nombres`, `apellidos`, `email`, `passw`) VALUES
	(1, 'Admin', '', 'admin@mail.com', '$2b$12$q0cCIhgdr4Lr1GTCAXGAs.AgbgIiBxzAGeCdugHnj6GXnWj.aN4Oi');

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
