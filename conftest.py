import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Run tests in headless mode")


@pytest.fixture
def driver(request):
    chrome_options = Options()
    
    if request.config.getoption("--headless"):
        chrome_options.add_argument("--headless=new")
        
    chrome_options.add_argument("--start-maximized")
    chrome_options.add_argument("--disable-notifications")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(options=chrome_options)
    
    # Still call maximize in case non-headless
    if not request.config.getoption("--headless"):
        driver.maximize_window()
        
    driver.implicitly_wait(5)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")
        if driver:
            try:
                os.makedirs("screenshots", exist_ok=True)
                file_name = os.path.join("screenshots", f"{item.name}.png")
                driver.save_screenshot(file_name)
            except Exception as e:
                print(f"Failed to take screenshot: {e}")
