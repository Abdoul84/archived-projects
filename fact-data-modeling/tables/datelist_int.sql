WITH starter AS (
    SELECT
        udc.device_active @> ARRAY[DATE(d.valid_date)] AS is_active, -- Check if the valid_date exists in device_active
        EXTRACT(DAY FROM DATE('2023-02-01') - d.valid_date) AS days_since, -- Calculate days_since for bit calculation
        udc.user_id::TEXT AS user_id,
        udc.browser_type AS browser_type -- Include browser_type for grouping
    FROM user_devices_cumulated AS udc
    CROSS JOIN LATERAL (
        SELECT generate_series('2023-01-01', '2023-01-31', INTERVAL '1 day') AS valid_date
    ) AS d
    WHERE udc.date = DATE('2022-01-31') -- Focus on the cumulative data for January 31, 2023
),
bits AS (
    SELECT
        user_id,
        browser_type,
        SUM(
            CASE
                WHEN is_active THEN POW(2, 32 - days_since)
                ELSE 0
            END
        )::bigint::bit(32) AS datelist_int, -- Aggregate to generate the bit representation
        DATE('2023-02-01') AS reference_date -- Include the reference date
    FROM starter
    GROUP BY user_id, browser_type -- Group by both user_id and browser_type
)
INSERT INTO user_d_datelist_int (user_id, browser_type, datelist_int, date) -- Match table columns
SELECT
    user_id,
    browser_type,
    datelist_int,
    reference_date
FROM bits;
