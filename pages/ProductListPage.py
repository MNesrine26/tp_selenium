from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

#Classe pour la page liste des produits
class ProductListPage():
    #On récupère le driver
    def __init__(self, driver: WebDriver):
         self.driver = driver
         #Locators
         self.lbl_AvailabilityFilter = "//label[@for='mz-fss-0--1']"
         self.img_ProductItem = "//a[contains (text(),'HP LP3065')]"
#Methode pour cliquer sur le filtre "In stock"
    def clickOn_FilterInStock(self):
         #1.Trouver le filtre
         element = self.driver.find_element(By.XPATH, self.lbl_AvailabilityFilter)
         #2.Cliquer dessus
         element.click()
#Methode pour cliquer sur un produit
    def  select_img_ProductItem(self): 
         #1.Trouver l'image du produit
         element = self.driver.find_element(By.XPATH, self.img_ProductItem)
         #2.Cliquer dessus
         element.click() 

   


