-- Safe initial schema for the live matches table used by src/main.py.
CREATE DATABASE IF NOT EXISTS crickbuzz;
USE crickbuzz;

CREATE TABLE IF NOT EXISTS matches (
    match_id BIGINT NOT NULL PRIMARY KEY,
    team1 VARCHAR(100),
    team2 VARCHAR(100),
    status TEXT,
    match_date DATETIME,
    venue VARCHAR(150),
    city VARCHAR(100),
    winner VARCHAR(100),
    team1_score INT,
    team2_score INT
);
