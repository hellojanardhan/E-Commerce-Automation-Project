import pytest
from config.uri import HomePage
from utilities import setup

@pytest.fixture(scope="function")
def driver():
    driver_instance = setup.create_driver()  # call your create_driver function
    driver_instance.get(HomePage.BASE_URL)
    yield driver_instance
    driver_instance.quit()
    