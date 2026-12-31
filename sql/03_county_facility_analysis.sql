-- Task 3: Summarise registered facilities by county.
USE mediconnect_analysis;

SELECT county, COUNT(*) AS registered_facilities
FROM facilities_staging
WHERE county IS NOT NULL AND TRIM(county) <> ''
GROUP BY county
ORDER BY registered_facilities DESC;

-- Task 4: Compare facility counts with county population.
-- This is a simple descriptive proxy, not a measure of travel time or care quality.
SELECT
    p.county,
    p.population,
    COUNT(f.facility_id) AS registered_facilities,
    ROUND(p.population / NULLIF(COUNT(f.facility_id), 0), 0)
        AS people_per_registered_facility
FROM county_population_staging AS p
LEFT JOIN facilities_staging AS f
    ON LOWER(TRIM(p.county)) = LOWER(TRIM(f.county))
GROUP BY p.county, p.population
ORDER BY people_per_registered_facility DESC;
