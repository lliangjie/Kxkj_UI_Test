from page_object.Space_Portal.login_pass_portal_page import LoginPassPortal
from page_object.Space_Portal.space_portal_page import SpacePortal
from page_object.center_page.cneter_page import CenterPage
from page_object.selenium_base import SeleniumBase


class TestNewProduct:

    def setup_class(self):
        self.base = SeleniumBase()
        self.goto_login = SpacePortal()
        self.portal = LoginPassPortal()
        self.center = CenterPage()
        self.base.goto_url()

    def test_new_product(self):
        self.goto_login.goto_login_page()
        self.portal.goto_center_page()
        self.center.goto_circulation_transaction_center()
