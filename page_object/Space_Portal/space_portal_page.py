from selenium.webdriver.common.by import By

from page_object.selenium_base import SeleniumBase


class SpacePortal(SeleniumBase):
    def __init__(self):
        super().__init__()
        self.login_button = By.XPATH,'//div[text()="登录"]'
        self.register_button = By.XPATH,'//div[text()="注册"]'
        self.center_page = By.XPATH,'//div[text()="服务平台"]'

    def goto(self):
        self.goto_url()

    def goto_login_page(self):
        self.click_element(self.find_element_method(self.login_button))

    def goto_register_page(self):
        self.click_element(self.find_element_method(self.register_button))

    def goto_center_paper(self):
        self.click_element(self.find_element_method(self.center_page))