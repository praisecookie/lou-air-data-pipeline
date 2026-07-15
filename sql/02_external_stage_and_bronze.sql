-- 1. Ensure we are in the right place
USE DATABASE LOU_AIR_DB;
USE SCHEMA RAW;

-- 2. Create a File Format to parse your Python-generated JSON arrays
CREATE OR REPLACE FILE FORMAT lou_air_json_format
  TYPE = JSON
  STRIP_OUTER_ARRAY = TRUE; -- This unpacks the JSON lists we made in Python!

-- 3. Build the External Stage (The secure pointer to S3)
CREATE OR REPLACE STAGE lou_air_s3_stage
  URL = 's3://lou-air-data-lake-pcl/'
  STORAGE_INTEGRATION = s3_lou_air_integration
  FILE_FORMAT = lou_air_json_format;

-- 4. Verify the connection
LIST @lou_air_s3_stage;

-- 5. Parse the JSON files (Query the Data Lake)
SELECT 
    $1:transaction_id::STRING AS transaction_id,
    $1:date::DATE AS fueling_date,
    $1:vendor::STRING AS vendor_name,
    $1:airport_code::STRING AS airport,
    $1:gallons_fueled::FLOAT AS gallons,
    $1:total_cost_usd::FLOAT AS total_cost
FROM @lou_air_s3_stage/fueling_logs/
LIMIT 20;

-- 6. Create a CSV file format for flight_data
USE DATABASE LOU_AIR_DB;
USE SCHEMA RAW;

CREATE OR REPLACE FILE FORMAT lou_air_csv_format
  TYPE = CSV
  SKIP_HEADER = 1
  FIELD_OPTIONALLY_ENCLOSED_BY = '"';

-- 7. Materialise the fueling log (Create a physical table in Snowflake and permanently load the JSON data into it.) 
CREATE OR REPLACE TABLE RAW_FUELING_LOGS AS
SELECT 
    $1:transaction_id::STRING AS transaction_id,
    $1:date::DATE AS fueling_date,
    $1:vendor::STRING AS vendor_name,
    $1:airport_code::STRING AS airport,
    $1:aircraft_tail_number::STRING AS tail_number,
    $1:gallons_fueled::FLOAT AS gallons,
    $1:total_cost_usd::FLOAT AS total_cost,
    $1:truck_arrival_delay_minutes::INT AS delay_minutes
FROM @lou_air_s3_stage/fueling_logs/
(FILE_FORMAT => lou_air_json_format);

-- Verify it loaded successfully (Should show around 90,000+ rows!)
SELECT COUNT(*) FROM RAW_FUELING_LOGS;

-- 8. Materialise the flight data table
CREATE OR REPLACE TABLE RAW_FLIGHTS AS
SELECT 
    $1::DATE AS flight_date,
    $2::STRING AS airline_code,
    $3::STRING AS tail_number,
    $4::STRING AS origin_airport,
    $5::STRING AS dest_airport,
    $6::INT AS departure_delay_mins,
    $7::INT AS arrival_delay_mins
FROM @lou_air_s3_stage/flight_data/
(FILE_FORMAT => lou_air_csv_format);

-- Verify it loaded successfully (Should show roughly 47,000+ rows!)
SELECT COUNT(*) FROM RAW_FLIGHTS;
