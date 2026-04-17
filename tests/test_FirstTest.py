import sys #geree les chemins Python
import os#maniupuler les chemins/fichiers
import time
import pytest #lancer les test

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..")) # .. on remontepip

from helpers.BaseTest import BaseTest
from pages.HomePage import HomePage
from pageFragments.HeaderPageFragment import HeaderPageFragment
from pages.ProductListPage import ProductListPage
from pages.ProductPage import ProductPage
from pageFragments.AddToCartPopUpPage import AddToCartPopUpPage
from pages.CartPage import CartPage
from pages.CheckoutPage import CheckoutPage


class Test_FirstTest(BaseTest): # héritage

    
    def test_MyFirstTest(self):
        self.open_application() #ouvrir le site graçe à selenium
        home =HomePage(self.driver)#crée un objet pour manipuler la page
        home.is_page_visible("Your Store")# vérifie que 'Your store' est visible sur la page
        
        header = HeaderPageFragment(self.driver)
        header.select_menu()
        header.select_subMenu()


        productList = ProductListPage(self.driver)
        productList.clickOn_FilterInStock()
        productList.select_img_ProductItem()

     
        productPage = ProductPage(self.driver)
        productPage.click_add_to_cart()

        addToCartPopUpPage = AddToCartPopUpPage(self.driver)
        addToCartPopUpPage.click_view_Cart()

        cartPage = CartPage(self.driver)
        cartPage.click_btn_checkout()
        
        checkoutPage = CheckoutPage(self.driver)

        checkoutPage.click_guest_checkout()
        checkoutPage.enter_firstname("Nesrine")
        checkoutPage.enter_lastname("Messrar")
        checkoutPage.enter_email("nesrine@test.com")
        checkoutPage.enter_telephone("0612345678")
        checkoutPage.enter_address1("10 rue de Paris")
        checkoutPage.enter_city("Paris")
        checkoutPage.enter_postcode("75001")
        checkoutPage.select_country("United Kingdom")
        checkoutPage.select_region("Lancashire")
        checkoutPage.click_case_terms()
        checkoutPage.click_continue()

        assert False






        time.sleep(5)
