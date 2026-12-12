USE nyc_taxi;

-- 1. Date Dimension
CREATE TABLE IF NOT EXISTS DIM_DATE (
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL,
    year INT,
    month INT,
    day INT,
    day_of_week VARCHAR(15)
);

-- 2. Payment Dimension
CREATE TABLE IF NOT EXISTS DIM_PAYMENT (
    payment_key INT AUTO_INCREMENT PRIMARY KEY,
    payment_type INT UNIQUE,
    payment_method VARCHAR(50)
);

-- 3. Zone Dimension (SCD Type 2)
CREATE TABLE IF NOT EXISTS DIM_ZONE (
    zone_key INT AUTO_INCREMENT PRIMARY KEY,
    zone_id INT,
    borough VARCHAR(100),
    zone_name VARCHAR(150),
    effective_start DATE NOT NULL,
    effective_end DATE,
    is_current BOOLEAN DEFAULT TRUE
);

-- 4. Fact Table
CREATE TABLE IF NOT EXISTS FACT_TRIPS (
    trip_id BIGINT AUTO_INCREMENT PRIMARY KEY,

    date_key INT,
    payment_key INT,
    pickup_zone_key INT,
    dropoff_zone_key INT,

    vendor_id INT,
    passenger_count INT,
    trip_distance DECIMAL(10,2),
    fare_amount DECIMAL(10,2),
    tip_amount DECIMAL(10,2),
    total_amount DECIMAL(10,2),

    FOREIGN KEY (date_key)
        REFERENCES DIM_DATE(date_key),

    FOREIGN KEY (payment_key)
        REFERENCES DIM_PAYMENT(payment_key),

    FOREIGN KEY (pickup_zone_key)
        REFERENCES DIM_ZONE(zone_key),

    FOREIGN KEY (dropoff_zone_key)
        REFERENCES DIM_ZONE(zone_key)
);