def test_app_title(browser):
    browser.get("http://localhost:8080")
    assert "Купить" in browser.page_source

