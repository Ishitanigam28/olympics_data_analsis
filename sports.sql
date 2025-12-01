CREATE DATABASE IF NOT EXISTS sports_db;
USE sports_db;

create table countries (
country_code char(10) primary key,
country_name VARCHAR(100) NOT NULL,
population BIGINT UNSIGNED,
gdp_per_capita DECIMAL(12,2) DEFAULT NULL
);

drop table countries;

create table events(
id int primary key,
sports varchar(100) not null,
discipline VARCHAR(150),
name VARCHAR(255) NOT NULL,
sex CHAR(1) CHECK (sex IN ('M','F','O')),
venues VARCHAR(255),
event_date DATE,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_events_sport ON events(sport);
CREATE INDEX idx_events_event_date ON events(event_date);

 CREATE TABLE athlete (
    athlete_id INT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    nationality CHAR(10) NOT NULL,     -- Must match countries.country_code
    sex VARCHAR(20),
    dob DATE,
    sport VARCHAR(50) NOT NULL,
    gold INT DEFAULT 0 CHECK (gold >= 0),
    silver INT DEFAULT 0 CHECK (silver >= 0),
    bronze INT DEFAULT 0 CHECK (bronze >= 0)
);

 
 drop table athlete;



CREATE INDEX idx_athlete_sport ON athlete(sport);
CREATE INDEX idx_athlete_name ON athlete(name);
CREATE INDEX idx_athlete_nationality ON athlete(nationality);

SHOW VARIABLES LIKE 'secure_file_priv';

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/athlete.csv'
ignore
INTO TABLE athlete
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/countries.csv'
ignore
INTO TABLE countries
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

LOAD DATA INFILE 'C:/ProgramData/MySQL/MySQL Server 8.0/Uploads/events.csv'
ignore
INTO TABLE events
FIELDS TERMINATED BY ','
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;

select * from athlete;
select * from countries;
select * from events;

-- Get athletes by nationality
SELECT name, sport 
FROM athlete
WHERE nationality = 'IND';

-- Sort athletes by number of gold medals
SELECT name, gold
FROM athlete
ORDER BY gold DESC;

-- Count athletes by sport
SELECT sport, COUNT(*) AS athlete_count
FROM athlete
GROUP BY sport;

-- Total medals earned by each athlete
SELECT 
    athlete_id,
    name,
    (gold + silver + bronze) AS total_medals
FROM athlete
ORDER BY total_medals DESC;

-- Countries ranked by GDP per capita
SELECT country_name, gdp_per_capita
FROM countries
ORDER BY gdp_per_capita DESC;

-- Average medals per sport
SELECT 
    sport,
    AVG(gold) AS avg_gold,
    AVG(silver) AS avg_silver,
    AVG(bronze) AS avg_bronze
FROM athlete
GROUP BY sport;

-- Athletes born after 2000
SELECT name, dob
FROM athlete
WHERE dob > '2000-01-01';

-- Athletes grouped by nationality
SELECT nationality, COUNT(*) AS athlete_count
FROM athlete
GROUP BY nationality
ORDER BY athlete_count DESC;

 SELECT sport, COUNT(*) AS total_players
FROM athlete
GROUP BY sport
ORDER BY total_players DESC;

SELECT 
    athlete_id,
    name,
    (gold + silver + bronze) AS total_medals,
    RANK() OVER (ORDER BY (gold + silver + bronze) DESC) AS medal_rank
FROM athlete;







