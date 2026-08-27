from playwright.sync_api import sync_playwright, expect

def test_case_1():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(no_viewport=True)
        page = context.new_page()

        page.goto("https://www.naukri.com/")
        page.get_by_role("textbox", name="Enter skills / designations / companies").fill("QA Automation")
        page.get_by_role("textbox", name="Select experience").click()
        page.get_by_text("4 years", exact=True).click()
        page.get_by_role("textbox", name="Enter location").fill("Gurugram")
        page.get_by_text("Search", exact=True).click()

        page.locator("//label[@for='chk-Hybrid-wfhType-']").click()
        assert "4" in page.locator("div.inside").inner_text()
        first_job_card = page.locator("div.styles_jlc__main__VdwtF").first
        assert "Hybrid - Gurugram" in first_job_card.inner_text()
        expect(page.locator("h1").filter(has_text="Qa Automation Jobs In Gurugram").last).to_be_visible()
        assert "Applied (2)"in  page.locator("//a[normalize-space()='Applied (2)']").inner_text()

        browser.close()