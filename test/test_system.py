import pytest
import os
from db import DB_PATH
from create_db import create_db


@pytest.fixture
def fresh_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    create_db()
    yield
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)


# Test category module 
def test_category_module_loads(fresh_db):
    import category
    assert category is not None


# Test product module 
def test_product_module_loads(fresh_db):
    import product
    assert product is not None


# Test supplier module
def test_supplier_module_loads(fresh_db):
    import supplier
    assert supplier is not None