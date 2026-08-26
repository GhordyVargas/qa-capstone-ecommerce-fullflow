from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.search_box = (By.ID, "search-input")
        self.products = (By.CLASS_NAME, "product-item")
        self.add_to_cart_btn = (By.CSS_SELECTOR, ".add-to-cart-btn")
        self.cart_count = (By.ID, "cart-count")
        
    def open(self):
        """Navigate to homepage"""
        self.driver.get("https://example-ecommerce.com")
        
    def search_product(self, query):
        """Search for product"""
        search_field = self.wait.until(EC.presence_of_element_located(self.search_box))
        search_field.clear()
        search_field.send_keys(query)
        search_field.submit()
        
    def add_first_product_to_cart(self):
        """Add first product in search results to cart"""
        first_product = self.wait.until(EC.element_to_be_clickable(
            (By.CSS_SELECTOR, f"{self.products[1]} {self.add_to_cart_btn[1]}"))
        )
        first_product.click()
        
    def get_cart_count(self):
        """Get cart item count"""
        count_element = self.wait.until(EC.visibility_of_element_located(self.cart_count))
        return int(count_element.text)
