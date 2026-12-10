import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    # Block Google ads and the consent popup
    page.route(
        re.compile(r"(googlesyndication|doubleclick|googleads|adservice|fundingchoices)"),
        lambda route: route.abort(),
    )

    page.goto("https://automationexercise.com/")
    page.get_by_role("link", name="Products").click()
    expect(page).to_have_url(re.compile(r".*/products"))
    page.wait_for_load_state("load")

    # Hover over the first product, then click the overlay's "Add to cart"
    product = page.locator(".product-image-wrapper").first
    product.scroll_into_view_if_needed()
    product.hover()
    overlay_btn = product.locator(".product-overlay .add-to-cart")
    expect(overlay_btn).to_be_visible()
    overlay_btn.click()

    # Wait for the cart popup and close it
    modal = page.locator("#cartModal")
    expect(modal).to_be_visible(timeout=15000)
    modal.get_by_role("button", name="Continue Shopping").click()
    expect(modal).to_be_hidden()
