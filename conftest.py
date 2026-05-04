import pytest
from selenium import webdriver


# фикстура создания и закрытия драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()


# фикстура с базовым url сервиса
@pytest.fixture
def base_url():
    return "https://qa-desk.education-services.ru/"


# фикстура существующего пользователя
@pytest.fixture
def existing_user():
    return {
        "email": "test_user@user.com",
        "password": "qwerty123",
        "name": "User."
    }
