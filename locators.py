from selenium.webdriver.common.by import By

#главная страница
class MainPageLocators:
    button_authorization = (By.XPATH, ".//button[text()='Войти в аккаунт']") # Кнопка «Войти в аккаунт»
    button_personal_account = (By.XPATH,".//p[text()='Личный Кабинет']") # Кнопка «Личный Кабинет»
    button_constructor = (By.XPATH, ".//p[text()='Конструктор']") # Кнопка «Конструктор»
    button_order_feed = (By.XPATH, ".//p[text()='Лента Заказов']") # Кнопка «Лента Заказов»
    button_bread = (By.XPATH, ".//span[text()='Булки']/parent::div") # Кнопка «Булки»
    button_sauces = (By.XPATH, ".//span[text()='Соусы']/parent::div") # Кнопка «Соусы»
    button_toppings = (By.XPATH, ".//span[text()='Начинки']/parent::div") # Кнопка «Начинки»
    button_place_order = (By.XPATH, ".//butoon[text()='Оформить заказ']") # Кнопка «Оформить заказ»


#страница авторизации
class AuthorizationPageLocators:
    email_input = (By.XPATH, ".//label[text()='Email']/following-sibling::input") # Поле «Email» 
    password_input = (By.XPATH, ".//label[text()='Пароль']/following-sibling::input") # Поле «Пароль»  
    button_login = (By.XPATH, ".//button[text()='Войти']") # Кнопка «Войти» 
    button_registration = (By.XPATH, ".//a[text()='Зарегистрироваться']") # Кнопка «Зарегистрироваться»
    button_restore_password = (By.XPATH, ".//a[text()='Восстановить пароль']") # Кнопка «Восстановить пароль»


#страница регистрации
class RegistrationPageLocators:
    name_input = (By.XPATH, ".//label[.='Имя']/following-sibling::input") # Поле «Имя» 
    email_input = (By.XPATH, ".//label[.='Email']/following-sibling::input") # Поле «Email» 
    password_input = (By.NAME, "Пароль") # Поле «Пароль»  
    button_registration = (By.XPATH, ".//button[text()='Зарегистрироваться']") # Кнопка «Зарегистрироваться»
    button_login = (By.XPATH, ".//a[text()='Войти']") # Кнопка «Войти»
    error_password = (By.XPATH, ".//p[text()='Некорректный пароль']") # Ошибка «Некорректный пароль»
    

#страница восстановления пароля
class PasswordRecoveryPageLocators:
    button_login = (By.XPATH, ".//a[text()='Войти']")  # Кнопка «Войти»


#личный кабинет
class ProfilePageLocators:
    button_exit = (By.XPATH, ".//button[text()='Выход']") # Кнопка «Выход» 
    button_profile = (By.XPATH, ".//a[text()='Профиль']") # Кнопка «Профиль» 
    button_constructor = (By.XPATH, ".//p[text()='Конструктор']") # Кнопка «Конструктор» 
    logo = (By.CLASS_NAME, "AppHeader_header__logo__2D0X2") # Логотип