from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://parcel-pulse-and-pilots.lovable.app/drivers")

    button = page.get_by_role("button", name="Browser Driver")
    button.click()
    page.wait_for_timeout(3000)

    button = page.get_by_role("button", name="+ Add Driver")
    button.click()
    page.wait_for_timeout(3000)

    First_name = page.locator("[id='driver-firstName']")
    First_name.fill("John")
    page.wait_for_timeout(3000)

    Last_name = page.locator("[id='driver-lastName']")
    Last_name.fill("Doe")
    page.wait_for_timeout(3000)

    Licence = page.locator("[id='driver-license']")
    Licence.fill("1234567")
    page.wait_for_timeout(3000)

    page.get_by_role("Checkbox", name='North').click()
    page.wait_for_timeout(3000)

    page.get_by_role("radio", name='day delivery only').click()
    page.wait_for_timeout(3000)


    select_dropdown = page.locator("[id='driver-availability']")
    select_dropdown.select_option("On Delivery")
    page.wait_for_timeout(3000)

    save_driver_button = page.locator("[id='driver-save']")
    save_driver_button.click()
    page.wait_for_timeout(3000)


    browser.close()