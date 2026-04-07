CREATE DATABASE cyber_sentinel;
USE cyber_sentinel;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(50)
);

INSERT INTO users VALUES (1, 'admin', 'admin123');

CREATE TABLE alerts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    alert_type VARCHAR(50),
    severity VARCHAR(10),
    risk_score INT,
    source VARCHAR(50),
    description TEXT
);