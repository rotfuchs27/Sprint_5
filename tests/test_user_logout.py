from locators.locators import MainPageLocators, AuthFormLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By


class TestLogout:

    def test_successful_logout(self, driver, base_url, existing_user):
        driver.get(base_url)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.TAG_NAME, "body")))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Войти')]")))
        # заполняем данные в формe регистрации используя уже существующего пользователя
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(existing_user["email"])
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(existing_user["password"])


        # нажимаем на кнопку войти
        driver.find_element(*AuthFormLocators.LOGIN_BUTTON).click()

        # проверяем что загрузилась главная страница
        WebDriverWait(driver, 5).until(expected_conditions.presence_of_element_located(MainPageLocators.CREATE_AD_BUTTON))

        # нажимаем кнопку выйти
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGOUT_BUTTON)).click()

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.TAG_NAME, "body")))

        # проверяем что отображается кнопка логина

        login_button = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(MainPageLocators.LOGIN_REG_BUTTON))

        assert login_button.is_displayed()


