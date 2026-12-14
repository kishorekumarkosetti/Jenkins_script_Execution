import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    #pytest modified code
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name=" Products").click()
    page.locator("#accordian div").filter(has_text="Men").nth(3).click()
    page.get_by_role("heading", name=" Men").click()
    page.get_by_role("link", name=" Men").click()
    page.get_by_role("link", name="Tshirts").click()
