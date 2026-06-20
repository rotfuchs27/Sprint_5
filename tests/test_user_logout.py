from locators.locators import MainPageLocators, AuthFormLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from data import BASE_URL,EMAIL,PASSWORD


class TestLogout:

    def test_successful_logout(self, driver):
        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((MainPageLocators.BODY_PRESENT)))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((AuthFormLocators.LOGIN_BUTTON)))

        # заполняем данные в формe регистрации используя уже существующего пользователя
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(EMAIL)
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(PASSWORD)


        # нажимаем на кнопку войти
        driver.find_element(*AuthFormLocators.LOGIN_BUTTON).click()

        # проверяем что загрузилась главная страница
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(MainPageLocators.CREATE_AD_BUTTON))

        # нажимаем кнопку выйти
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGOUT_BUTTON)).click()

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((MainPageLocators.BODY_PRESENT)))

        # проверяем что отображается кнопка логина

        login_button = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(MainPageLocators.LOGIN_REG_BUTTON))

        assert login_button.is_displayed()


