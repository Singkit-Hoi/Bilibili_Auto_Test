from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        # Bilibili 元素加載較慢，我們給它 10 秒耐心
        self.wait = WebDriverWait(driver, 10)

    def open_url(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        # 智能等待：直到元素出現才去抓，防止報錯
        return self.wait.until(EC.presence_of_element_located(locator))

    def input_text(self, locator, text):
        el = self.find_element(locator)
        el.clear()
        el.send_keys(text)

    def click(self, locator):
        self.find_element(locator).click()

    def switch_to_new_window(self):
        """關鍵：切換到最新打開的窗口（因為 Bilibili 搜索會彈新標籤頁）"""
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[-1])