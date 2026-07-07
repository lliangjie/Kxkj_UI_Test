from utile.get_base_path import get_base_path
# 浏览器类型
# chrome、edge、firefox
browser_type = "chrome"
# URL路径
URL = "https://data.csg.cn:10447"
# ChromeDriver路径地址
CHROME_DRIVER_PATH = get_base_path('date','driver','chromedriver')
# EdgeDriver路径地址
EDGE_DRIVER_PATH = get_base_path('date','driver','msedgedriver')
# FireFoxDriver路径地址
FIREFOX_DRIVER_PATH = get_base_path('date','driver','geckodriver')
# Chrome浏览器调试配置
DEBUG_ADDRESS = '127.0.0.1:9222'
# 超时时间
WaitTimeOut = 5
# 日志记录地址
LOG_PATH = get_base_path('date','log')
