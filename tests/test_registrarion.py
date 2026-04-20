from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from locators import RegistrationPageLocators, AuthorizationPageLocators
from generators import generate_name, generate_email, valid_password, invalid_password


#тест на успешную регистрацию
def test_successful_registration(driver):
    driver.get('https://stellarburgers.education-services.ru/register')
    name = generate_name()
    email = generate_email()
    password = valid_password()
    driver.find_element(*RegistrationPageLocators.name_input).send_keys(name)
    driver.find_element(*RegistrationPageLocators.email_input).send_keys(email)
    driver.find_element(*RegistrationPageLocators.password_input).send_keys(password)
    driver.find_element(*RegistrationPageLocators.button_registration).click()

    WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))
    
    assert '/login' in driver.current_url


#тест на регистрацию с невалидным паролем
def test_invalid_password(driver):
    driver.get('https://stellarburgers.education-services.ru/register')
    name = generate_name()
    email = generate_email()
    password = invalid_password()
    driver.find_element(*RegistrationPageLocators.name_input).send_keys(name)
    driver.find_element(*RegistrationPageLocators.email_input).send_keys(email)
    driver.find_element(*RegistrationPageLocators.password_input).send_keys(password)
    driver.find_element(*RegistrationPageLocators.button_registration).click()
    
    error = WebDriverWait(driver, 5).until(expected_conditions.visibility_of_element_located(RegistrationPageLocators.error_password))
    
    assert error.text == 'Некорректный пароль'
