WITH deduped AS (
    SELECT ev.user_id,
           ev.url,
           ev.event_time,
           de.*,
           row_number() over (PARTITION BY user_id) AS row_num
    FROM devices de
                join events ev on de.device_id = ev.device_id
)
SELECT user_id,
       event_time,
       browser_type
FROM deduped
WHERE row_num = 1;