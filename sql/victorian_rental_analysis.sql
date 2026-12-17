CREATE DATABASE IF NOT EXISTS victorian_rental_analysis;

USE victorian_rental_analysis;

CREATE TABLE IF NOT EXISTS rental_market (
    region VARCHAR(100) NOT NULL,
    lga VARCHAR(100) NOT NULL,
    quarter_date DATE NOT NULL,
    year SMALLINT NOT NULL,
    quarter_number TINYINT NOT NULL,
    dwelling_type VARCHAR(50) NOT NULL,
    letting_count INT NULL,
    median_rent DECIMAL(10,2) NULL,

    PRIMARY KEY (lga, quarter_date, dwelling_type)
);

CREATE TABLE IF NOT EXISTS rental_affordability (
    lga VARCHAR(100) NOT NULL,
    quarter_date DATE NOT NULL,
    year SMALLINT NOT NULL,
    quarter_number TINYINT NOT NULL,
    bedroom_group VARCHAR(50) NOT NULL,
    affordable_count INT NOT NULL,
    affordable_percent DECIMAL(8,5) NOT NULL,

    PRIMARY KEY (lga, quarter_date, bedroom_group)
);

CREATE TABLE IF NOT EXISTS population (
    lga_code VARCHAR(10) NOT NULL,
    lga VARCHAR(100) NOT NULL,
    lga_source VARCHAR(100) NOT NULL,
    year SMALLINT NOT NULL,
    population INT NOT NULL,
    population_change INT NULL,
    population_growth_pct DECIMAL(10,6) NULL,
    population_density DECIMAL(12,2) NULL,

    PRIMARY KEY (lga, year)
);

CREATE TABLE IF NOT EXISTS rental_pressure (
    lga VARCHAR(100) NOT NULL,
    region VARCHAR(100) NOT NULL,

    rent_2020 DECIMAL(10,2),
    rent_2025 DECIMAL(10,2),
    rent_growth_2020_2025_pct DECIMAL(10,4),

    population_2020 INT,
    population_2025 INT,
    population_growth_2020_2025_pct DECIMAL(10,4),

    affordable_percent_2020 DECIMAL(8,5),
    affordable_percent_2025 DECIMAL(8,5),
    affordability_change_pp DECIMAL(10,4),

    rental_pressure_score DECIMAL(10,4),
    pressure_rank INT,
    pressure_band VARCHAR(30),

    PRIMARY KEY (lga)
);

SHOW TABLES;

SELECT COUNT(*) FROM rental_market;
SELECT COUNT(*) FROM rental_affordability;
SELECT COUNT(*) FROM population;
SELECT COUNT(*) FROM rental_pressure;

DESCRIBE rental_market;
DESCRIBE rental_affordability;
DESCRIBE population;
DESCRIBE rental_pressure;

SET GLOBAL local_infile = 1;
SHOW VARIABLES LIKE 'local_infile';

-- =========================================================
-- 1. RENTAL MARKET
-- Expected rows: 60,277
-- =========================================================

LOAD DATA LOCAL INFILE
'C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/rental_market_clean.csv'
INTO TABLE rental_market
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS
(
    region,
    lga,
    @quarter_date,
    year,
    quarter_number,
    dwelling_type,
    @letting_count,
    @median_rent
)
SET
    quarter_date = STR_TO_DATE(@quarter_date, '%Y-%m-%d'),
    letting_count = NULLIF(TRIM(@letting_count), ''),
    median_rent = NULLIF(TRIM(@median_rent), '');


-- =========================================================
-- 2. RENTAL AFFORDABILITY
-- Expected rows: 41,870
-- =========================================================

LOAD DATA LOCAL INFILE
'C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/rental_affordability_clean.csv'
INTO TABLE rental_affordability
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS
(
    lga,
    @quarter_date,
    year,
    quarter_number,
    bedroom_group,
    affordable_count,
    affordable_percent
)
SET
    quarter_date = STR_TO_DATE(@quarter_date, '%Y-%m-%d');


-- =========================================================
-- 3. POPULATION
-- Expected rows: 474
-- =========================================================

LOAD DATA LOCAL INFILE
'C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/victoria_population_clean.csv'
INTO TABLE population
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS
(
    lga_code,
    lga,
    lga_source,
    year,
    population,
    @population_change,
    @population_growth_pct,
    population_density
)
SET
    population_change =
        NULLIF(TRIM(@population_change), ''),

    population_growth_pct =
        NULLIF(TRIM(@population_growth_pct), '');


-- =========================================================
-- 4. RENTAL PRESSURE SCORE
-- Expected rows: 78
-- =========================================================

LOAD DATA LOCAL INFILE
'C:/Users/leoam/Victorian_Rental_Pressure_Project/data/processed/rental_pressure_scores.csv'
INTO TABLE rental_pressure
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\r\n'
IGNORE 1 ROWS
(
    lga,
    region,
    rent_2020,
    rent_2025,
    rent_growth_2020_2025_pct,
    population_2020,
    population_2025,
    population_growth_2020_2025_pct,
    affordable_percent_2020,
    affordable_percent_2025,
    affordability_change_pp,
    rental_pressure_score,
    pressure_rank,
    pressure_band
);

SELECT COUNT(*) AS rental_market_rows
FROM rental_market;

SELECT COUNT(*) AS affordability_rows
FROM rental_affordability;

SELECT COUNT(*) AS population_rows
FROM population;

