CREATE TABLE IF NOT EXISTS gold.fct_eventos (
    evento_id            INT,
    user_id              INT,
    plan_name            VARCHAR(50),
    date_id              DATE NOT NULL,
    total_minutes_used   DECIMAL(10,2),
    total_messages_used  INT,
    total_mb_used        DECIMAL(10,2),
    monthly_revenue      DECIMAL(10,2)
) PARTITION BY RANGE (date_id);

CREATE TABLE gold.fct_eventos_2025_01 
    PARTITION OF gold.fct_eventos
    FOR VALUES FROM ('2025-01-01') TO ('2025-02-01');

CREATE TABLE gold.fct_eventos_2025_02 
    PARTITION OF gold.fct_eventos
    FOR VALUES FROM ('2025-02-01') TO ('2025-03-01');