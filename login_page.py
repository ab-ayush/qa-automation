from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.message = page.locator("#flash")

    def open(self):
        self.page.goto('https://the-internet.herokuapp.com/login')

    def login(self,user,pwd):
        self.username.fill(user)
        self.password.fill(pwd)
        self.login_button.click()