```mermid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--|{ ORDER_ITEMS : contains
    ORDERS ||--o{ ORDER_PAYMENTS : has
    ORDERS ||--o{ ORDER_REVIEWS : receives

    PRODUCTS ||--o{ ORDER_ITEMS : included_in
    SELLERS ||--o{ ORDER_ITEMS : sells

    CUSTOMERS {
        string customer_id PK
        string customer_unique_id
        int customer_zip_code_prefix
        string customer_city
        string customer_state
    }

    ORDERS {
        string order_id PK
        string customer_id FK
        string order_status
        datetime order_purchase_timestamp
    }

    ORDER_ITEMS {
        string order_id FK
        int order_item_id
        string product_id FK
        string seller_id FK
        float price
        float freight_value
    }

    ORDER_PAYMENTS {
        string order_id FK
        int payment_sequential
        string payment_type
        float payment_value
    }

    ORDER_REVIEWS {
        string review_id
        string order_id FK
        int review_score
    }

    PRODUCTS {
        string product_id PK
        string product_category_name
    }

    SELLERS {
        string seller_id PK
        int seller_zip_code_prefix
        string seller_city
        string seller_state
    }

    GEOLOCATION {
        int geolocation_zip_code_prefix
        float geolocation_lat
        float geolocation_lng
    }

    PRODUCT_CATEGORY_TRANSLATION {
        string product_category_name
        string product_category_name_english
    }
    ```