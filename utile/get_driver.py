from utile.log import logger
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service

from config import CHROME_DRIVER_PATH, DEBUG_ADDRESS, WaitTimeOut, browser_type, EDGE_DRIVER_PATH, FIREFOX_DRIVER_PATH


class GetDriver:
    _browser = browser_type
    _driver = None

    @classmethod
    def get_driver(cls):
        try:
            if cls._driver is None:
                if cls._browser == "chrome":
                    chrome_service = Service(executable_path=CHROME_DRIVER_PATH)
                    chrome_options = Options()
                    chrome_options.debugger_address = DEBUG_ADDRESS
                    cls._driver = webdriver.Chrome(service=chrome_service, options=chrome_options)
                elif cls._browser == "edge":
                    edge_service = Service(executable_path=EDGE_DRIVER_PATH)
                    edge_options = Options()
                    edge_options.debugger_address = DEBUG_ADDRESS
                    cls._driver = webdriver.Edge(service=edge_service, options=edge_options)
                elif cls._browser == "firefox":
                    firefox_service = Service(executable_path=FIREFOX_DRIVER_PATH)
                    firefox_options = Options()
                    firefox_options.debugger_address = DEBUG_ADDRESS
                    cls._driver = webdriver.Firefox(service=firefox_service, options=firefox_options)
                else:
                    logger.error(f"未知的浏览器类型: {cls._browser}")
                    cls._lock = False
                    return None
                cls._driver.maximize_window()
                return cls._driver
        except Exception as e:
            logger.error(f"获取驱动异常: {e}")
            cls._lock = False
            return None


    @classmethod
    def quit_driver(cls):
        if cls._driver:
            cls._driver.quit()
            cls._driver = None
