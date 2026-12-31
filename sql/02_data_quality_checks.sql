-- Task 2: Check imported data for missing values and duplicate identifiers.
USE mediconnect_analysis;

SELECT COUNT(*) AS total_facility_rows FROM facilities_staging;

SELECT COUNT(*) AS rows_missing_county
FROM facilities_staging
WHERE county IS NULL OR TRIM(county) = '';

SELECT county, COUNT(*) AS facility_count
FROM facilities_staging
GROUP BY county
ORDER BY facility_count DESC;

SELECT facility_id, COUNT(*) AS occurrences
FROM facilities_staging
GROUP BY facility_id
HAVING COUNT(*) > 1;

SELECT COUNT(*) AS total_population_rows
FROM county_population_staging;

SELECT *
FROM county_population_staging
WHERE county IS NULL OR population IS NULL;
