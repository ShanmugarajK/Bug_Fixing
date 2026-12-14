import logging
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LOGGER = logging.getLogger(__name__)

class GoogleSearchPage:
    URL = "https://www.google.com"
    SEARCH_BOX = (By.NAME, "q")

    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self):
        LOGGER.info("Opening Google")
        self.driver.get(self.URL)

    def search(self, query):
        LOGGER.info("Searching Google for: %s", query)
        search_box = self.wait.until(EC.element_to_be_clickable(self.SEARCH_BOX))
        search_box.clear()
        search_box.send_keys(query)
        search_box.submit()
        self.wait.until(
            lambda driver: query.lower() in driver.title.lower()
            or "/sorry/" in driver.current_url
        )

    def get_title(self):
        return self.driver.title
