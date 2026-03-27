CREATE TABLE user_d_datelist_int (
    user_id TEXT,               -- Unique identifier for the user
    browser_type TEXT,            -- The browser type (e.g., Chrome, Firefox)
    datelist_int BIT(32), -- Array of dates representing active days
    date DATE,                    -- The reference date for tracking updates
    PRIMARY KEY (user_id, browser_type) -- Ensures uniqueness for each user-browser combination
);




