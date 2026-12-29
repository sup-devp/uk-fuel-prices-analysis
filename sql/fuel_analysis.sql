
-- ============================================
-- UK FUEL PRICES ANALYSIS
-- Database: uk_fuel_prices.db
-- Table: fuel_prices
-- Dataset: Weekly UK fuel prices, 2018 onwards
-- ============================================


-- 1. Preview the dataset
SELECT *
FROM fuel_prices
LIMIT 10;


-- 2. Count total records
SELECT COUNT(*) AS total_records
FROM fuel_prices;


-- 3. Average petrol and diesel prices
SELECT
    ROUND(AVG(petrol_price_pence), 2) AS avg_petrol_price,
    ROUND(AVG(diesel_price_pence), 2) AS avg_diesel_price
FROM fuel_prices;


-- 4. Highest and lowest fuel prices
SELECT
    'Petrol' AS fuel_type,
    MAX(petrol_price_pence) AS highest_price,
    MIN(petrol_price_pence) AS lowest_price
FROM fuel_prices

UNION ALL

SELECT
    'Diesel' AS fuel_type,
    MAX(diesel_price_pence) AS highest_price,
    MIN(diesel_price_pence) AS lowest_price
FROM fuel_prices;


-- 5. Annual average fuel prices
SELECT
    strftime('%Y', date) AS year,
    ROUND(AVG(petrol_price_pence), 2) AS avg_petrol_price,
    ROUND(AVG(diesel_price_pence), 2) AS avg_diesel_price
FROM fuel_prices
GROUP BY strftime('%Y', date)
ORDER BY year;


-- 6. Average difference between diesel and petrol
SELECT
    ROUND(AVG(diesel_price_pence - petrol_price_pence), 2)
        AS avg_diesel_petrol_difference
FROM fuel_prices;

-- 7. Year-on-year change in average fuel prices

WITH annual_prices AS (
    SELECT
        CAST(strftime('%Y', date) AS INTEGER) AS year,
        AVG(petrol_price_pence) AS avg_petrol,
        AVG(diesel_price_pence) AS avg_diesel
    FROM fuel_prices
    GROUP BY year
)

SELECT
    year,
    ROUND(avg_petrol, 2) AS avg_petrol_price,
    ROUND(avg_diesel, 2) AS avg_diesel_price,

    ROUND(
        avg_petrol - LAG(avg_petrol) OVER (ORDER BY year),
        2
    ) AS petrol_change,

    ROUND(
        avg_diesel - LAG(avg_diesel) OVER (ORDER BY year),
        2
    ) AS diesel_change

FROM annual_prices
ORDER BY year;

-- 8. Dates of highest and lowest fuel prices

SELECT
    'Petrol' AS fuel_type,
    'Highest' AS price_category,
    date,
    petrol_price_pence AS price_pence
FROM fuel_prices
WHERE petrol_price_pence = (
    SELECT MAX(petrol_price_pence)
    FROM fuel_prices
)

UNION ALL

SELECT
    'Petrol',
    'Lowest',
    date,
    petrol_price_pence
FROM fuel_prices
WHERE petrol_price_pence = (
    SELECT MIN(petrol_price_pence)
    FROM fuel_prices
)

UNION ALL

SELECT
    'Diesel',
    'Highest',
    date,
    diesel_price_pence
FROM fuel_prices
WHERE diesel_price_pence = (
    SELECT MAX(diesel_price_pence)
    FROM fuel_prices
)

UNION ALL

SELECT
    'Diesel',
    'Lowest',
    date,
    diesel_price_pence
FROM fuel_prices
WHERE diesel_price_pence = (
    SELECT MIN(diesel_price_pence)
    FROM fuel_prices
);

