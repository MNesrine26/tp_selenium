from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

#Classe pour la page Checkout
class CheckoutPage():
    #On récupère le driver selénium 
    def __init__(self, driver: WebDriver):
         self.driver = driver

         #Locators

         #1. guest chekout
         self.guest_checkout= "//label[@for='input-account-guest']"
         #2.Formulaire
         self.input_firstname= "//input[@name='firstname']"
         self.input_lastname= "//input[@name='lastname']"
         self.input_email= "//input[@name='email']"
         self.input_telephone= "//input[@name='telephone']"
         self.input_address1= "//input[@name='address_1']"
         self.input_city= "//input[@name='city']"
         self.input_postcode= "//input[@name='postcode']"
         #3.Listes déroulantes
         self.list_country= "//select[@name='country_id']"
         self.list_region= "//select[@name='zone_id']"
         #4.Accept Conditions & terms
         self.case_terms="//*[@for='input-agree']"
         #5."Continue"
         self.btn_continue="//*[@id='button-save']"


#Méthode  pour cliquer  sur checkout
    def click_guest_checkout(self):
        #1.Trouver le boutton
         element = self.driver.find_element(By.XPATH, self.guest_checkout)
         #2.Cliquer dessus
         element.click()

#méthode pour écrire dans First name
    def enter_firstname(self,firstname):
        #1.trouver le champ first name
        element = self.driver.find_element(By.XPATH, self.input_firstname)
        #2.Saisir la valeur du prénom
        element.send_keys(firstname)
#méthode pour écrire dans Last name
    def enter_lastname(self,lastname):
        element = self.driver.find_element(By.XPATH, self.input_lastname)
        element.send_keys(lastname)
#méthode pour écrire dans email
    def enter_email(self,email):
        element = self.driver.find_element(By.XPATH, self.input_email)
        element.send_keys(email)
#méthode pour écrire dans téléphone
    def enter_telephone(self,telephone):
        element = self.driver.find_element(By.XPATH, self.input_telephone)
        element.send_keys(telephone)
#méthode pour écrire dans Address 1
    def enter_address1(self,address1):
        element = self.driver.find_element(By.XPATH, self.input_address1)
        element.send_keys(address1)
#méthode pour &crire dans City
    def enter_city(self,city):
        element = self.driver.find_element(By.XPATH, self.input_city)
        element.send_keys(city)
#méthode pour écrire dans postcode
    def enter_postcode(self,postcode):
        element = self.driver.find_element(By.XPATH, self.input_postcode)
        element.send_keys(postcode)
#méthode pour sélectionner le country
    def select_country(self,country):
        #Trouver la liste déroulante
        element = self.driver.find_element(By.XPATH, self.list_country)
        #choisir une valeur
        select = Select(element)
        #séléctionner le pays par texte visible
        select.select_by_visible_text(country)
#méthode pour sélectionner la région
    def select_region(self,region):
        element = self.driver.find_element(By.XPATH, self.list_region)
        select = Select(element)
        select.select_by_visible_text(region)
#méthode pour conditions & terms
    def click_case_terms(self):
        #1.Trouver le boutton
         element = self.driver.find_element(By.XPATH, self.case_terms)
         #2.Cliquer dessus
         element.click()
#méthode pour continue
    def click_continue(self):
        #1.Trouver le boutton
         element = self.driver.find_element(By.XPATH, self.btn_continue)
         #2.Cliquer dessus
         element.click()



   


         

         