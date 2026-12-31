from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=9000)
    page = browser.new_page()

    # Arrange: open the login page
    page.goto('https://the-internet.herokuapp.com/login')

    # Act: fill the form and click Login
    page.fill('#username', 'tomsmith')
    page.fill('#password', 'SuperSecretPassword!')
    page.click("button[type='submit']")

    # Assert: check the success msg
    msg = page.inner_text('#flash')
    assert "You logged into a secure area!" in msg

    print('Login test passed!')
    # browser.close()