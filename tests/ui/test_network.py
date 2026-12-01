from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_shop_works_without_images(page: Page):
    page.route("**/*.{png,jpg,jpeg,svg}", lambda route: route.abort())

    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("/inventory.html")


def test_fake_fruit_list(page: Page):
    def send_fake_fruits(route):
        route.fulfill(json=[{"name": "Mango", "id": 1}])

    page.route("**/api/v1/fruits", send_fake_fruits)
    page.goto("https://demo.playwright.dev/api-mocking")

    expect(page.get_by_text("Mango")).to_be_visible()

def test_add_fruit_to_real_list(page: Page):
    def add_a_fruit(route):
        response = route.fetch()                      # 1. ask the REAL server
        fruits = response.json()                      # 2. read its answer
        fruits.append({"name": "Dragon Fruit", "id": 999})   # 3. add our fruit
        route.fulfill(response=response, json=fruits) # 4. pass it on, changed

    page.route("**/api/v1/fruits", add_a_fruit)
    page.goto("https://demo.playwright.dev/api-mocking")

    expect(page.get_by_text("Dragon Fruit")).to_be_visible()   # our fake one
    expect(page.get_by_text("Strawberry")).to_be_visible()     # a real one


# def test_server_crash(page: Page):
#     page.route("**/api/v1/fruits", lambda route: route.fulfill(status=500))
#     page.goto("https://demo.playwright.dev/api-mocking")

#     expect(page.get_by_text("Strawberry")).not_to_be_visible()
#     expect(page.get_by_text("Something went wrong")).to_be_visible()

#also i can mark this as known bug by using xfail
import pytest

@pytest.mark.xfail(reason="BUG: no error message shown when server fails")
def test_server_crash(page: Page):
    page.route("**/api/v1/fruits", lambda route: route.fulfill(status=500))
    page.goto("https://demo.playwright.dev/api-mocking")

    expect(page.get_by_text("Strawberry")).not_to_be_visible()
    expect(page.get_by_text("Something went wrong")).to_be_visible()

def test_page_loads_fruits_from_server(page: Page):
    with page.expect_response("**/api/v1/fruits") as response_info:
        page.goto("https://demo.playwright.dev/api-mocking")

    response = response_info.value
    assert response.status == 200
    assert len(response.json()) > 0