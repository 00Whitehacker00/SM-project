import pytest
import os
from db import get_connection, DB_PATH
from create_db import create_db


@pytest.fixture
def fresh_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    create_db()
    yield
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)


# ---------- REGRESSION TESTS ----------

# Previously empty price caused failure during insert
def test_regression_empty_price_allowed(fresh_db):
    con = get_connection()
    cur = con.cursor()

    cur.execute("INSERT INTO category(name, last_updated) VALUES (?, ?)", ("Test", "2026"))
    cur.execute("INSERT INTO supplier(name, contact, desc, last_updated) VALUES (?, ?, ?, ?)",
                ("TestSup", "123", "desc", "2026"))

    cur.execute("""
        INSERT INTO product(Category, Supplier, name, price, qty, status, last_updated)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, ("Test", "TestSup", "Item1", "", "5", "Active", "2026"))

    con.commit()

    cur.execute("SELECT price FROM product WHERE name=?", ("Item1",))
    assert cur.fetchone()[0] == ""

    con.close()


# Non-numeric quantity shouldn't crash system
def test_regression_quantity_allows_text(fresh_db):
    con = get_connection()
    cur = con.cursor()

    cur.execute("INSERT INTO category(name, last_updated) VALUES (?, ?)", ("Test", "2026"))
    cur.execute("INSERT INTO supplier(name, contact, desc, last_updated) VALUES (?, ?, ?, ?)",
                ("TestSup", "123", "desc", "2026"))

    cur.execute("""
        INSERT INTO product(Category, Supplier, name, price, qty, status, last_updated)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, ("Test", "TestSup", "Item2", "10", "abc", "Active", "2026"))

    con.commit()

    cur.execute("SELECT qty FROM product WHERE name=?", ("Item2",))
    assert cur.fetchone()[0] == "abc"

    con.close()


# Duplicate products were previously rejected
def test_regression_duplicate_products_allowed(fresh_db):
    con = get_connection()
    cur = con.cursor()

    cur.execute("INSERT INTO category(name, last_updated) VALUES (?, ?)", ("Test", "2026"))
    cur.execute("INSERT INTO supplier(name, contact, desc, last_updated) VALUES (?, ?, ?, ?)",
                ("TestSup", "123", "desc", "2026"))

    for _ in range(2):
        cur.execute("""
            INSERT INTO product(Category, Supplier, name, price, qty, status, last_updated)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, ("Test", "TestSup", "DupItem", "10", "5", "Active", "2026"))

    con.commit()

    cur.execute("SELECT COUNT(*) FROM product WHERE name=?", ("DupItem",))
    assert cur.fetchone()[0] == 2

    con.close()



# PYTHONPATH=. pytest -v
# PYTHONPATH=. pytest test/test_regression.py -v