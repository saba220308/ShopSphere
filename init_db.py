
import sqlite3
from database import get_db_connection


def initialize_database():

    connection = get_db_connection()

    cursor = connection.cursor()

    # USERS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (

            user_id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT NOT NULL,

            email TEXT UNIQUE NOT NULL,

            password TEXT NOT NULL,

            role TEXT NOT NULL DEFAULT 'user'
                CHECK(role IN ('admin', 'user')),

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )
    """)


    # CATEGORIES TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (

            category_id INTEGER PRIMARY KEY AUTOINCREMENT,

            category_name TEXT UNIQUE NOT NULL

        )
    """)


    # PRODUCTS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (

            product_id INTEGER PRIMARY KEY AUTOINCREMENT,

            product_name TEXT NOT NULL,

            category_id INTEGER,

            price REAL NOT NULL CHECK(price >= 0),

            description TEXT,

            icon TEXT,

            stock INTEGER DEFAULT 0 CHECK(stock >= 0),

            rating REAL DEFAULT 0.0,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(category_id)
            REFERENCES categories(category_id)

        )
    """)


    # CART ITEMS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cart_items (

            cart_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            product_id INTEGER NOT NULL,

            quantity INTEGER DEFAULT 1 CHECK(quantity > 0),

            UNIQUE(user_id, product_id),

            FOREIGN KEY(user_id)
            REFERENCES users(user_id),

            FOREIGN KEY(product_id)
            REFERENCES products(product_id)

        )
    """)


    # ORDERS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (

            order_id INTEGER PRIMARY KEY AUTOINCREMENT,

            user_id INTEGER NOT NULL,

            total_amount REAL NOT NULL,

            order_status TEXT DEFAULT 'Pending'
                CHECK(order_status IN (
                    'Pending',
                    'Confirmed',
                    'Shipped',
                    'Delivered',
                    'Cancelled'
                )),

            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            FOREIGN KEY(user_id)
            REFERENCES users(user_id)

        )
    """)


    # ORDER ITEMS TABLE
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (

            item_id INTEGER PRIMARY KEY AUTOINCREMENT,

            order_id INTEGER NOT NULL,

            product_id INTEGER NOT NULL,

            quantity INTEGER NOT NULL CHECK(quantity > 0),

            price REAL NOT NULL CHECK(price >= 0),

            FOREIGN KEY(order_id)
            REFERENCES orders(order_id),

            FOREIGN KEY(product_id)
            REFERENCES products(product_id)

        )
    """)


    # INSERT CATEGORIES
    categories = [
        ("Fashion",),
        ("Electronics",),
        ("Accessories",),
        ("Home",)
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO categories (category_name)
        VALUES (?)
    """, categories)


    # GET CATEGORY IDS
    cursor.execute("""
        SELECT category_id, category_name
        FROM categories
    """)

    category_map = {
        row["category_name"]: row["category_id"]
        for row in cursor.fetchall()
    }


    # SAMPLE PRODUCTS
    products = [

        (
            "Premium Headphones",
            "Electronics",
            2499,
            "Experience immersive sound with premium wireless headphones.",
            "fa-headphones",
            15,
            4.8
        ),

        (
            "Classic Wrist Watch",
            "Accessories",
            1899,
            "A timeless wrist watch designed for elegance.",
            "fa-clock",
            20,
            4.5
        ),

        (
            "Premium Sneakers",
            "Fashion",
            2999,
            "Comfortable and stylish sneakers.",
            "fa-shoe-prints",
            12,
            4.7
        ),

        (
            "Luxury Handbag",
            "Fashion",
            3499,
            "An elegant handbag with a modern design.",
            "fa-bag-shopping",
            10,
            4.6
        ),

        (
            "Smartphone",
            "Electronics",
            15999,
            "A modern smartphone with excellent performance.",
            "fa-mobile-screen",
            8,
            4.9
        ),

        (
            "Modern Table Lamp",
            "Home",
            1299,
            "A beautiful table lamp for your living space.",
            "fa-lightbulb",
            25,
            4.4
        ),

        (
            "Wireless Keyboard",
            "Electronics",
            999,
            "A compact wireless keyboard.",
            "fa-keyboard",
            18,
            4.3
        ),

        (
            "Premium Sunglasses",
            "Accessories",
            1499,
            "Stylish sunglasses for everyday use.",
            "fa-glasses",
            14,
            4.5
        )

    ]


    # INSERT PRODUCTS WITHOUT DUPLICATES
    for product in products:

        cursor.execute("""
            INSERT INTO products (
                product_name,
                category_id,
                price,
                description,
                icon,
                stock,
                rating
            )
            SELECT ?, ?, ?, ?, ?, ?, ?
            WHERE NOT EXISTS (
                SELECT 1 FROM products
                WHERE product_name = ?
            )
        """, (
            product[0],
            category_map[product[1]],
            product[2],
            product[3],
            product[4],
            product[5],
            product[6],
            product[0]
        ))


    connection.commit()

    cursor.close()

    connection.close()

    print("ShopSphere database initialized successfully!")

    print("Six database tables created.")

    print("Sample categories and products are ready.")


if __name__ == "__main__":
    initialize_database()
