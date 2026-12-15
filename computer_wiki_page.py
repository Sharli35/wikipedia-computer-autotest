import os 
from selenium.webdriver import Chrome
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class ComputerWikiPage:
                
                TITLE_HEADING = (By.ID, "firstHeading")
                SEARCH_INPUT = (By.ID, "searchInput")
                
                def __init__(self, driver):
                    self.driver = driver
                    self.url = "file://" + os.path.abspath("computer.html")

                def open(self):
                    self.driver.get(self.url)

                def get_title_text(self):
                                element = self.driver.find_element(*self.TITLE_HEADING)
                                return element.text

                def search(self, query):
                                 field = self.driver.find_element(*self.SEARCH_INPUT)
                                 field.clear()
                                 field.send_keys(query)
                                 field.send_keys(Keys.ENTER)
            