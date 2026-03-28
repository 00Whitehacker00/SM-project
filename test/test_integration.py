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


# ---------- HELPERS ----------
def add_category(name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("INSERT INTO category(name, last_updated) VALUES (?, ?)", (name, "2026"))
    con.commit()
    con.close()


def add_supplier(name):
    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO supplier(name, contact, desc, last_updated) VALUES (?, ?, ?, ?)",
        (name, "123", "desc", "2026")
    )
    con.commit()
    con.close()


def add_product(category, supplier, name, price, qty):
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO product(Category, Supplier, name, price, qty, status, last_updated)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (category, supplier, name, price, qty, "Active", "2026"))
    con.commit()
    con.close()


def get_product(name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM product WHERE name=?", (name,))
    result = cur.fetchone()
    con.close()
    return result


# ---------- INTEGRATION TESTS ----------

# Full system flow using functions
def test_full_inventory_flow(fresh_db):
    add_category("Food")
    add_supplier("Supplier1")
    add_product("Food", "Supplier1", "Apple", "2", "50")

    product = get_product("Apple")

    assert product is not None


# Product update lifecycle
def test_product_update_lifecycle(fresh_db):
    add_category("Tech")
    add_supplier("SupplierX")
    add_product("Tech", "SupplierX", "Keyboard", "50", "10")

    con = get_connection()
    cur = con.cursor()
    cur.execute("UPDATE product SET qty=? WHERE name=?", ("20", "Keyboard"))
    con.commit()

    cur.execute("SELECT qty FROM product WHERE name=?", ("Keyboard",))
    qty = cur.fetchone()[0]

    con.close()

    assert qty == "20"



# PYTHONPATH=. pytest -v
# PYTHONPATH=. pytest test/test_integration.py -v