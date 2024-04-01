import pytest
from selenium import webdriver


@pytest.fixture
def chrome_driver():
    # Setup Chrome WebDriver
    driver = webdriver.Chrome()
    yield driver  # Provide the WebDriver instance to the test
    driver.quit()  # Teardown - close the WebDriver instance after the test


def test_links(chrome_driver):
    chrome_driver.get("https://www.example.com")

    # Verify that the title of the page is "Example Domain"
    assert chrome_driver.title == "Example Domain", "Page title doesn't match expected"

    # Find all elements on the page
    elements = chrome_driver.find_elements("xpath", "//a")

    # Check if any element has an href attribute and print them
    href_links = [element.get_attribute("href") for element in elements if element.get_attribute("href")]
    if href_links:
        print("Found the following href links:")
        for href_link in href_links:
            print(href_link)
            if "iana.org" in href_link:
                break
        else:
            pytest.fail("No href links containing 'iana.org' found on the page.")
    else:
        pytest.fail("No href links found on the page.")


def test_version(chrome_driver):
    capabilities = chrome_driver.capabilities
    browser_version = capabilities.get('browserVersion')
    if browser_version:
        print("Browser Version:", browser_version)
    else:
        pytest.fail("Browser version not found in capabilities.")
