"""
NOWPayments Crypto Gateway Integration
Supports 150+ cryptocurrencies for global payments
"""
import os
import hashlib
import hmac
import requests
from django.conf import settings


class NOWPaymentsAPI:
    """NOWPayments API wrapper"""
    
    def __init__(self):
        self.api_key = os.getenv('NOWPAYMENTS_API_KEY', '')
        self.ipn_secret = os.getenv('NOWPAYMENTS_IPN_SECRET', '')
        self.base_url = 'https://api.nowpayments.io/v1'
        self.sandbox = os.getenv('NOWPAYMENTS_SANDBOX', 'False') == 'True'
        
        if self.sandbox:
            self.base_url = 'https://api-sandbox.nowpayments.io/v1'
    
    def _headers(self):
        """Get API headers"""
        return {
            'x-api-key': self.api_key,
            'Content-Type': 'application/json'
        }
    
    def get_available_currencies(self):
        """Get list of available cryptocurrencies"""
        try:
            response = requests.get(f'{self.base_url}/currencies', headers=self._headers())
            if response.status_code == 200:
                return response.json().get('currencies', [])
        except Exception as e:
            print(f"Error fetching currencies: {e}")
        return []
    
    def get_minimum_amount(self, currency_from, currency_to='usd'):
        """Get minimum payment amount"""
        try:
            response = requests.get(
                f'{self.base_url}/min-amount',
                params={'currency_from': currency_from, 'currency_to': currency_to},
                headers=self._headers()
            )
            if response.status_code == 200:
                return response.json().get('min_amount')
        except Exception as e:
            print(f"Error fetching minimum amount: {e}")
        return None
    
    def create_payment(self, price_amount, price_currency, pay_currency, order_id, 
                       order_description, ipn_callback_url, success_url, cancel_url):
        """
        Create a new payment
        
        Args:
            price_amount: Amount in fiat (e.g., 100.50)
            price_currency: Fiat currency (e.g., 'usd')
            pay_currency: Crypto currency (e.g., 'btc', 'eth', 'usdttrc20')
            order_id: Your order ID
            order_description: Payment description
            ipn_callback_url: Webhook URL for payment updates
            success_url: Redirect URL on success
            cancel_url: Redirect URL on cancel
        
        Returns:
            dict: Payment details with payment_id and pay_address
        """
        payload = {
            'price_amount': float(price_amount),
            'price_currency': price_currency.lower(),
            'pay_currency': pay_currency.lower(),
            'order_id': str(order_id),
            'order_description': order_description,
            'ipn_callback_url': ipn_callback_url,
            'success_url': success_url,
            'cancel_url': cancel_url
        }
        
        try:
            response = requests.post(
                f'{self.base_url}/payment',
                json=payload,
                headers=self._headers()
            )
            
            if response.status_code == 201:
                return response.json()
            else:
                print(f"Payment creation error: {response.text}")
                return None
        except Exception as e:
            print(f"Error creating payment: {e}")
            return None
    
    def get_payment_status(self, payment_id):
        """Get payment status"""
        try:
            response = requests.get(
                f'{self.base_url}/payment/{payment_id}',
                headers=self._headers()
            )
            if response.status_code == 200:
                return response.json()
        except Exception as e:
            print(f"Error getting payment status: {e}")
        return None
    
    def verify_ipn(self, request_body, received_hmac):
        """Verify IPN callback authenticity"""
        if not self.ipn_secret:
            return True  # Skip verification if no secret set
        
        sorted_data = dict(sorted(request_body.items()))
        json_string = str(sorted_data).replace("'", '"').replace(' ', '')
        
        computed_hmac = hmac.new(
            self.ipn_secret.encode('utf-8'),
            json_string.encode('utf-8'),
            hashlib.sha512
        ).hexdigest()
        
        return hmac.compare_digest(computed_hmac, received_hmac)


# Popular cryptocurrencies for selection
POPULAR_CRYPTOS = [
    {'code': 'btc', 'name': 'Bitcoin', 'symbol': '₿'},
    {'code': 'eth', 'name': 'Ethereum', 'symbol': 'Ξ'},
    {'code': 'usdttrc20', 'name': 'USDT (TRC20)', 'symbol': '₮'},
    {'code': 'usdterc20', 'name': 'USDT (ERC20)', 'symbol': '₮'},
    {'code': 'bnbbsc', 'name': 'BNB (BSC)', 'symbol': 'BNB'},
    {'code': 'ltc', 'name': 'Litecoin', 'symbol': 'Ł'},
    {'code': 'doge', 'name': 'Dogecoin', 'symbol': 'Ð'},
    {'code': 'trx', 'name': 'Tron', 'symbol': 'TRX'},
]
