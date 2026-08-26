class TestData:
    """Centralized test data for automation"""
    
    # Search data
    SEARCH_QUERY = "laptop"
    
    # Discount code
    DISCOUNT_CODE = "SAVE10"
    
    # Shipping info
    SHIPPING_INFO = {
        'name': 'Test User',
        'address': '123 Test Street',
        'city': 'Test City',
        'zip': '12345',
        'country': 'Test Country'
    }
    
    # Guest checkout info
    GUEST_INFO = {
        'email': 'guest@test.com',
        'name': 'Guest User',
        'address': '456 Guest Avenue',
        'city': 'Guest City',
        'zip': '67890',
        'country': 'Guest Country'
    }
    
    # Credit card info (test cards only)
    CREDIT_CARD_INFO = {
        'number': '4111111111111111',  # Visa test card
        'expiry': '12/28',
        'cvv': '123'
    }
