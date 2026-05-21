# Diagramas del Sistema — Tienda en Línea

## classDiagram

```mermaid
classDiagram
    class CustomUser {
        +int id
        +string username
        +string email
        +string password
        +string role
        +bool is_active
        +is_admin_user() bool
    }

    class Product {
        +int id
        +string name
        +string description
        +float price
        +int stock
        +bool is_active
        +datetime created_at
        +datetime updated_at
    }

    class Cart {
        +int id
        +datetime created_at
        +get_total() float
    }

    class CartItem {
        +int id
        +int quantity
        +get_subtotal() float
    }

    class Order {
        +int id
        +string status
        +string shipping_address
        +string payment_method
        +float total
        +datetime created_at
    }

    class OrderItem {
        +int id
        +int quantity
        +float unit_price
        +get_subtotal() float
    }

    CustomUser "1" --> "1" Cart : tiene
    CustomUser "1" --> "*" Order : realiza
    Cart "1" --> "*" CartItem : contiene
    CartItem "*" --> "1" Product : referencia
    Order "1" --> "*" OrderItem : contiene
    OrderItem "*" --> "1" Product : referencia
```

## erDiagram

```mermaid
erDiagram
    CUSTOM_USER {
        int id PK
        string username
        string email
        string password
        string role
        bool is_active
    }

    PRODUCT {
        int id PK
        string name
        string description
        float price
        int stock
        bool is_active
        datetime created_at
        datetime updated_at
    }

    CART {
        int id PK
        int user_id FK
        datetime created_at
    }

    CART_ITEM {
        int id PK
        int cart_id FK
        int product_id FK
        int quantity
    }

    ORDER {
        int id PK
        int user_id FK
        string status
        string shipping_address
        string payment_method
        float total
        datetime created_at
    }

    ORDER_ITEM {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
        float unit_price
    }

    CUSTOM_USER ||--|| CART : "tiene"
    CUSTOM_USER ||--o{ ORDER : "realiza"
    CART ||--o{ CART_ITEM : "contiene"
    CART_ITEM }o--|| PRODUCT : "referencia"
    ORDER ||--o{ ORDER_ITEM : "contiene"
    ORDER_ITEM }o--|| PRODUCT : "referencia"
```