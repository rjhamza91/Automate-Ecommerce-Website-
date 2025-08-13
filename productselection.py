import time
from selenium.webdriver.common.alert import Alert
from selenium.webdriver.common.by import By

#inheritance ,parent class
class ProductCategory:
      def __init__(self,driver):
          self.driver=driver

      def phones(self):
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Phones']").click()
      def laptops(self):
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Laptops']").click()
      def monitors(self):
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Monitors']").click()

#inheritance followed, Child class
class ProductSelection(ProductCategory):
      def __init__(self, driver):
          super().__init__(driver) # Calls ProductCategory,then ProductSelection if we call super()

      def add_mobiles(self):
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Samsung galaxy s6']").click()
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Add to cart']").click()
          time.sleep(1)
          alert = Alert(self.driver)
          alert.accept()

      def add_laptops(self):
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Sony vaio i5']").click()
          time.sleep(1)
          self.driver.find_element(By.XPATH, "//a[text()='Add to cart']").click()
          time.sleep(1)
          alert = Alert(self.driver)
          alert.accept()

      def add_monitors(self):
          time.sleep(1)
          self.driver.find_element(By.XPATH,"//a[text()='Apple monitor 24']").click()
          time.sleep(1)
          self.driver.find_element(By.XPATH, "//a[text()='Add to cart']").click()
          time.sleep(1)
          alert = Alert(self.driver)
          alert.accept()

      def go_home(self,driver):
          time.sleep(1)
          home_url="https://www.demoblaze.com/index.html"
          driver.get(home_url)



