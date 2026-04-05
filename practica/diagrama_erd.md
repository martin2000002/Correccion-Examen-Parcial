```mermaid
erDiagram
    FACT_USAGE ||--o{ DIM_USER : "user_id"
    FACT_USAGE ||--o{ DIM_PLAN : "plan_name"

    FACT_USAGE {
        int user_id FK
        string plan_name FK
        date report_date "Fecha del registro"
        double total_duration "Suma de minutos"
        int total_messages "Suma de SMS"
        double total_mb_used "Suma de MB"
    }

    DIM_USER {
        int user_id PK
        string first_name
        string last_name
        int age
        string city
        date reg_date
        string plan "Plan contratado"
    }

    DIM_PLAN {
        string plan_name PK
        int messages_included
        int mb_per_month_included
        int minutes_included
        double usd_monthly_pay
        double usd_per_gb
        double usd_per_message
        double usd_per_minute
    }
```