from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CheckoutPage:
    
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        
        # Locators
        self.shipping_form = (By.ID, "shipping-form")
        self.payment_form = (By.ID, "payment-form")
        self.shipping_method = (By.CSS_SELECTOR, ".shipping-option")
        self.place_order_btn = (By.ID, "place-order")
        self.confirmation_number = (By.CLASS_NAME, "confirmation-number")
        self.payment_error = (By.CLASS_NAME, "payment-error")
        
    def enter_shipping_info(self, info):
        """Enter shipping information"""
        # Fill form fields (simplified for demo)
        name_field = self.wait.until(EC.presence_of_element_located((By.NAME, "name")))
        name_field.send_keys(info['name'])
        
        address_field = self.driver.find_element(By.NAME, "address")
        address_field.send_keys(info['address'])
        
        city_field = self.driver.find_element(By.NAME, "city")
        city_field.send_keys(info['city'])
        
    def select_shipping_method(self, method):
        """Select shipping method"""
        method_option = self.wait.until(EC.element_to_be_clickable(
            (By.XPATH, f"//div[contains(text(), '{method}')]"))
        )
        method_option.click()
        
    def enter_payment_info(self, card_info):
        """Enter payment information"""
        card_number = self.wait.until(EC.presence_of_element_located((By.NAME, "card-number")))
        card_number.send_keys(card_info['number'])
        
        expiry = self.driver.find_element(By.NAME, "expiry")
        expiry.send_keys(card_info['expiry'])
        
        cvv = self.driver.find_element(By.NAME, "cvv")
        cvv.send_keys(card_info['cvv'])
        
    def enter_invalid_card(self):
        """Enter invalid card for negative test"""
        card_number = self.wait.until(EC.presence_of_element_located((By.NAME, "card-number")))
        card_number.send_keys("1234567812345678")  # Invalid format
        
    def get_payment_error(self):
        """Get payment error message"""
        try:
            error_element = self.wait.until(EC.visibility_of_element_located(self.payment_error))
            return error_element.text
        except:
            return None
            
    def review_order(self):
        """Review order before submission"""
        # Scroll to review section
        review_section = self.wait.until(EC.presence_of_element_located((By.ID, "order-review")))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", review_section)
        
    def place_order(self):
        """Place order"""
        place_btn = self.wait.until(EC.element_to_be_clickable(self.place_order_btn))
        place_btn.click()
        
    def get_confirmation_number(self):
        """Get order confirmation number"""
        try:
            conf_element = self.wait.until(EC.visibility_of_element_located(self.confirmation_number))
            return conf_element.text
        except:
            return None
            
    def enter_guest_info(self, guest_info):
        """Enter guest checkout info"""
        email_field = self.wait.until(EC.presence_of_element_located((By.NAME, "email")))
        email_field.send_keys(guest_info['email'])
        
        self.enter_shipping_info(guest_info)
