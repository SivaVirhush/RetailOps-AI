import sqlite3
from pathlib import Path
from typing import Any

from app.core.config import DB_PATH, DATA_DIR


PRODUCTS = [
    ("Rice", 220, 58.0, 80, 1260),
    ("Coffee Powder", 42, 280.0, 60, 410),
    ("Tea Powder", 95, 210.0, 50, 690),
    ("Sugar", 135, 45.0, 70, 980),
    ("Milk Powder", 54, 320.0, 45, 360),
    ("Biscuits", 310, 35.0, 120, 1540),
    ("Soap", 180, 42.0, 90, 875),
    ("Shampoo", 68, 145.0, 40, 290),
    ("Toothpaste", 76, 95.0, 55, 430),
    ("Cooking Oil", 38, 165.0, 50, 520),
    ("Salt", 250, 22.0, 80, 1120),
    ("Detergent", 59, 130.0, 65, 470),
    ("Chocolate", 144, 50.0, 75, 1045),
    ("Soft Drink", 88, 40.0, 100, 1220),
    ("Noodles", 112, 28.0, 90, 1380),
]


def get_connection() -> sqlite3.Connection:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL UNIQUE,
                stock INTEGER NOT NULL CHECK(stock >= 0),
                price REAL NOT NULL CHECK(price >= 0),
                threshold INTEGER NOT NULL CHECK(threshold >= 0),
                units_sold INTEGER NOT NULL CHECK(units_sold >= 0)
            )
            """
        )
        count = conn.execute("SELECT COUNT(*) AS count FROM products").fetchone()["count"]
        if count == 0:
            conn.executemany(
                """
                INSERT INTO products (product_name, stock, price, threshold, units_sold)
                VALUES (?, ?, ?, ?, ?)
                """,
                PRODUCTS,
            )
        conn.commit()


def list_products(search: str | None = None) -> list[dict[str, Any]]:
    with get_connection() as conn:
        if search:
            rows = conn.execute(
                """
                SELECT * FROM products
                WHERE lower(product_name) LIKE lower(?)
                ORDER BY product_name
                """,
                (f"%{search}%",),
            ).fetchall()
        else:
            rows = conn.execute("SELECT * FROM products ORDER BY product_name").fetchall()
    return [dict(row) for row in rows]


def update_product(product_id: int, stock: int | None = None, threshold: int | None = None) -> dict[str, Any]:
    updates: list[str] = []
    values: list[Any] = []
    if stock is not None:
        updates.append("stock = ?")
        values.append(max(0, stock))
    if threshold is not None:
        updates.append("threshold = ?")
        values.append(max(0, threshold))
    if not updates:
        raise ValueError("No inventory fields supplied.")
    values.append(product_id)
    with get_connection() as conn:
        conn.execute(f"UPDATE products SET {', '.join(updates)} WHERE id = ?", values)
        conn.commit()
        row = conn.execute("SELECT * FROM products WHERE id = ?", (product_id,)).fetchone()
    if row is None:
        raise ValueError(f"Product id {product_id} was not found.")
    return dict(row)


def low_stock_products() -> list[dict[str, Any]]:
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT * FROM products
            WHERE stock <= threshold
            ORDER BY (threshold - stock) DESC
            """
        ).fetchall()
    return [dict(row) for row in rows]


def database_status() -> dict[str, str | int]:
    path = Path(DB_PATH)
    return {
        "path": str(path),
        "exists": int(path.exists()),
        "product_count": len(list_products()),
    }
