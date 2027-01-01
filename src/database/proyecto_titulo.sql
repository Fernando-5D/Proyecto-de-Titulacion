/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

CREATE DATABASE IF NOT EXISTS `proyecto_titulo` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_spanish_ci */;
USE `proyecto_titulo`;

CREATE TABLE IF NOT EXISTS `categorias` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nombre` varchar(50) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

INSERT INTO `categorias` (`id`, `nombre`) VALUES
	(1, 'burritos'),
	(2, 'hamburguesas'),
	(3, 'snacks'),
	(4, 'bebidas');

CREATE TABLE IF NOT EXISTS `pedidos` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `email_usuario` varchar(255) NOT NULL,
  `fecha` datetime NOT NULL DEFAULT current_timestamp(),
  `pedido` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin NOT NULL CHECK (json_valid(`pedido`)),
  `estado` enum('en espera','preparando','listo para recoger','entregado','cancelado') NOT NULL DEFAULT 'en espera',
  PRIMARY KEY (`id`),
  KEY `FK_pedidos_usuarios` (`email_usuario`),
  CONSTRAINT `FK_pedidos_usuarios` FOREIGN KEY (`email_usuario`) REFERENCES `usuarios` (`email`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;


CREATE TABLE IF NOT EXISTS `productos` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nombre` varchar(100) NOT NULL,
  `imagen` varchar(50) NOT NULL,
  `descripcion` varchar(255) DEFAULT NULL,
  `precio` decimal(5,2) NOT NULL,
  `categoria` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `nombre` (`nombre`),
  UNIQUE KEY `imagen` (`imagen`),
  KEY `FK_productos_categorias` (`categoria`),
  CONSTRAINT `FK_productos_categorias` FOREIGN KEY (`categoria`) REFERENCES `categorias` (`id`) ON DELETE NO ACTION ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=21 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

INSERT INTO `productos` (`id`, `nombre`, `imagen`, `descripcion`, `precio`, `categoria`) VALUES
	(1, 'burrito de frijoles', 'burrito_frijoles.png', 'contiene queso.', 49.99, 1),
	(2, 'burrito de rajas', 'burrito_rajas.png', 'contiene queso.', 69.99, 1),
	(3, 'burrito de picadillo', 'burrito_picadillo.png', 'contiene carne molida de res, papa, tomate, cebolla y ajo.', 59.99, 1),
	(4, 'burrito de deshebrada', 'burrito_deshebrada.png', 'contiene tomate, cebolla y ajo.', 59.99, 1),
	(5, 'burrito de winnie', 'burrito_winnie.png', 'contiene chorizo y pimienta.', 69.99, 1),
	(6, 'hamburguesa clasica', 'hamburguesa_clasica.png', 'contiene carne, cebolla, tomate y lechuga.', 69.99, 2),
	(7, 'hamburguesa de pollo', 'hamburguesa_pollo.png', 'contiene lechuga.', 59.99, 2),
	(8, 'hamburguesa vegetariana', 'hamburguesa_vegetariana.png', 'contiene aguacate, carne vegetariana, tomate y lechuga.', 69.99, 2),
	(9, 'sabritas', 'sabritas.png', '', 18.00, 3),
	(10, 'crujitos', 'crujitos.png', '', 20.00, 3),
	(11, 'cheetos flaming', 'flamingHot.png', '', 22.00, 3),
	(12, 'prispas', 'prispas.png', '', 20.00, 3),
	(13, 'fritos', 'fritos.png', '', 18.00, 3),
	(14, 'doritos dinamita', 'dinamita.png', '', 22.00, 3),
	(15, 'coca Cola', 'coca_cola.png', '', 25.00, 4),
	(16, 'sprite', 'sprite.png', '', 25.00, 4),
	(17, 'jarritos', 'jarritos.png', '', 25.00, 4),
	(18, 'fuze tea', 'fuzetea.webp', '', 25.00, 4);

CREATE TABLE IF NOT EXISTS `usuarios` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nombres` varchar(255) NOT NULL,
  `apellidos` varchar(255) NOT NULL,
  `email` varchar(255) NOT NULL,
  `passw` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_spanish_ci;

INSERT INTO `usuarios` (`id`, `nombres`, `apellidos`, `email`, `passw`) VALUES
	(1, 'admin', 'admin', 'admin@mail.com', '$2b$12$q0cCIhgdr4Lr1GTCAXGAs.AgbgIiBxzAGeCdugHnj6GXnWj.aN4Oi');

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
