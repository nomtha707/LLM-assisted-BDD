from playwright.sync_api import sync_playwright


def before_all(context):
    # Start Playwright and launch the browser (Headless=False means you will SEE it running)
    context.playwright = sync_playwright().start()
    context.browser = context.playwright.chromium.launch(headless=False)


def after_all(context):
    # Close everything after tests finish
    context.browser.close()
    context.playwright.stop()


def before_scenario(context, scenario):
    # Before every test scenario, open a fresh tab
    context.page = context.browser.new_page()


def after_scenario(context, scenario):
    # Close the tab after the scenario
    context.page.close()
