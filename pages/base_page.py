import os
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open_url(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def input_text(self, locator, text):
        el = self.find_element(locator)
        el.clear()
        el.send_keys(text)

    def click(self, locator):
        self.find_element(locator).click()

    def switch_to_new_window(self):
        """切換到最新打開的窗口"""
        handles = self.driver.window_handles
        self.driver.switch_to.window(handles[-1])

    # === ✨ 新增功能：截圖 ===
    def save_screenshot(self, name):
        if not os.path.exists("screenshots"):
            os.mkdir("screenshots")
        path = os.path.join("screenshots", name)
        self.driver.save_screenshot(path)
        print(f"   📸 已截圖保存: {path}")