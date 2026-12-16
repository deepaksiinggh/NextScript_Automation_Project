from playwright.sync_api import Page, expect


def test_browser_launch(page: Page):
    page.goto("https://example.com")

    expect(page).to_have_title("Example Domain")