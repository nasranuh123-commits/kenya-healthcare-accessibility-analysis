-- Task 5: Specialist analysis template.
-- Use only after confirming a permitted source with specialty AND reliable geography.
-- Do not infer county from unrelated records or load personal identifiers.

-- Example structure to adapt after source inspection:
-- CREATE TABLE practitioner_summary (
--     county VARCHAR(150),
--     specialty VARCHAR(150),
--     practitioner_count INT,
--     reference_year SMALLINT
-- );

-- SELECT county, specialty, SUM(practitioner_count) AS practitioners
-- FROM practitioner_summary
-- GROUP BY county, specialty
-- ORDER BY county, practitioners DESC;
