from pages.SignupPage import SignupPage

def test_register_new_user(driver):
    signup = SignupPage(driver)
    signup.register_user("John", "john@example.com")