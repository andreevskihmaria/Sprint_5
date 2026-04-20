from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from locators import MainPageLocators, RegistrationPageLocators, PasswordRecoveryPageLocators, AuthorizationPageLocators


#функция авторизации
def login_user(driver, user_for_auth):
    driver.find_element(*AuthorizationPageLocators.email_input).send_keys(user_for_auth['email'])
    driver.find_element(*AuthorizationPageLocators.password_input).send_keys(user_for_auth['password'])
    driver.find_element(*AuthorizationPageLocators.button_login).click()


#тест на авторизацию через кнопку «Войти в аккаунт» на главной странице
def test_login_button_authorization(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru')
    driver.find_element(*MainPageLocators.button_authorization).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))
    
    login_user(driver,user_for_auth)
    WebDriverWait(driver, 5).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/'))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'


#тест на авторизацию через кнопку «Личный кабинет» на главной странице
def test_login_button_personal_account(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru')
    driver.find_element(*MainPageLocators.button_personal_account).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

    login_user(driver,user_for_auth)
    WebDriverWait(driver, 5).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/'))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'


#тест на авторизацию через кнопку «Войти» в форме регистрации
def test_login_in_registration_page(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru/register')
    driver.find_element(*RegistrationPageLocators.button_login).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

    login_user(driver,user_for_auth)
    WebDriverWait(driver, 5).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/'))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'


#тест на авторизацию через кнопку «Войти» в форме восстановления пароля
def test_login_in_recovery_password_page(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru/forgot-password')
    driver.find_element(*PasswordRecoveryPageLocators.button_login).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

    login_user(driver,user_for_auth)
    WebDriverWait(driver, 5).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/'))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'
    