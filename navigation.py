from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.chrome.service import Service



class Navigation:
    def Open_site(self):
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        driver.get("https://www.demoblaze.com/index.html")
        driver.maximize_window()
        driver.implicitly_wait(1000)
        return driver


