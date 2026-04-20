from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from locators import ProfilePageLocators, MainPageLocators, AuthorizationPageLocators


#функция авторизации
def login_user(driver, user_for_auth):
    driver.find_element(*AuthorizationPageLocators.email_input).send_keys(user_for_auth['email'])
    driver.find_element(*AuthorizationPageLocators.password_input).send_keys(user_for_auth['password'])
    driver.find_element(*AuthorizationPageLocators.button_login).click()
    WebDriverWait(driver, 5).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/'))


#функция авторизации и перехода в личный кабинет
def transfer_personal_account(driver, user_for_auth):
    login_user(driver, user_for_auth)
    driver.find_element(*MainPageLocators.button_personal_account).click()

    WebDriverWait(driver, 5).until(expected_conditions.url_to_be('https://stellarburgers.education-services.ru/account/profile'))
    

#тест на переход в личный кабинет по клику на «Личный кабинет»
def test_click_personal_account(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru/login')

    login_user(driver, user_for_auth)

    driver.find_element(*MainPageLocators.button_personal_account).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(ProfilePageLocators.button_profile))

    assert '/profile' in driver.current_url


#тест на переход из личного кабинета в конструктор по клику на «Конструктор»
def test_click_constructor(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru/login')

    transfer_personal_account(driver, user_for_auth)

    driver.find_element(*ProfilePageLocators.button_constructor).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.button_bread))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'



#тест на переход из личного кабинета в конструктор по клику на логотип
def test_click_logo(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru/login')

    transfer_personal_account(driver, user_for_auth)

    driver.find_element(*ProfilePageLocators.logo).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(MainPageLocators.button_bread))

    assert driver.current_url == 'https://stellarburgers.education-services.ru/'


#тест на выход из аккаунта по кнопке «Выйти» в личном кабинете
def test_click_exit(driver, user_for_auth):
    driver.get('https://stellarburgers.education-services.ru/login')

    transfer_personal_account(driver, user_for_auth)

    driver.find_element(*ProfilePageLocators.button_exit).click()
    WebDriverWait(driver, 3).until(expected_conditions.visibility_of_element_located(AuthorizationPageLocators.button_login))

    assert '/login' in driver.current_url
