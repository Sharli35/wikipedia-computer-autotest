import allure
from pages.info_page import InfoPage


@allure.title("Проверка инфо-страницы")
def test_info_page(browser):
    page = InfoPage(browser)
    page.open_info()
    assert page.get_title() is not None
