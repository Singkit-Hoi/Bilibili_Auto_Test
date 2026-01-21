from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class BiliHomePage(BasePage):
    # === 🚀 升級定位器 (XPATH 更穩定) ===
    SEARCH_INPUT = (By.XPATH, "//input[contains(@class, 'nav-search-input')]")
    SEARCH_BTN = (By.XPATH, "//div[contains(@class, 'nav-search-btn')]")
    RESULT_TITLE = (By.XPATH, "//h3[contains(@class, 'bili-video-card__info--tit')]")
    VIDEO_PAGE_TITLE = (By.XPATH, "//h1[contains(@class, 'video-title')]")

    def search(self, keyword):
        self.input_text(self.SEARCH_INPUT, keyword)
        # 等待按鈕加載
        time.sleep(1)
        self.click(self.SEARCH_BTN)

    def is_result_loaded(self):
        self.switch_to_new_window()
        return self.find_element(self.RESULT_TITLE).is_displayed()

    # === ✨ 新增動作：點擊第一個視頻 ===
    def click_first_video(self):
        print(" -> [HomePage] 正在點擊第一個視頻...")
        self.switch_to_new_window()
        self.click(self.RESULT_TITLE)
        self.switch_to_new_window()

    # === ✨ 新增動作：驗證視頻頁 ===
    def is_video_playing(self):
        print(" -> [HomePage] 正在檢查是否進入視頻頁...")
        return self.find_element(self.VIDEO_PAGE_TITLE).is_displayed()