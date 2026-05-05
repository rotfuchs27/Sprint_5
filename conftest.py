import pytest
from selenium import webdriver


# фикстура создания и закрытия драйвера
@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()





