import logging
from selenium import webdriver
from selenium.common.exceptions import TimeoutException, WebDriverException
from pages.google_search_page import GoogleSearchPage

def configure_logging():
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler("automation.log", encoding="utf-8")],
    )

def main():
    configure_logging()
    logger = logging.getLogger(__name__)
    driver = webdriver.Chrome()
    try:
        page = GoogleSearchPage(driver)
        page.open()
        page.search("Python Selenium")
        if "/sorry/" in driver.current_url:
            logger.warning("Google displayed an automated-traffic challenge.")
            return
        print(page.get_title())
    except (TimeoutException, WebDriverException) as exc:
        logger.exception("Google search automation failed: %s", exc)
        raise
    finally:
        driver.quit()
        logger.info("Browser session closed.")

if __name__ == "__main__":
    main()
