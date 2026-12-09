import pytest
from playwright.sync_api import expect
from pages.login_page import LoginPage
import os
from dotenv import load_dotenv
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
import yaml

load_dotenv()

@pytest.fixture #scope = how long the fixture lives:
def user():
    print("\n🔧 Creating user...")
    return {"name": "Uday", "age": 25}

@pytest.fixture
def fake_browser():
    print("\n🟢 Opening browser")     # setup (before the test)
    yield "chrome"                    # ⏸️ test runs here
    print("\n🔴 Closing browser")     # cleanup (after the test)




# @pytest.fixture
# def logged_in_page(page):
#     # 1. go to "/"
#     # 2. fill username
#     # 3. fill password
#     # 4. click Login
#     # 5. return page
#     page.goto("/")
#     page.get_by_placeholder("Username").fill("standard_user")
#     page.get_by_placeholder("Password").fill("secret_sauce")
#     page.get_by_role("button", name="Login").click()
#     expect(page).to_have_url("/inventory.html")
#     expect(page.get_by_text("Products")).to_be_visible()
#     return page

# @pytest.fixture
# def logged_in_page(page):
#     login_page = LoginPage(page)                                                    # 1. call the chef
#     login_page.open()                                                               # 2. open the login page
#     # login_page.login("standard_user", "secret_sauce")                             # 3. log in
#     login_page.login(os.getenv("SAUCE_USERNAME"), os.getenv("SAUCE_PASSWORD"))  
#     expect(page).to_have_url("/inventory.html")                                     # 4. make sure it worked
#     return page                                                                     # 5. serve the dish 🍽️


@pytest.fixture
def logged_in_page(new_context, auth_state):
    context = new_context(storage_state=auth_state)   # 🎟️ open a window WITH the saved login
    page = context.new_page()
    page.goto("/inventory.html")                      # go straight in, no login screen!
    return page


@pytest.fixture(scope="session")
def auth_state(browser, base_url, tmp_path_factory):
    state_file = tmp_path_factory.mktemp("auth") / "state.json"   # 📁 a private folder per worker
    context = browser.new_context(base_url=base_url)
    page = context.new_page()
    login_page = LoginPage(page)
    login_page.open()
    login_page.login(os.getenv("SAUCE_USERNAME"), os.getenv("SAUCE_PASSWORD"))
    expect(page).to_have_url("/inventory.html")

    context.storage_state(path=state_file)
    context.close()
    return state_file


@pytest.fixture
def checkout_page_ready(logged_in_page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_first_item_to_cart()
    inventory.open_cart()
    CartPage(logged_in_page).go_to_checkout()
    expect(logged_in_page).to_have_url("/checkout-step-one.html")
    return logged_in_page


# #code for reading the environment from command line and yaml file
# def pytest_addoption(parser):
#     parser.addoption("--env", default="qa", help="qa or staging")   # 🆕 new command option


@pytest.fixture(scope="session")
def env_config(request):
    env = request.config.getoption("--env")              # 👂 read what you typed
    with open("config/environments.yaml") as f:
        all_envs = yaml.safe_load(f)                     # 📖 read the YAML file
    return all_envs[env]                                 # 🎯 pick that environment


@pytest.fixture(scope="session")
def base_url(env_config):
    return env_config["base_url"]                        # 🔁 replaces the one in pyproject

def pytest_addoption(parser):
    parser.addoption("--env", default="qa", choices=["qa", "staging"], help="qa or staging")