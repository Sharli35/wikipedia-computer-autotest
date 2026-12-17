import allure
from data import INFO_PAGE_URL
from pages.base_page import BasePage


class InfoPage(BasePage):
    @allure.step("Открыть инфо-страницу")
    def open_info(self):
        self.open(INFO_PAGE_URL)

    @allure.step("Получить заголовок страницы")
    def get_title(self):
        return self.driver.title
