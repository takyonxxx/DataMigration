import unittest
from selenium import webdriver


class TestWebApplication(unittest.TestCase):
    def setUp(self):
        # Create an instance of the Chrome WebDriver
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()  # Maximize the browser window

    def test_if_has_link(self):
        # Open the web application
        self.driver.get("https://www.example.com")

        # Verify that the title of the page is "Example Domain"
        self.assertEqual(self.driver.title, "Example Domain", "Page title doesn't match expected")

        # Find all elements on the page
        elements = self.driver.find_elements("xpath", "//a")

        # Check if any element has an href attribute and print them
        href_links = [element.get_attribute("href") for element in elements if element.get_attribute("href")]
        if href_links:
            print("Found the following href links:")
            for href_link in href_links:
                print(href_link)
                if "iana.org" in href_link:
                    break
            else:
                self.fail("No href links containing 'iana.org' found on the page.")
        else:
            self.fail("No href links found on the page.")

    def tearDown(self):
        # Close the browser window
        self.driver.quit()


def test_unittest():
    # Create a test suite
    test_suite = unittest.TestLoader().loadTestsFromTestCase(TestWebApplication)
    # Run the test suite
    test_result = unittest.TextTestRunner().run(test_suite)
    # Check if the test was successful
    if test_result.wasSuccessful():
        print("Tests passed successfully!")
    else:
        print("Tests failed!")
