from selenium.webdriver.common.by import By

from page_object.selenium_base import SeleniumBase


class LoginPassPortal(SeleniumBase):
    def __init__(self):
        super().__init__()
        self.center_button = By.CSS_SELECTOR,'.gateway .el-icon-monitor'

    def goto_center_page(self):
        self.click_element(self.find_element_method(self.center_button))

