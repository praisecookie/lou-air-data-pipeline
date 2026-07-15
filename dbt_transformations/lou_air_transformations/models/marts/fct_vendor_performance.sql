WITH flights AS (
    -- Notice we use ref() here instead of source()!
    -- This tells dbt to look at our cleaned Silver tables, not the raw Bronze data.
    SELECT * FROM {{ ref('stg_flights') }}
),

fueling AS (
    SELECT * FROM {{ ref('stg_fueling_logs') }}
),

joined_data AS (
    SELECT 
        f.flight_date,
        f.tail_number,
        f.airline_code,
        f.origin_airport,
        fu.vendor_name,
        fu.gallons,
        fu.total_cost,
        fu.truck_delay_minutes,
        f.departure_delay_mins
    FROM flights f
    -- We join them where the plane, date, and airport all match
    INNER JOIN fueling fu 
        ON f.tail_number = fu.tail_number 
        AND f.flight_date = fu.fueling_date
        AND f.origin_airport = fu.airport_code
)

SELECT * FROM joined_data