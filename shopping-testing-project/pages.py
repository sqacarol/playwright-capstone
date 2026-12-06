from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error = page.locator("[data-test='error']")

    def goto(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username: str, password: str):
        self.goto()
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        self.cart_badge = page.locator(".shopping_cart_badge")

    def add_item_by_name(self, name: str):
        card = self.page.locator(".inventory_item", has_text=name)
        card.get_by_role("button", name="Add to cart").click()

    def expect_cart_count(self, count: str):
        expect(self.cart_badge).to_have_text(count)
