from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

#Classe pour la page des produits
class CartPage():
    #On récupère le driver
    def __init__(self, driver: WebDriver):
         self.driver = driver
         #Locatorndu bouton add to car
         self.btn_Checkout= "//*[contains(text(),'Checkout')]"

#Méthode  pour cliquer  sur Add to Cart
    def click_btn_checkout(self):
         
         #1.Trouver le boutton
         element = self.driver.find_element(By.XPATH, self.btn_Checkout)

         #2.Cliquer dessus
         element.click()

    

 