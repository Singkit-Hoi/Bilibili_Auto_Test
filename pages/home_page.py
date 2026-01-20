from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class BiliHomePage(BasePage):
    # === 核心定位器 (根據 Bilibili 網頁源碼分析得出) ===
    # 搜索框
    SEARCH_INPUT = (By.CLASS_NAME, "nav-search-input")
    # 搜索按鈕
    SEARCH_BTN = (By.CLASS_NAME, "nav-search-btn")
    # 結果頁的視頻標題 (用來驗證是否成功)
    RESULT_TITLE = (By.CLASS_NAME, "bili-video-card__info--tit")

    def search(self, keyword):
        """執行搜索動作"""
        self.input_text(self.SEARCH_INPUT, keyword)
        self.click(self.SEARCH_BTN)

    def is_result_loaded(self):
        """驗證結果"""
        # 1. 關鍵步驟：切換到新窗口！
        self.switch_to_new_window()
        # 2. 檢查結果頁有沒有視頻標題
        return self.find_element(self.RESULT_TITLE).is_displayed()