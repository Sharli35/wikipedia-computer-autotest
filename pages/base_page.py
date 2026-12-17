from abc import ABC, abstractmethod
import allure


class BasePage(ABC):
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Открыть страницу {url}")
    def open(self, url):
        self.driver.get(url)

    @abstractmethod
    def get_title(self):
        pass
