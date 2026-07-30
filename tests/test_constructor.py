from locators import MainPageLocators
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from urls import URL

class TestConstructor:

    #тест на переход в раздел «Соусы»
    def test_open_sauces_section(self, driver):
        driver.get(URL.BASE_URL)
    
        driver.find_element(*MainPageLocators.button_sauces).click()
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(MainPageLocators.button_sauces, 'class', 'tab_tab_type_current'))

        class_name = driver.find_element(*MainPageLocators.button_sauces).get_attribute('class')

        assert 'tab_tab_type_current' in class_name


    #тест на переход в раздел «Начинки»
    def test_open_toppings_section(self, driver):
        driver.get(URL.BASE_URL)

        driver.find_element(*MainPageLocators.button_toppings).click()
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(MainPageLocators.button_toppings, 'class', 'tab_tab_type_current'))
    
        class_name = driver.find_element(*MainPageLocators.button_toppings).get_attribute('class')

        assert 'tab_tab_type_current' in class_name


    #тест на переход в раздел «Булки»
    def test_open_bread_section(self, driver):
        driver.get(URL.BASE_URL)
        driver.find_element(*MainPageLocators.button_toppings).click()
        WebDriverWait(driver, 3).until(expected_conditions.text_to_be_present_in_element_attribute(MainPageLocators.button_toppings, 'class', 'tab_tab_type_current'))

        driver.find_element(*MainPageLocators.button_bread).click()
        WebDriverWait(driver,3).until(expected_conditions.text_to_be_present_in_element_attribute(MainPageLocators.button_bread, 'class', 'tab_tab_type_current'))
    
        class_name = driver.find_element(*MainPageLocators.button_bread).get_attribute('class')

        assert 'tab_tab_type_current' in class_name
