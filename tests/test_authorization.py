from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions 
from locators import MainPageLocators, RegistrationPageLocators, PasswordRecoveryPageLocators, AuthorizationPageLocators
from data import USER_FOR_AUTH
from urls import URL


#функция авторизации
def login_user(driver):
    driver.find_element(*AuthorizationPageLocators.email_input).send_keys(USER_FOR_AUTH['email'])
    driver.find_element(*AuthorizationPageLocators.password_input).send_keys(USER_FOR_AUTH['password'])
    driver.find_element(*AuthorizationPageLocators.button_login).click()


class TestAuthorization:

    #тест на авторизацию через кнопку «Войти в аккаунт» на главной странице
    def test_login_button_authorization(self, driver):
        driver.get(URL.BASE_URL)
        driver.find_element(*MainPageLocators.button_authorization).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))
    
        login_user(driver)
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL.BASE_URL))

        assert driver.current_url == URL.BASE_URL


    #тест на авторизацию через кнопку «Личный кабинет» на главной странице
    def test_login_button_personal_account(self, driver):
        driver.get(URL.BASE_URL)
        driver.find_element(*MainPageLocators.button_personal_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

        login_user(driver)
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL.BASE_URL))

        assert driver.current_url == URL.BASE_URL


    #тест на авторизацию через кнопку «Войти» в форме регистрации
    def test_login_in_registration_page(self, driver):
        driver.get(URL. REGISTER_URL)
        driver.find_element(*RegistrationPageLocators.button_login).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

        login_user(driver)
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL.BASE_URL))

        assert driver.current_url == URL.BASE_URL


    #тест на авторизацию через кнопку «Войти» в форме восстановления пароля
    def test_login_in_recovery_password_page(self, driver):
        driver.get(URL.FORGOT_PASSWORD_URL)
        driver.find_element(*PasswordRecoveryPageLocators.button_login).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

        login_user(driver)
        WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL.BASE_URL))

        assert driver.current_url == URL.BASE_URL
    