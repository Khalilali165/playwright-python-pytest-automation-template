import pytest
from pages.login_page import LoginPage

@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize("username,password,error", [
    ("", "", "Username is required"),
    ("standard_user", "", "Password is required"),
    ("invalid_user", "wrong_password", "Username and password do not match"),
])
def test_login_validation(page, username, password, error):
    login = LoginPage(page)
    login.open()
    login.login(username, password)
    login.expect_error(error)
