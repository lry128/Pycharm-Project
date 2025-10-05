from datetime import time
from selenium import webdriver

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from selenium import webdriver
from selenium.webdriver.common.by import By

class Search_Baidu:
    def __init__(self):
        url = 'https://www.baidu.com/'
        self.url = url

        # 解决让浏览器不自动关闭
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        self.browser = webdriver.Chrome(options=options)
        self.browser.get("https://www.baidu.com")
        # 超时时长为10s
        self.wait = WebDriverWait(self.browser, 10)

    def search(self, keyword):
        # 打开百度网页
        self.browser.get(self.url)
        
        # 等待搜索框出现并可交互
        search_input = self.wait.until(
            EC.element_to_be_clickable((By.ID, "chat-textarea"))
        )
        
        # 清空并输入搜索关键字
        search_input.clear()
        search_input.send_keys(keyword)
        search_input.send_keys(Keys.RETURN)
        
        # 等待搜索结果加载
        self.wait.until(
            EC.presence_of_all_elements_located((By.CSS_SELECTOR, "h3 a"))
        )
        
        # 获取搜索结果
        results = self.browser.find_elements(By.CSS_SELECTOR, "h3 a")
        
        with open("search_result.txt", "w", encoding="utf-8") as file:
            for result in results:
                title = result.text.strip()
                link = result.get_attribute("href")
                if title and link:
                    print(f"{title} -> {link}")
                    file.write(f"Title: {title}, link is: {link}\n")

    def tear_down(self):
        self.browser.quit()

if __name__ == "__main__":
    search = Search_Baidu()
    search.search("selenium")
    search.tear_down()