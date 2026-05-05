from selenium.webdriver.common.by import By

# локаторы для главной страницы
class MainPageLocators:
    LOGIN_REG_BUTTON = (By.XPATH, "//button[contains(text(), 'Вход и регистрация')]")
    CREATE_AD_BUTTON = (By.XPATH, "//button[contains(text(), 'Разместить объявление')]")
    AVATAR = (By.XPATH, '//*[@class="circleSmall"]')
    USER_NAME = (By.XPATH, '//*[contains(@class,"profileText")]')
    LOGOUT_BUTTON = (By.XPATH, "//button[contains(text(), 'Выйти')]")
    MY_ADS_BLOCK = (By.CSS_SELECTOR, ".my-ads")
    AD_TITLE = (By.XPATH, "//div[@class='card' and .//h2[text()='Тестовое объявление']]//h2")
    BODY_PRESENT = (By.TAG_NAME, "body")

# локаторы для формы авторизации
class AuthFormLocators:
    MODAL_WINDOW = (By.XPATH, "//form[@class='popUp_shell__LuyqR']")
    NO_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Нет аккаунта')]")
    CREATE_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    EMAIL = (By.XPATH, "//input[@name='email']")
    PASSWORD = (By.XPATH, "//input[@name='password']")
    CONFIRM_PASSWORD = (By.NAME, "submitPassword")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".input_span__yWPqB")
    RED_INPUTS = (By.CSS_SELECTOR, ".input_inputError__fLUP9")

# локаторы для формы добавления объявления
class CreateAdFormLocators:
    TITLE_INPUT = (By.XPATH, "//input[@placeholder='Название']")
    DESCRIPTION_INPUT = (By.CSS_SELECTOR, ".textarea_inputDefault__KvlMg")
    PRICE_INPUT = (By.NAME, "price")
    CATEGORY_DROPDOWN = (By.XPATH, "//*[contains(@class,'createListing_inputRow')]//button[contains(@class,'dropDownMenu_arrow')]")
    CATEGORY = (By.XPATH, "//button[span[text()='Садоводство']]")
    CITY_DROPDOWN = (By.XPATH, "(//button[@class='dropDownMenu_arrowDown__pfGL1 dropDownMenu_noDefault__wSKsP'])[2]")
    CITY = (By.XPATH,"//button[span[text()='Екатеринбург']]")
    CONDITION_RADIO = (By.CLASS_NAME,"radioUnput_inputRegular__FbVbr")
    PUBLISH_BUTTON = (By.XPATH, "//button[contains(text(), 'Опубликовать')]")

# локаторы для модальных окон
class ModalLocators:
    MODAL_TITLE = (By.CSS_SELECTOR, "h1.h1")
