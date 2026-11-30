-- Cole na aba SQL do phpMyAdmin (Vertrigo) para criar o banco e a tabela.
CREATE DATABASE IF NOT EXISTS ed2;
USE ed2;

CREATE TABLE IF NOT EXISTS numeros (
    id INT AUTO_INCREMENT PRIMARY KEY,
    valor INT NOT NULL
);
