# Database ER Diagram

```mermaid
erDiagram

    CATEGORY {
        int id PK
        string category_name
        string description
    }

    ORDER_ITEMS {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
        float price
    }

    ORDERS {
        int id PK
        int user_id FK
        datetime order_date
        string status
        float total_amount
    }

    PAYMENT {
        int id PK
        int order_id FK
        string payment_method
        string payment_status
        float paid_amount
        datetime paid_at
    }

    PRODUCT {
        int id PK
        string product_name
        int category_id FK
        int quantity_available
        float price_per_kg
        string description
        datetime created_at
    }

    USER {
        int id PK
        string name
        string email
        string password_hash
        string address
        string phone
        int usertype_id FK
        datetime created_at
    }

    USER_TYPE {
        int id PK
        string type
    }
    PRODUCT ||--o{ ORDER_ITEMS : "references"
    ORDERS ||--o{ ORDER_ITEMS : "references"
    USER ||--o{ ORDERS : "references"
    ORDERS ||--o{ PAYMENT : "references"
    CATEGORY ||--o{ PRODUCT : "references"
    USER_TYPE ||--o{ USER : "references"
```
