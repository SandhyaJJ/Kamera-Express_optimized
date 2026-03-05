import pytest
from pages.toNoticeDrpDn import toNotice
from config import account_url

@pytest.mark.order(3)
# @pytest.mark.toNotice
def test_toNoticeDrpDn(page):
	toNotice_obj = toNotice(page)
	toNotice_obj.clickNoticeAllSubMenu(account_url) 
	toNotice_obj.allBrandsNotice(account_url)