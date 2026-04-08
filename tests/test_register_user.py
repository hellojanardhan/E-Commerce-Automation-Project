from pages.SignupPage import SignupPage

def test_register_existing_user(driver):
    signup = SignupPage(driver)
    signup.register_user("jhon", "jhon@gmail.com")

    error = signup.get_email_exists_error()
    assert "already exist" in signup.get_email_error_text()
    