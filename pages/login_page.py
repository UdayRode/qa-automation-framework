from playwright.sync_api import Page

import logging

logger = logging.getLogger(__name__)    # 📓 this file's own diary

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")
        self.error_message = page.locator('[data-test="error"]')   # 👈 NEW

    def open(self):
        self.page.goto("/")

    def login(self, username, password):
        logger.info(f"Logging in as {username}")
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()