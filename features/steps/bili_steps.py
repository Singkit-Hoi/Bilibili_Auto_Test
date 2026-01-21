from behave import given, when, then
from selenium import webdriver
from pages.home_page import BiliHomePage
import time

@given('I open the Bilibili Homepage')
def step_open(context):
    # === 🚀 設置 eager 模式防止卡 ===
    options = webdriver.ChromeOptions()
    options.page_load_strategy = 'eager' 
    
    context.driver = webdriver.Chrome(options=options)
    context.driver.maximize_window()
    
    context.page = BiliHomePage(context.driver)
    context.page.open_url("https://www.bilibili.com/")

@when('I enter keyword "{keyword}" into search box')
def step_input(context, keyword):
    context.page.search(keyword)

@when('I click the search button')
def step_click(context):
    pass

@when('I click the first search result')
def step_click_result(context):
    assert context.page.is_result_loaded()
    context.page.click_first_video()

@then('I should see the video playing page')
def step_check_video(context):
    assert context.page.is_video_playing()
    print("✅ 測試通過！成功進入視頻播放頁！")
    
    # 截圖留念
    context.page.save_screenshot("success_evidence.png")
    
    time.sleep(10)
    context.driver.quit()