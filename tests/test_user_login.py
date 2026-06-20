from locators.locators import MainPageLocators, AuthFormLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from locators.locators import MainPageLocators, AuthFormLocators
from data import BASE_URL,EMAIL,PASSWORD
class TestLogin:

    def test_successful_login(self, driver):
        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((MainPageLocators.BODY_PRESENT)))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((AuthFormLocators.LOGIN_BUTTON)))

        # заполняем данные в формe регистрации используя уже существующего пользователя
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(EMAIL)
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(PASSWORD)


        # нажимаем на кнопку войти
        driver.find_element(*AuthFormLocators.LOGIN_BUTTON).click()

        # проверяем отображение аватара
        avatar = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(MainPageLocators.AVATAR))
        assert avatar.is_displayed()

        # проверяем отображение имени пользователя
        user_name = driver.find_element(*MainPageLocators.USER_NAME).text
        assert "User." in user_name

