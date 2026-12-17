import allure
from data import BASE_PAGE_URL, TITLE_MAIN_PAGE
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть главную страницу")
    def open_main(self):
        self.open(BASE_PAGE_URL)

    @allure.step("Получить заголовок страницы")
    def get_title(self):
        return self.driver.title

    @allure.step("Проверить заголовок")
    def check_title(self):
        return TITLE_MAIN_PAGE in self.get_title()
