import pytest
from pages.productsDropDown import products
from config import account_url


@pytest.mark.order(2)
# @pytest.mark.products
def test_ProductsDropDown(page):
	product_obj = products(page)
	product_obj.clickProductsAllSubMenu(account_url)
	product_obj.actionsPrdcts(account_url)