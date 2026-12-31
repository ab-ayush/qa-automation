import pytest
from playwright.sync_api import Page
from login_page import LoginPage

@pytest.fixture
def login_page(page: Page):
    lp=LoginPage(page)
    lp.open()
    return lp

@pytest.mark.smoke
@pytest.mark.ui
def test_valid_login(login_page):
    login_page.login("tomsmith", "SuperSecretPassword!")
    assert "You logged into a secure area!" in login_page.message.inner_text()

@pytest.mark.login
@pytest.mark.ui
@pytest.mark.parametrize("username, password, expected", [
    ("ayush", "12345", "Your username is invalid!"),
    ("tomsmith", "wrongpassword", "Your password is invalid!"),
    ("", "", "Your username is invalid!"),
    ("tomsmith", "", "Your password is invalid!"),
])
def test_invalid_login(login_page, username, password, expected):
    login_page.login(username, password)
    assert expected in login_page.message.inner_text()