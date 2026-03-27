WITH deduped AS (
    SELECT ev.user_id,
           ev.url,
           ev.event_time,
           de.*,
           ROW_NUMBER() OVER (PARTITION BY ev.user_id ORDER BY ev.event_time) AS row_num
    FROM devices de
    JOIN events ev ON de.device_id = ev.device_id
),
daily_aggregate AS (
    -- Aggregate daily site hits per user
    SELECT
        user_id,
        DATE(event_time) AS date,
        COUNT(1) AS num_site_hits
    FROM deduped
    WHERE DATE(event_time) = DATE('2023-01-04')
      AND row_num = 1
    GROUP BY user_id, DATE(event_time)
),
yesterday_array AS (
    -- Retrieve existing metrics for the month starting from '2023-01-01'
    SELECT *
    FROM array_metrics
    WHERE month_start = DATE('2023-01-01')
)
INSERT INTO array_metrics (user_id, month_start, metric_name, metric_array)
SELECT
    -- Select user_id from either daily_aggregate or yesterday_array
    COALESCE(da.user_id, ya.user_id) AS user_id,
    -- Determine month_start date
    COALESCE(ya.month_start, DATE_TRUNC('month', da.date)) AS month_start,
    -- Set metric name to 'site_hits'
    'site_hits' AS metric_name,
    -- Update metric_array based on existing data and new daily aggregates
    CASE
        WHEN ya.metric_array IS NOT NULL THEN
            ya.metric_array || ARRAY[COALESCE(da.num_site_hits, 0)]
        WHEN ya.month_start IS NULL THEN ARRAY[COALESCE(da.num_site_hits, 0)]
        WHEN ya.metric_array IS NULL THEN
            ARRAY_FILL(0, ARRAY[date - month_start])
                || ARRAY[COALESCE(da.num_site_hits, 0)]
    END AS metric_array
FROM daily_aggregate da
FULL OUTER JOIN yesterday_array ya
ON da.user_id = ya.user_id
WHERE COALESCE(da.user_id, ya.user_id) IS NOT NULL -- Exclude rows with NULL user_id
ON CONFLICT (user_id, month_start, metric_name)
DO
    UPDATE SET metric_array = EXCLUDED.metric_array;


