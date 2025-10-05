import time

from selenium import webdriver
from selenium.webdriver.common.by import By

def test():
    # 解决让浏览器不自动关闭
    options = webdriver.ChromeOptions()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    driver.get("https://www.baidu.com")
    # 定位
    driver.find_element(By.XPATH, "//textarea[@id='chat-textarea'and class='chat-input-textarea chat-input-scroll-style']").send_keys("nba")

test()