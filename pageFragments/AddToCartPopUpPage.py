from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By

#Classe pour la page Add to cart PopUp
class AddToCartPopUpPage():
    #On récupère le driver
    def __init__(self, driver: WebDriver):
         self.driver = driver
         #Locatorndu bouton view cart
         self.btn_ViewCart= "//*[contains(text(),'View Cart')]"

#Méthode  pour cliquer  sur View cart
    def click_view_Cart(self):
         
         #1.Trouver le boutton
         element = self.driver.find_element(By.XPATH, self.btn_ViewCart)

         #2.Cliquer dessus
         element.click()