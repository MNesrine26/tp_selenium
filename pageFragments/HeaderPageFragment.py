
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains


# Classe qui représente le header (menu du haut)
class HeaderPageFragment:

# Constructeur : on récupère le driver
    def __init__(self, driver: WebDriver):
        self.driver = driver
# Locators (éléments de la page)
        self.menu = "//span[contains(text(),'Mega Menu')]" # le menu principal
        self.subMenu = "//*[contains(@title, 'Power bank')]" # le sous-menu

# Méthode pour faire un hover sur Mega Menu

    def select_menu(self):
# 1. Trouver l'élément Mega Menu
        c_menu = self.driver.find_element(By.XPATH, self.menu)
# 2. Faire un hover (passer la souris dessus)
        actions = ActionChains(self.driver)
        actions.move_to_element(c_menu).perform()

# Méthode pour cliquer sur le sous-menu

    def select_subMenu(self):
# 1. Trouver le sous-menu
        c_subMenu = self.driver.find_element(By.XPATH, self.subMenu)
# 2. Cliquer dessus
        c_subMenu.click()