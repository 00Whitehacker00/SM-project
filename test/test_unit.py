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
    return True


def get_categories():
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT name FROM category")
    result = [row[0] for row in cur.fetchall()]
    con.close()
    return result


def add_product(category, supplier, name, price, qty):
    con = get_connection()
    cur = con.cursor()
    cur.execute("""
        INSERT INTO product(Category, Supplier, name, price, qty, status, last_updated)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (category, supplier, name, price, qty, "Active", "2026"))
    con.commit()
    con.close()
    return True


def get_product(name):
    con = get_connection()
    cur = con.cursor()
    cur.execute("SELECT * FROM product WHERE name=?", (name,))
    result = cur.fetchone()
    con.close()
    return result


# ---------- UNIT TESTS ----------
def test_add_category_success(fresh_db):
    assert add_category("Electronics") is True


def test_get_categories_returns_inserted_data(fresh_db):
    add_category("Food")
    assert "Food" in get_categories()


def test_get_product_returns_correct_data(fresh_db):
    add_category("Tech")

    con = get_connection()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO supplier(name, contact, desc, last_updated) VALUES (?, ?, ?, ?)",
        ("ABC", "123", "desc", "2026")
    )
    con.commit()
    con.close()

    add_product("Tech", "ABC", "Mouse", "20", "10")
    product = get_product("Mouse")

    assert product is not None
    assert product[3] == "Mouse"


def test_get_product_not_found_returns_none(fresh_db):
    product = get_product("NonExistent")
    assert product is None



# PYTHONPATH=. pytest -v
# PYTHONPATH=. pytest test/test_unit.py -v