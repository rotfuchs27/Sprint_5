from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from locators.locators import MainPageLocators, AuthFormLocators
from data import BASE_URL,EMAIL, PASSWORD
from helpers import generate_random_email


class TestRegistration:

    # успешная регистрация
    def test_successful_registration(self, driver):
        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((MainPageLocators.BODY_PRESENT)))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        # нажимаем на кнопку нет аккаунта
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(AuthFormLocators.NO_ACCOUNT_BUTTON)).click()

        email = generate_random_email()
        password = "qwerty123"

        # заполняем данные в формe регистрации
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(email)
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(password)
        driver.find_element(*AuthFormLocators.CONFIRM_PASSWORD).send_keys(password)
        driver.find_element(*AuthFormLocators.CREATE_ACCOUNT_BUTTON).click()

        # проверяем что загрузилась страница регистрации
        WebDriverWait(driver, 3).until(expected_conditions.url_contains("/regiatration"))

        # проверяем отображение аватара
        avatar = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(MainPageLocators.AVATAR))
        assert avatar.is_displayed()

        # проверяем отображение имени пользователя
        user_name = driver.find_element(*MainPageLocators.USER_NAME).text
        assert "User." in user_name

    # попытка регистрации с невалидным email
    def test_registration_invalid_email(self, driver):

        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((MainPageLocators.BODY_PRESENT)))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        # нажимаем на кнопку нет аккаунта
        WebDriverWait(driver, 3).until(expected_conditions.element_to_be_clickable(AuthFormLocators.NO_ACCOUNT_BUTTON)).click()

        # заполняем email в формe регистрации
        driver.find_element(*AuthFormLocators.EMAIL).send_keys('invalid_email')

        driver.find_element(*AuthFormLocators.CREATE_ACCOUNT_BUTTON).click()

        # проверяем, что появилось сообщение об ошибке
        error_message = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(AuthFormLocators.ERROR_MESSAGE))
        assert error_message.is_displayed() is True

        # проверяем, что поля подсвечены красным
        red_inputs = driver.find_elements(*AuthFormLocators.RED_INPUTS)
        assert len(red_inputs) > 0


    # регистрация уже существующего пользователя
    def test_registration_existing_user(self, driver):
        driver.get(BASE_URL)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((MainPageLocators.BODY_PRESENT)))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        # нажимаем на кнопку нет аккаунта
        WebDriverWait(driver, 10).until(
            expected_conditions.element_to_be_clickable(AuthFormLocators.NO_ACCOUNT_BUTTON)).click()

        # заполняем данные в формe регистрации
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(EMAIL)
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(PASSWORD)
        driver.find_element(*AuthFormLocators.CONFIRM_PASSWORD).send_keys(PASSWORD)
        driver.find_element(*AuthFormLocators.CREATE_ACCOUNT_BUTTON).click()

        # проверяем, что появилось сообщение об ошибке
        error_message = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(AuthFormLocators.ERROR_MESSAGE))
        assert error_message.is_displayed() is True


