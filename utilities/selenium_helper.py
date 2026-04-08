from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class SeleniumHelper:

    def __init__(self, driver):
        self.driver = driver

    def get_by_type(self, by):
        by = by.lower()
        if by == "id":
            return By.ID
        elif by == "name":
            return By.NAME
        elif by == "xpath":
            return By.XPATH
        elif by == "css_selector":
            return By.CSS_SELECTOR
        elif by == "class_name":
            return By.CLASS_NAME
        elif by == "link_text":
            return By.LINK_TEXT
        elif by == "partial_link_text":
            return By.PARTIAL_LINK_TEXT
        else:
            raise ValueError("Unsupported locator type")

    def wait_for_presence_of_element(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((self.get_by_type(by), value))
        )

    def wait_for_visibility_of_element(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((self.get_by_type(by), value))
        )

    def wait_for_element_clickable(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((self.get_by_type(by), value))
        )

    def wait_for_presence_all_elements(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located((self.get_by_type(by), value))
        )

    def wait_for_invisibility_of_element(self, by, value, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located((self.get_by_type(by), value))
        )

    def get_title(self):
        return self.driver.title
    