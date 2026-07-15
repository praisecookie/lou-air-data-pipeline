USE DATABASE LOU_AIR_DB;
USE SCHEMA DBT_TRANSFORM;

SELECT 
    vendor_name,
    COUNT(*) AS total_flights_fueled,
    SUM(total_cost) AS total_spent_usd,
    ROUND(AVG(truck_delay_minutes), 2) AS avg_fueling_delay,
    ROUND(AVG(departure_delay_mins), 2) AS avg_departure_delay
FROM fct_vendor_performance
GROUP BY vendor_name
ORDER BY avg_departure_delay DESC;