import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name=" Cart").click()
    page.get_by_role("link", name="here").click()
    page.locator("div:nth-child(4) > .product-image-wrapper > .single-products > .product-overlay > .overlay-content > .btn").click()
    page.locator("#cartModal").click()
    page.get_by_role("button", name="Continue Shopping").click()
    page.get_by_role("link", name=" Cart").click()
    page.get_by_role("cell", name="").locator("a").click()