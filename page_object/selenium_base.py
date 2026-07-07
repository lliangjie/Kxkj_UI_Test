from utile.log import logger
from selenium.common import TimeoutException, NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait

from config import WaitTimeOut, URL
from utile.get_driver import GetDriver
from selenium.webdriver.support import expected_conditions as EC

class SeleniumBase(GetDriver):
    def __init__(self):
        self.driver = self.get_driver()

    def goto_url(self,url=URL):
        try:
            logger.info(f"正在前往：{url}")
            self.driver.get(url)
        except Exception as e:
            logger.error(e)

    def find_element_method(self,locator):
        # self.driver.find_element(*locator)
        try:
            logger.info(f"正在进行查询操作，查询对象为{locator}")
            element = WebDriverWait(self.driver,WaitTimeOut).until(EC.visibility_of_element_located(locator))
            logger.success(f"成功查询到元素{locator}\n现在进行元素对象返回操作")
            return element
        except TimeoutException as e:
            logger.error(f"进行元素查询时间出现超时异常，查询的元素为{locator}\n报错信息为{e}")
            raise
        except NoSuchElementException  as e:
            logger.error(f"没有找到元素信息，元素信息为{e}")
            raise


    @staticmethod
    def click_element(element):
        element.click()

    @staticmethod
    def send_keys_method(element,date):
            element.clear()
            element.send_keys(date)

if __name__ == '__main__':
    from selenium.webdriver.common.by import By
    sele = SeleniumBase()
    sele.goto_url()
    sele.click_element(sele.find_element_method((By.XPATH,'//div[text()="登录"]')))
    print("点击了登录按钮")
