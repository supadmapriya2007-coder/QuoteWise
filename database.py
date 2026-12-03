
import sqlite3
import os

DB_NAME = "database/quotewise.db"


def create_table():

    os.makedirs("database", exist_ok=True)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            supplier_name TEXT,
            quotation_number TEXT,
            product_name TEXT,
            product_price TEXT,
            tax TEXT,
            delivery_charges TEXT,
            discount TEXT,
            total_amount TEXT,
            warranty TEXT,
            payment_terms TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_quotation(data):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Check whether this quotation already exists
    cursor.execute("""
        SELECT id FROM quotations
        WHERE supplier_name = ?
        AND quotation_number = ?
        AND product_name = ?
    """, (
        data.get("supplier_name"),
        data.get("quotation_number"),
        data.get("product_name")
    ))

    existing_record = cursor.fetchone()

    if existing_record:
        conn.close()
        return False

    cursor.execute("""
        INSERT INTO quotations (
            supplier_name,
            quotation_number,
            product_name,
            product_price,
            tax,
            delivery_charges,
            discount,
            total_amount,
            warranty,
            payment_terms
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.get("supplier_name"),
        data.get("quotation_number"),
        data.get("product_name"),
        data.get("product_price"),
        data.get("tax"),
        data.get("delivery_charges"),
        data.get("discount"),
        data.get("total_amount"),
        data.get("warranty"),
        data.get("payment_terms")
    ))

    conn.commit()
    conn.close()

    return True


def get_quotations():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM quotations ORDER BY id DESC")

    records = cursor.fetchall()

    conn.close()

    return records
