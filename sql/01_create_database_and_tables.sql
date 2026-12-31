-- Task 1: Create the MediConnect analysis database and staging tables.
CREATE DATABASE IF NOT EXISTS mediconnect_analysis;
USE mediconnect_analysis;

-- Staging structures. We will adjust columns after inspecting the real source files.
CREATE TABLE IF NOT EXISTS facilities_staging (
    facility_id VARCHAR(100),
    facility_name VARCHAR(255),
    county VARCHAR(150),
    sub_county VARCHAR(150),
    facility_type VARCHAR(150),
    ownership VARCHAR(150),
    operational_status VARCHAR(100),
    services TEXT
);

CREATE TABLE IF NOT EXISTS county_population_staging (
    county VARCHAR(150),
    population BIGINT,
    census_year SMALLINT
);

-- Do not load data until we have checked the source file columns.
