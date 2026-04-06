from utilities.selenium_helper import SeleniumHelper
from config.uri import HomePage

class SignupPage:
    def __init__(self , driver):
        self.driver = driver
        self.selenium_helper = SeleniumHelper(driver)

    # HomePage 
    def verify_home_page_title(self):
        actual_title = self.selenium_helper.get_title()
        assert actual_title in HomePage.home_page_title

    def find_signup_login_btn(self):
        return self.selenium_helper.wait_for_element_clickable("xpath" , HomePage.signup_login_button)
    
    def click_on_signup_login_btn(self):
        signup_login_btn = self.find_signup_login_btn()
        signup_login_btn.click()

    def verify_signup_page_title(self):
        actual_title = selenium_helper.get_title()
        assert actual_title in HomePage.home_page_title

    def find_name_input(self):
        return self.selenium_helper.wait_for_presence_of_element("xpath" , HomePage.name)
    
    def enter_name(self):
        name = self.find_name_input()
        self.send_keys(name)
    
    def find_email_input(self):
        return self.selenium_helper.wait_for_presence_of_element("xpath" , HomePage.email)
    
    def enter_email(self):
        email = self.find_email_input()
        self.send_keys(email)

    def find_signup_btn(self):
        return self.selenium_helper.wait_for_element_clickable("xpaht" , HomePage.signup_button)
    
    def click_on_signup_btn(self):
        signup_btn = find_signup_btn()
        signup_btn.click()
    
    def register_user(self, name, email):
        self.verify_home_page_title()
        self.click_on_signup_login_btn()
        # self.verify_signup_page_title()
        # self.enter_name(name)
        # self.enter_email(email)
        # self.click_on_signup_btn()
