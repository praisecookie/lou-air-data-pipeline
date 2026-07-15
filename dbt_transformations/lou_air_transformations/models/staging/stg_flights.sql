WITH source AS (
    -- The source function dynamically links this model to the raw table
    SELECT * FROM {{ source('raw_data', 'RAW_FLIGHTS') }}
),

renamed AS (
    SELECT
        flight_date,
        airline_code,
        tail_number,
        origin_airport,
        dest_airport,
        departure_delay_mins,
        arrival_delay_mins
    FROM source
)

SELECT * FROM renamed

