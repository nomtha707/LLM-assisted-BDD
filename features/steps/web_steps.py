from behave import given, when, then
from playwright.sync_api import expect
import time

# --- GIVEN STEPS ---


@given('I am on the login page')
def step_open_login_page(context):
    context.page.goto("https://www.saucedemo.com/")
    time.sleep(1)

# --- WHEN STEPS ---


@when('I enter valid credentials')
def step_enter_valid_credentials(context):
    # Selectors found via inspecting the SauceDemo website
    context.page.fill("#user-name", "standard_user")
    context.page.fill("#password", "secret_sauce")
    time.sleep(1)


@when('I enter invalid credentials')
def step_enter_invalid_credentials(context):
    context.page.fill("#user-name", "locked_out_user")
    context.page.fill("#password", "wrong_password")
    time.sleep(1)


@when('I click the login button')
def step_click_login(context):
    context.page.click("#login-button")
    time.sleep(2)

# --- THEN STEPS ---


@then('I should see the products page')
def step_verify_login_success(context):
    expect(context.page).to_have_url(
        "https://www.saucedemo.com/inventory.html")
    print("TEST PASSED: Logged in successfully!")
    time.sleep(2)  


@then('I should see an error message')
def step_verify_error_message(context):
    expect(context.page.locator("[data-test='error']")).to_be_visible()
