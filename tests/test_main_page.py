import allure
from pages.main_page import MainPage


@allure.title("Проверка главной страницы")
def test_main_page(browser):
    page = MainPage(browser)
    page.open_main()
    assert page.check_title()
