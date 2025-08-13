import time

from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium import webdriver
from selenium.webdriver.common.service import Service

class PurchasedOrder:
     def __init__(self,driver):
         self.driver=driver

     def place_order(self):
         time.sleep(1)
         self.driver.find_element(By.XPATH,"//a[text()='Cart']").click()
         time.sleep(2)
         self.driver.find_element(By.XPATH,"//button[@data-target='#orderModal']").click()
         time.sleep(2)
         self.driver.find_element(By.ID,"name").send_keys("Muhammad Hamza")
         self.driver.find_element(By.ID,'country').send_keys("pakistan")
         self.driver.find_element(By.ID,"city").send_keys('islamabad')
         self.driver.find_element(By.ID,"card").send_keys('1234567898765432')
         self.driver.find_element(By.ID,"month").send_keys('August')
         self.driver.find_element(By.ID,"year").send_keys("2025")
         self.driver.find_element(By.XPATH,"//button[text()='Purchase']").click()
         time.sleep(2)
         confirmation=self.driver.find_element(By.XPATH,"//h2[text()='Thank you for your purchase!']")
         assert confirmation.text
         print("order confirmed",confirmation.text)
         self.driver.find_element(By.XPATH,"//button[text()='OK']").click()
