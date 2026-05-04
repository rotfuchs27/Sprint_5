
from locators.locators import MainPageLocators, AuthFormLocators, CreateAdFormLocators, ModalLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait




class TestAdCreation:

    def test_create_ad_unauthorized(self, driver, base_url):
        driver.get(base_url)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.TAG_NAME, "body")))

        # нажимаем кнопку разместить объявление
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)).click()

        # проверяем что появилось модальное окно
        modal_title = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(ModalLocators.MODAL_TITLE))

        # проверяем что выводится запрос об авторизации
        assert "авторизуйтесь" in modal_title.text.lower()



    def test_create_ad_authorized(self, driver, base_url, existing_user):
        driver.get(base_url)

        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located((By.TAG_NAME, "body")))

        # нажимаем на кнопку регистрации
        WebDriverWait(driver, 5).until(
            expected_conditions.element_to_be_clickable(MainPageLocators.LOGIN_REG_BUTTON)).click()

        WebDriverWait(driver, 10).until(
            expected_conditions.presence_of_element_located((By.XPATH, "//button[contains(text(), 'Войти')]")))

        # заполняем данные в формe регистрации используя уже существующего пользователя
        driver.find_element(*AuthFormLocators.EMAIL).send_keys(existing_user["email"])
        driver.find_element(*AuthFormLocators.PASSWORD).send_keys(existing_user["password"])

        # нажимаем на кнопку войти
        driver.find_element(*AuthFormLocators.LOGIN_BUTTON).click()

        WebDriverWait(driver, 10).until(expected_conditions.invisibility_of_element_located(AuthFormLocators.MODAL_WINDOW))

        # проверяем что загрузилась страница пользователя
        WebDriverWait(driver, 10).until(expected_conditions.url_contains("/login"))

        # нажимаем кнопку разместить объявление
        WebDriverWait(driver, 10).until(expected_conditions.element_to_be_clickable(MainPageLocators.CREATE_AD_BUTTON)).click()

        # проверяем что загрузилась страница объявлений
        WebDriverWait(driver, 5).until(expected_conditions.url_contains("/create-lisiting"))

        # заполняем поля объявления
        ad_title = "Тестовое объявление"
        driver.find_element(*CreateAdFormLocators.TITLE_INPUT).send_keys(ad_title)

        description_input = WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(CreateAdFormLocators.DESCRIPTION_INPUT))

        # вводим текст описания через JavaScript - этот кусок мне подсказал AI сразу признаюсь
        driver.execute_script("arguments[0].value = arguments[1];", description_input, "Описание товара")
        driver.execute_script("arguments[0].dispatchEvent(new Event('input', {bubbles: true}));", description_input)

        # вводим цену
        driver.find_element(*CreateAdFormLocators.PRICE_INPUT).send_keys("10")

        # выбираем категорию
        driver.find_element(*CreateAdFormLocators.CATEGORY_DROPDOWN).click()

        driver.find_element(*CreateAdFormLocators.CATEGORY).click()

        # выбираем город
        driver.find_element(*CreateAdFormLocators.CITY_DROPDOWN).click()
        driver.find_element(*CreateAdFormLocators.CITY).click()


        # выбираем состояние товара
        driver.find_element(*CreateAdFormLocators.CONDITION_RADIO).click()

        # публикуем объявление
        driver.find_element(*CreateAdFormLocators.PUBLISH_BUTTON).click()

        # идем в профиль пользователя
        driver.get("https://qa-desk.education-services.ru/profile")

        # проверям отображение добавленного объявления
        WebDriverWait(driver, 10).until(expected_conditions.presence_of_element_located(MainPageLocators.AD_TITLE))

        assert driver.find_element(*MainPageLocators.AD_TITLE).text == 'Тестовое объявление'



