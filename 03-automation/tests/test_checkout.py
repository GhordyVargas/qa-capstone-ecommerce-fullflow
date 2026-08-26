import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.home_page import HomePage
from utils.test_data import TestData
from utils.helpers import take_screenshot
import time


class TestCheckoutFlow:
    
    @pytest.fixture(autouse=True)
    def setup(self):
        """Setup before each test"""
        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)
        self.home_page = HomePage(self.driver)
        self.cart_page = CartPage(self.driver)
        self.checkout_page = CheckoutPage(self.driver)
        
    def teardown(self):
        """Cleanup after each test"""
        self.driver.quit()
    
    def test_add_product_to_cart(self):
        """TC-001: Add product to cart"""
        print("\n=== TC-001: Add Product to Cart ===")
        
        # Navigate to homepage
        self.home_page.open()
        
        # Search for product
        self.home_page.search_product(TestData.SEARCH_QUERY)
        
        # Add first product to cart
        self.home_page.add_first_product_to_cart()
        
        # Verify cart count updated
        cart_count = self.home_page.get_cart_count()
        assert cart_count == 1, f"Expected cart count 1, got {cart_count}"
        
        print("✓ Product added to cart successfully")
        
    def test_apply_discount_code(self):
        """TC-002: Apply discount code"""
        print("\n=== TC-002: Apply Discount Code ===")
        
        # Navigate to cart
        self.cart_page.open()
        
        # Add product first
        self.home_page.open()
        self.home_page.search_product(TestData.SEARCH_QUERY)
        self.home_page.add_first_product_to_cart()
        self.cart_page.open()
        
        # Apply discount code
        original_total = self.cart_page.get_total()
        self.cart_page.apply_discount_code(TestData.DISCOUNT_CODE)
        
        # Verify discount applied
        new_total = self.cart_page.get_total()
        assert new_total < original_total, "Discount not applied"
        
        print(f"✓ Discount applied: {original_total} -> {new_total}")
        
    def test_complete_checkout_with_credit_card(self):
        """TC-003: Complete checkout with credit card"""
        print("\n=== TC-003: Complete Checkout with Credit Card ===")
        
        # Setup: Add product to cart
        self.home_page.open()
        self.home_page.search_product(TestData.SEARCH_QUERY)
        self.home_page.add_first_product_to_cart()
        
        # Proceed to checkout
        self.cart_page.proceed_to_checkout()
        
        # Enter shipping info
        self.checkout_page.enter_shipping_info(TestData.SHIPPING_INFO)
        
        # Select shipping method
        self.checkout_page.select_shipping_method("Standard")
        
        # Enter payment info
        self.checkout_page.enter_payment_info(TestData.CREDIT_CARD_INFO)
        
        # Review and place order
        self.checkout_page.review_order()
        self.checkout_page.place_order()
        
        # Verify order confirmation
        confirmation_number = self.checkout_page.get_confirmation_number()
        assert confirmation_number is not None, "Order confirmation not shown"
        
        print(f"✓ Order completed successfully: {confirmation_number}")
        
        # Take screenshot
        take_screenshot(self.driver, "order_confirmation.png")
        
    def test_invalid_payment_card(self):
        """TC-004: Checkout with invalid payment card"""
        print("\n=== TC-004: Invalid Payment Card ===")
        
        # Setup: Go to payment step
        self.home_page.open()
        self.home_page.search_product(TestData.SEARCH_QUERY)
        self.home_page.add_first_product_to_cart()
        self.cart_page.proceed_to_checkout()
        self.checkout_page.enter_shipping_info(TestData.SHIPPING_INFO)
        self.checkout_page.select_shipping_method("Standard")
        
        # Enter invalid card
        self.checkout_page.enter_invalid_card()
        
        # Verify error message
        error_message = self.checkout_page.get_payment_error()
        assert error_message is not None, "No error shown for invalid card"
        
        print(f"✓ Validation error shown: {error_message}")
        
    def test_guest_checkout(self):
        """TC-005: Guest checkout"""
        print("\n=== TC-005: Guest Checkout ===")
        
        # Setup: Add product to cart
        self.home_page.open()
        self.home_page.search_product(TestData.SEARCH_QUERY)
        self.home_page.add_first_product_to_cart()
        
        # Proceed to checkout as guest
        self.cart_page.proceed_to_checkout()
        
        # Enter guest info
        self.checkout_page.enter_guest_info(TestData.GUEST_INFO)
        
        # Complete checkout
        self.checkout_page.select_shipping_method("Standard")
        self.checkout_page.enter_payment_info(TestData.CREDIT_CARD_INFO)
        self.checkout_page.place_order()
        
        # Verify order confirmation
        confirmation_number = self.checkout_page.get_confirmation_number()
        assert confirmation_number is not None, "Guest checkout failed"
        
        print(f"✓ Guest checkout completed: {confirmation_number}")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
