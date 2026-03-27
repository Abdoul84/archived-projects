-- Yesterday's Data
WITH yesterday AS (
    SELECT *
    FROM user_devices_cumulated
    WHERE date = DATE('2023-01-07')
),
-- Today's Data
today AS (
    SELECT
        CAST(user_id as TEXT) as user_id,
        browser_type,
        DATE(CAST(event_time as TIMESTAMP)) AS today_dates,
        DATE('2023-01-07') AS today_date
    FROM user_devices_main_table
    WHERE DATE(CAST(event_time as TIMESTAMP)) = DATE('2023-01-07')
    AND user_id IS NOT NULL
    GROUP BY user_id, DATE(CAST(event_time as TIMESTAMP)), browser_type
)
-- Main Table Select and Upsert
INSERT INTO user_devices_cumulated (user_id, browser_type, device_active, date)
SELECT
    COALESCE(t.user_id, y.user_id) AS user_id,
    COALESCE(t.browser_type, y.browser_type) AS browser_type,
    CASE
        WHEN y.device_active IS NOT NULL
        THEN ARRAY[t.today_dates]
        WHEN t.today_dates IS NULL THEN y.device_active
    END
    as date_active,
    COALESCE(t.today_date, y.date + INTERVAL '1 day') AS date
FROM yesterday y
FULL OUTER JOIN today t
ON y.user_id = t.user_id

