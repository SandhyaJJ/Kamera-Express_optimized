import pytest
from pages.servicesMenu import services
from config import products_Cameras

@pytest.mark.order(5)
def test_toServicesDrpDn(page):
	services_obj = services(page)
	services_obj.clickServices(products_Cameras)