from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

#Classe pour la page des produits
class ProductPage():
    #On récupère le driver
    def __init__(self, driver: WebDriver):
         self.driver = driver
         #Locatorndu bouton add to cart
         self.btn_AddToCart= "(//button[@title='Add to Cart'])[2]"

#Méthode  pour cliquer  sur Add to Cart
    def click_add_to_cart(self):
         
         #1.Trouver le boutton
         element = self.driver.find_element(By.XPATH, self.btn_AddToCart)

         #2.Cliquer dessus
         element.click()
         

         
         