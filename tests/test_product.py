import pytest

from src.product import Product


@pytest.fixture
def product_factory():
    def _make(name="Test product", description="test", price=999.99, quantity=1):
        return Product(name, description, price, quantity)

    return _make


def test_product_initialization(product_factory):
    name = "Samsung Galaxy S23 Ultra"
    description = "256GB, Серый цвет, 200MP камера"
    product = product_factory(name, description, 180000.0, 5)

    assert product.name == name
    assert product.description == description
    assert product.price == 180000.0
    assert product.quantity == 5


def test_product_price_keeps_kopecks(product_factory):
    product = product_factory(price=12345.67)

    assert product.price == 12345.67
    assert isinstance(product.price, float)


def test_product_quantity_is_int(product_factory):
    product = product_factory(quantity=14)

    assert product.quantity == 14
    assert isinstance(product.quantity, int)


def test_products_are_independent(product_factory):
    first = product_factory(name="First", quantity=1)
    second = product_factory(name="Second", quantity=2)

    assert first.name != second.name
    assert first.quantity != second.quantity
