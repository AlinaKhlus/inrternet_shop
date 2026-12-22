import pytest

from src.category import Category
from src.product import Product


@pytest.fixture(autouse=True)
def reset_counters():
    Category.category_count = 0
    Category.product_count = 0
    yield


@pytest.fixture
def product_factory():
    def _make(name="Test product", description="test", price=999.99, quantity=1):
        return Product(name, description, price, quantity)

    return _make


@pytest.fixture
def products_list(product_factory):
    return [product_factory(name="Product " + str(i), quantity=i) for i in range(1, 4)]


def test_category_initialization(products_list):
    category = Category("Смартфоны", "описание категории", products_list)

    assert category.name == "Смартфоны"
    assert category.description == "описание категории"
    assert category.products is products_list
    assert isinstance(category.products, list)
    assert all(isinstance(item, Product) for item in category.products)


def test_category_count_starts_at_zero():
    assert Category.category_count == 0


def test_category_count_grows_with_each_category(products_list, product_factory):
    Category("Смартфоны", "описание", products_list)
    assert Category.category_count == 1

    Category("Телевизоры", "описание", [product_factory()])
    assert Category.category_count == 2


def test_category_count_shared_across_instances(products_list, product_factory):
    first = Category("Смартфоны", "описание", products_list)
    second = Category("Телевизоры", "описание", [product_factory()])

    assert first.category_count == 2
    assert second.category_count == 2
    assert Category.category_count == 2


def test_product_count_equals_products_length(products_list, product_factory):
    Category("Смартфоны", "описание", products_list)
    assert Category.product_count == 3

    Category("Телевизоры", "описание", [product_factory()])
    assert Category.product_count == 4


def test_product_count_shared_across_instances(products_list):
    category = Category("Смартфоны", "описание", products_list)

    assert category.product_count == 3
    assert Category.product_count == 3


def test_empty_category_adds_zero_products():
    Category("Пустая категория", "описание", [])

    assert Category.product_count == 0
