
CREATE DATABASE IF NOT EXISTS placement_predictor;

USE placement_predictor;

CREATE TABLE IF NOT EXISTS students (

    id INT AUTO_INCREMENT PRIMARY KEY,

    name VARCHAR(100) NOT NULL,

    email VARCHAR(150) NOT NULL,

    technical_score DECIMAL(5,2),

    aptitude_score DECIMAL(5,2),

    academic_score DECIMAL(5,2),

    interview_score DECIMAL(5,2),

    skills TEXT,

    readiness_score DECIMAL(5,2),

    category VARCHAR(40),

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
