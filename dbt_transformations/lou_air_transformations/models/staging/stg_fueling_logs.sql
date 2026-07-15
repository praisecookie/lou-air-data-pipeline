WITH source AS (
    SELECT * FROM {{ source('raw_data', 'RAW_FUELING_LOGS') }}
),

renamed AS (
    SELECT
        transaction_id,
        fueling_date,
        vendor_name,
        airport AS airport_code,
        tail_number,
        gallons,
        total_cost,
        delay_minutes AS truck_delay_minutes
    FROM source
)

SELECT * FROM renamed