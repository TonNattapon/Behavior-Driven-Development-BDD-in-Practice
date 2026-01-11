from behave import given, when, then, register_type
from playwright.sync_api import expect
import parse

# Register a custom type that can match empty strings
@parse.with_pattern(r'.*')
def parse_nullable_string(text):
    return text

register_type(NullableString=parse_nullable_string)

@given('the user is logged in and on the checkout information page')
def step_impl(context):
    # 1. Go to Login
    context.page.goto("https://www.saucedemo.com/")
    
    # 2. Perform Login (Standard User)
    context.page.fill("#user-name", "standard_user")
    context.page.fill("#password", "secret_sauce")
    context.page.click("#login-button")
    
    # 3. Add item to cart (Need item to checkout)
    context.page.click("#add-to-cart-sauce-labs-backpack")
    
    # 4. Go to Cart
    context.page.click(".shopping_cart_link")
    
    # 5. Click Checkout
    context.page.click("#checkout")
    
    # Verify we are on the right page
    expect(context.page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

@when('the user enters "{value:NullableString}" as first name')
def step_enter_firstname(context, value):
    context.page.fill("#first-name", value)

@when('the user enters "{value:NullableString}" as last name')
def step_enter_lastname(context, value):
    context.page.fill("#last-name", value)

@when('the user enters "{value:NullableString}" as postal code')
def step_enter_postal(context, value):
    context.page.fill("#postal-code", value)

@when('the user clicks continue')
def step_click_continue(context):
    context.page.click("#continue")

@then('the user should be redirected to the overview page')
def step_verify_redirect(context):
    expect(context.page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")

@then('an error message "{error_msg}" should be displayed')
def step_verify_error(context, error_msg):
    # Locator หา Error Message
    error_locator = context.page.locator("[data-test='error']")
    expect(error_locator).to_contain_text(error_msg)