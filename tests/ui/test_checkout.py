from playwright.sync_api import Page, expect
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
import logging
from faker import Faker

logger = logging.getLogger(__name__)
fake = Faker()


def test_checkout_complete(logged_in_page: Page):
    page = logged_in_page
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    # Step 2: add first item → badge shows 1
    inventory.add_first_item_to_cart()
    expect(inventory.cart_badge).to_have_text("1")

    # Step 3: open cart → URL is /cart.html, 1 item listed
    inventory.open_cart()
    expect(page).to_have_url("/cart.html")
    expect(cart.cart_items).to_have_count(1)

    # Step 4: checkout → step one page
    cart.go_to_checkout()
    expect(page).to_have_url("/checkout-step-one.html")

    # Step 5: fill details + continue → overview page
    checkout.fill_details("John", "Tester", "411001")
    checkout.continue_to_overview()
    expect(page).to_have_url("/checkout-step-two.html")

    # Step 6: finish → order complete 🎉
    checkout.finish()
    expect(page).to_have_url("/checkout-complete.html")
    expect(checkout.complete_header).to_have_text("Thank you for your order!")

# def test_checkout_empty_form_shows_error(logged_in_page: Page):
#     page = logged_in_page
#     inventory = InventoryPage(page)
#     cart = CartPage(page)
#     checkout = CheckoutPage(page)

#     # Step 2: add first item → badge shows 1
#     inventory.add_first_item_to_cart()
#     expect(inventory.cart_badge).to_have_text("1")

#     # Step 3: open cart → URL is /cart.html, 1 item listed
#     inventory.open_cart()
#     expect(page).to_have_url("/cart.html")
#     expect(cart.cart_items).to_have_count(1)

#     # Step 4: checkout → step one page
#     cart.go_to_checkout()
#     expect(page).to_have_url("/checkout-step-one.html")

#     #5. click Continue WITHOUT filling anything
#     checkout.continue_to_overview()
#     expect(page).to_have_url("/checkout-step-one.html")
#     expect(checkout.error_message).to_be_visible()
#     expect(checkout.error_message).to_have_text("Error: First Name is required")


    # 1. create the page objects you need
    # 2. add an item, open the cart, go to checkout
    # 3. click Continue WITHOUT filling anything
    # 4. expect the error message to be visible
    # 5. expect the error to contain "First Name is required"


def test_checkout_empty_form_shows_error(checkout_page_ready: Page):
    checkout = CheckoutPage(checkout_page_ready)
    checkout.continue_to_overview()

    expect(checkout_page_ready).to_have_url("/checkout-step-one.html")
    expect(checkout.error_message).to_have_text("Error: First Name is required")


#faker library can be used to generate random data for testing purposes. For example, you can use it to fill in the checkout form with random names, addresses, and other details. This can help ensure that your tests are robust and can handle a variety of input scenarios.

# from faker import Faker      # 👈 put this at the top with the other imports

# fake = Faker()
# Faker.seed(42)     # 🌱 same seed = same "random" people every run


def test_checkout_with_random_customer(checkout_page_ready):
    page = checkout_page_ready
    checkout = CheckoutPage(page)

    first = fake.first_name()
    last = fake.last_name()
    postal = fake.postcode()
    # print(f"\n🧑 Testing with: {first} {last}, {postal}")   # 👀 so you can see who it used
    logger.info(f"Testing with: {first} {last}, {postal}")

    checkout.fill_details(first, last, postal)
    checkout.continue_to_overview()

    expect(page).to_have_url("/checkout-step-two.html")