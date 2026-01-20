from behave import given, when, then
from selenium import webdriver
from pages.home_page import BiliHomePage
import time

@given('I open the Bilibili Homepage')
def step_open(context):
    # 啟動 Chrome
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()
    # 初始化頁面對象
    context.page = BiliHomePage(context.driver)
    # 打開 B站
    context.page.open_url("https://www.bilibili.com/")

@when('I enter keyword "{keyword}" into search box')
def step_input(context, keyword):
    context.page.search(keyword)

@when('I click the search button')
def step_click(context):
    # 點擊動作已經在 search 方法裡做過了，這裡留空即可
    pass

@then('I should see search results in a new window')
def step_check(context):
    # 驗證結果
    assert context.page.is_result_loaded()
    print("✅ 測試通過！成功搜索到視頻！")
    
    # 為了讓您看清楚，我們暫停 3 秒再關閉
    time.sleep(3)
    context.driver.quit()