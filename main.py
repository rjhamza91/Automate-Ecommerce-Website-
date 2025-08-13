#Open Site
from navigation import Navigation
#Product Selection
from productselection import ProductSelection
from purchaseorder import PurchasedOrder

#Open website on chrome browser
open_website=Navigation()
driver=open_website.Open_site()

### Add Multiple products by accessing different categories using Inheritance
laptop_select=ProductSelection(driver) #create object and call class
laptop_select.laptops()                #using object access parent class function
laptop_select.add_laptops()            #using object access child class function
laptop_select.go_home(driver)          #using object access child class function

monitor_select=ProductSelection(driver)   #same above
monitor_select.monitors()
monitor_select.add_monitors()
monitor_select.go_home(driver)

Phone_select=ProductSelection(driver)
Phone_select.phones()
Phone_select.add_mobiles()


order_confirm=PurchasedOrder(driver)
order_confirm.place_order()

#driver.quit()




