from selenium.webdriver.common.by import By

from page_object.selenium_base import SeleniumBase


class CenterPage(SeleniumBase):
    def __init__(self):
        super().__init__()
        self.data_resource_center = By.XPATH,'//div[text()="数据资源中心"]'
        self.product_development_center = By.XPATH, '//div[text()="产品开发中心"]'
        self.circulation_transaction_center = By.XPATH, '//div[text()="流通交易中心"]'
        self.compliance_regulation_center = By.XPATH, '//div[text()="合规监管中心"]'
        self.operation_service_center = By.XPATH, '//div[text()="运营服务中心"]'
        self.developer_community = By.XPATH, '//div[text()="开发者社区"]'

    def goto_data_resource_center(self):
        """数据资源中心"""
        self.click_element(self.find_element_method(self.data_resource_center))

    def goto_product_development_center(self):
        """产品开发中心"""
        self.click_element(self.find_element_method(self.product_development_center))

    def goto_circulation_transaction_center(self):
        """流通交易中心"""
        self.click_element(self.find_element_method(self.circulation_transaction_center))

    def goto_compliance_regulation_center(self):
        """合规监管中心"""
        self.click_element(self.find_element_method(self.compliance_regulation_center))

    def goto_operation_service_center(self):
        """运营服务中心"""
        self.click_element(self.find_element_method(self.operation_service_center))

    def goto_developer_community(self):
        """开发者社区"""
        self.click_element(self.find_element_method(self.developer_community))
