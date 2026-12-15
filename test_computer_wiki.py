import allure
from computer_wiki_page import ComputerWikiPage

@allure.title("Проверка страницы Википедии про компьютеры")
def test_computer_wiki(browser):
    page = ComputerWikiPage(browser)
    page.open()
    assert "Компьютер" in page.get_title_text()
    page.search("Python")
    assert "Python" in browser.title or "Python" in browser.page._source
        
   