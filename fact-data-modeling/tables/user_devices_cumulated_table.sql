CREATE TABLE user_devices_cumulated(
    user_id TEXT,
    browser_id TEXT,
    device_activity DATE[],
    date DATE,
    PRIMARY KEY(user_id, browser_id)
    );


CREATE TABLE user_devices_main_table(
    user_id TEXT,
    browser_type TEXT,
    event_time DATE
);







