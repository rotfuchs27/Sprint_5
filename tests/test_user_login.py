from locators.locators import MainPageLocators, AuthFormLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By

class TestLogin:

    def test_successful_login(self, driver, base_url, existing_user):
        driver.get(base_url)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.TAG_NAME, "body")))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 5).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Войти')]")))

        # заполняем данные в формe регистрации используя уже существующего пользователя
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(existing_user["email"])
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(existing_user["password"])


        # нажимаем на кнопку войти
        driver.find_element(*AuthFormLocators.LOGIN_BUTTON).click()

        # проверяем отображение аватара
        avatar = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(MainPageLocators.AVATAR))
        assert avatar.is_displayed()

        # проверяем отображение имени пользователя
        user_name = driver.find_element(*MainPageLocators.USER_NAME).text
        assert "User." in user_name

