from selenium import webdriver
from selenium.webdriver.firefox.options import Options

def create_driver():
    options = Options()
    options.headless = False
    options.accept_insecure_certs = True

    # Set preferences directly via options
    options.set_preference("dom.webnotifications.enabled", False)

    driver = webdriver.Firefox(options=options)
    return driver