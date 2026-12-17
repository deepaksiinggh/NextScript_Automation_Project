from playwright.sync_api import Page


def test_student_panel_launch(page: Page, student_base_url):
    response = page.goto(student_base_url)

    assert response is not None
    assert response.ok