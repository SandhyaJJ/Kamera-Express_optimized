import pytest
from pages.login import login


@pytest.mark.order(1)
# @pytest.mark.login
def test_login(page):
	loginObj = login(page)
	loginObj.loginToApp()
	