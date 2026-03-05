import pytest
from pages.inspirationDrpDn import inspiration
from config import account_url

@pytest.mark.order(4)
# @pytest.mark.inspiration
def test_toInspirationDrpDn(page):
	toInspiration_obj = inspiration(page)
	toInspiration_obj.clickInsprtAllSubMenu(account_url)