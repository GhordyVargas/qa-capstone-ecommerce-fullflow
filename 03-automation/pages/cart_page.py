from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.cart_items = (By.CLASS_NAME, "cart-item")
        self.discount_input = (By.ID, "discount-code")
        self.apply_discount_btn = (By.ID, "apply-discount")
        self.total_price = (By.CLASS_NAME, "total-price")
        self.checkout_btn = (By.ID, "proceed-checkout")
        
    def open(self):
        """Navigate to cart page"""
        self.driver.get("https://example-ecommerce.com/cart")
        
    def get_cart_items_count(self):
        """Get number of items in cart"""
        items = self.wait.until(EC.presence_of_all_elements_located(self.cart_items))
        return len(items)
        
    def apply_discount_code(self, code):
        """Apply discount code"""
        discount_field = self.wait.until(EC.presence_of_element_located(self.discount_input))
        discount_field.clear()
        discount_field.send_keys(code)
        
        apply_btn = self.wait.until(EC.element_to_be_clickable(self.apply_discount_btn))
        apply_btn.click()
        
    def get_total(self):
        """Get total price"""
        total_element = self.wait.until(EC.visibility_of_element_located(self.total_price))
        return float(total_element.text.replace('$', ''))
        
    def proceed_to_checkout(self):
        """Proceed to checkout"""
        checkout_btn = self.wait.until(EC.element_to_be_clickable(self.checkout_btn))
        checkout_btn.click()
