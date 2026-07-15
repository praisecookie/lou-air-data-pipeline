-- 1. Create a database and schema for Lou Air
CREATE DATABASE IF NOT EXISTS LOU_AIR_DB;
CREATE SCHEMA IF NOT EXISTS LOU_AIR_DB.RAW;
USE LOU_AIR_DB.RAW;

-- 2. Create the Storage Integration
-- This tells Snowflake to prepare a secure connection to AWS
CREATE OR REPLACE STORAGE INTEGRATION s3_lou_air_integration
  TYPE = EXTERNAL_STAGE
  STORAGE_PROVIDER = 'S3'
  ENABLED = TRUE
  STORAGE_AWS_ROLE_ARN = 'arn:aws:iam::640053197502:role/snowflake_access_role'
  STORAGE_ALLOWED_LOCATIONS = ('s3://lou-air-data-lake-pcl/');
  
-- 3. Get the keys to give to AWS
DESC INTEGRATION s3_lou_air_integration;