SELECT COUNT(*) AS pressure_rows
FROM rental_pressure;

SELECT
    SUM(letting_count IS NULL) AS missing_letting_count,
    SUM(median_rent IS NULL) AS missing_median_rent
FROM rental_market;

SELECT * FROM rental_market;
SELECT * FROM rental_affordability;
SELECT * FROM population;
SELECT * FROM rental_pressure;

"Highest rental pressure - Top 10"

SELECT
    lga,
    region,
    pressure_rank,
    ROUND(rental_pressure_score, 2) AS pressure_score,
    pressure_band,
    rent_2025,
    ROUND(rent_growth_2020_2025_pct, 2) AS rent_growth_pct,
    ROUND(affordable_percent_2025 * 100, 1) AS affordable_pct_2025,
    ROUND(affordability_change_pp, 1) AS affordability_change_pp
FROM rental_pressure
ORDER BY pressure_rank ASC
LIMIT 10;

"Regional pressure summary"

SELECT
    region,
    COUNT(lga) AS Number_of_scored_LGAs,
    ROUND(AVG(rental_pressure_score),2) AS Average_rental_pressure_score,
    SUM(
        CASE
            WHEN pressure_band = "Very High Pressure"
                THEN 1
                ELSE 0
        END
    ) AS number_of_very_high_pressure_lgas,
    SUM(
        CASE
            WHEN pressure_band = "High Pressure"
                THEN 1
                ELSE 0
        END
    ) AS number_of_high_pressure_lgas
FROM rental_pressure
GROUP BY region
ORDER BY AVG(rental_pressure_score) DESC;

"Rent growth ranking using raw rental data"

WITH rent_separation AS (
    SELECT
        region,
        lga,
        MAX(
            CASE
                WHEN quarter_date = '2020-06-01'
                THEN median_rent
            END
        ) AS june_2020_rent,
        MAX(
            CASE
                WHEN quarter_date = '2025-06-01'
                THEN median_rent
            END
        ) AS june_2025_rent
    FROM rental_market
    WHERE dwelling_type = 'All properties'
    GROUP BY
        region,
        lga
)

SELECT
    region,
    lga,
    june_2020_rent,
    june_2025_rent,
    june_2025_rent - june_2020_rent
        AS dollar_increase,
    ROUND(
        100.0 *
        (june_2025_rent - june_2020_rent)
        / NULLIF(june_2020_rent, 0),
        2
    ) AS percentage_increase
FROM rent_separation
WHERE june_2020_rent IS NOT NULL
  AND june_2025_rent IS NOT NULL
ORDER BY percentage_increase DESC
LIMIT 10;

"Affordability deterioration"

WITH affordability_seperation AS(SELECT
    lga,
    MAX(
        CASE
            WHEN quarter_date = "2020-06-01"
                THEN affordable_percent
        END
    ) AS affordable_pct_2020,
    MAX(
        CASE
            WHEN quarter_date = "2025-06-01"
                THEN affordable_percent
        END
    ) AS affordable_pct_2025
FROM rental_affordability
WHERE bedroom_group = "All properties"
GROUP BY lga)

SELECT
    lga,
    ROUND(100.0 * affordable_pct_2020,2) AS affordable_pct_2020,
    ROUND(100.0 * affordable_pct_2025,2) AS affordable_pct_2025,
    ROUND(100.0 * (affordable_pct_2025 - affordable_pct_2020),2) AS change_in_percentage_points
FROM affordability_seperation
ORDER BY change_in_percentage_points
LIMIT 10;

"Population vs Rental pressure"

SELECT
    p.lga,
    r.region,
    ROUND(p.population_growth_pct,2) AS population_growth_pct,
    p.population,
    ROUND(r.rental_pressure_score,2) AS rental_pressure_score,
    r.pressure_rank,
    r.pressure_band
FROM rental_pressure AS r
INNER JOIN population AS p
    ON r.lga = p.lga
WHERE p.year = 2025
ORDER BY p.population_growth_pct DESC
LIMIT 15;

"LGA Ranking within regions"

WITH regional_ranking AS
(SELECT
    region,
    lga,
    rental_pressure_score,
    DENSE_RANK() OVER(
        PARTITION BY region
        ORDER BY rental_pressure_score DESC
    ) AS regional_rank,
    pressure_band
FROM rental_pressure)
SELECT
    region,
    lga,
    ROUND(rental_pressure_score, 2) AS rental_pressure_score,
    regional_rank,
    pressure_band
FROM regional_ranking
WHERE regional_rank <=3;

"Year over Year rent growth"

WITH prev_year_rent AS 
(SELECT
    lga,
    region,
    year,
    median_rent,
    LAG(median_rent) OVER(
        PARTITION BY lga
        ORDER BY year
    ) AS prev_year_median_rent
FROM rental_market
WHERE dwelling_type = "All properties"
AND quarter_number = 2
AND (year BETWEEN 2020 AND 2025))

SELECT
    lga,
    region,
    median_rent AS 2025_median_rent,
    prev_year_median_rent AS 2024_median_rent,
    median_rent - prev_year_median_rent AS dollar_change,
    ROUND(100.0 * (median_rent - prev_year_median_rent)/ NULLIF(prev_year_median_rent,0),2) AS yoy_rent_growth_pct
FROM prev_year_rent
WHERE year = 2025
ORDER BY yoy_rent_growth_pct DESC
LIMIT 10;