from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import ProfilePageLocators, MainPageLocators, AuthorizationPageLocators
from data import USER_FOR_AUTH
from urls import URL

#функция авторизации
def login_user(driver):
    driver.find_element(*AuthorizationPageLocators.email_input).send_keys(USER_FOR_AUTH['email'])
    driver.find_element(*AuthorizationPageLocators.password_input).send_keys(USER_FOR_AUTH['password'])
    driver.find_element(*AuthorizationPageLocators.button_login).click()
    WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL.BASE_URL))



#функция авторизации и перехода в личный кабинет
def transfer_personal_account(driver):
    login_user(driver)
    driver.find_element(*MainPageLocators.button_personal_account).click()

    WebDriverWait(driver, 5).until(expected_conditions.url_to_be(URL.PROFILE_URL))
    

class TestNavigation:

    #тест на переход в личный кабинет по клику на «Личный кабинет»
    def test_click_personal_account(self, driver):
        driver.get(URL.LOGIN_URL)

        login_user(driver)

        driver.find_element(*MainPageLocators.button_personal_account).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ProfilePageLocators.button_profile))

        assert '/profile' in driver.current_url


    #тест на переход из личного кабинета в конструктор по клику на «Конструктор»
    def test_click_constructor(self, driver):
        driver.get(URL.LOGIN_URL)

        transfer_personal_account(driver)

        driver.find_element(*ProfilePageLocators.button_constructor).click()
      
        assert driver.current_url == URL.BASE_URL



    #тест на переход из личного кабинета в конструктор по клику на логотип
    def test_click_logo(self, driver):
        driver.get(URL.LOGIN_URL)

        transfer_personal_account(driver)

        driver.find_element(*ProfilePageLocators.logo).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.button_bread))

        assert driver.current_url == URL.BASE_URL


    #тест на выход из аккаунта по кнопке «Выйти» в личном кабинете
    def test_click_exit(self, driver):
        driver.get(URL.LOGIN_URL)

        transfer_personal_account(driver)

        driver.find_element(*ProfilePageLocators.button_exit).click()
        WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

        assert '/login' in driver.current_url
