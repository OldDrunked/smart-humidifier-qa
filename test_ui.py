from playwright.sync_api import Page, expect


def test_dashboard(page):
    page.goto("http://127.0.0.1:8000/dashboard")
    # ввод слова normal в поле ввода
    page.fill("#user-input", "normal")
    page.get_by_role("button", name="Проверить").click()
    # проверка что в поле ввода появилось 200 ok
    expect(page.locator("#status-box")).to_have_text("Status: 200")

def test_dashboard_waf_block(page: Page):
    page.goto("http://127.0.0.1:8000/dashboard")
    # ввод sqli в поле ввода
    page.fill("#user-input", "admin OR 1=1-- OR select")
    page.get_by_role("button", name="Проверить").click()
    # проверка что в поле ввода появилось 200 ok
    expect(page.locator("#status-box")).to_have_text("Status: 403")





