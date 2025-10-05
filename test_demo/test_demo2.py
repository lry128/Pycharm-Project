from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy

# # 创建options对象
# options = UiAutomator2Options()
# # 将原desired_caps中的配置项逐一添加到options中
# options.set_capability("platformName", "Android")# 手机系统
# options.set_capability("platformVersion", "9")# 自己手机系统版本，在设置-关于手机-系统版本可查看
# options.set_capability("deviceName", "00ca11dc") # 手机序列号
# options.set_capability("appPackage", "com.taobao.taobao")
# options.set_capability("appActivity", "com.taobao.tao.welcome.Welcome") # 淘宝包名(手机确保有淘宝app)
# options.set_capability("noReset", True)
#
# # 连接Appium服务器，传入options参数
# driver = webdriver.Remote('http://localhost:4723/wd/hub', options=options)
#
# driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, 'new UiSelector().textcontains("我的")')
#
