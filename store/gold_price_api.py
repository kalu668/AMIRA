"""
Live Gold Price API Integration
Fetches real-time gold prices from Gold API
"""

import requests
from django.core.cache import cache
from django.conf import settings
from decimal import Decimal
import logging

logger = logging.getLogger(__name__)


class GoldPriceAPI:
    """
    Integration with Gold API for real-time gold prices
    Free tier: goldapi.io or metals-api.com
    """
    
    # API endpoints (choose one)
    GOLD_API_URL = "https://www.goldapi.io/api/XAU/USD"
    METALS_API_URL = "https://metals-api.com/api/latest"
    
    # Backup: Use free forex API if gold API unavailable
    FOREX_API_URL = "https://api.exchangerate-api.com/v4/latest/XAU"
    
    CACHE_KEY = 'live_gold_price'
    CACHE_TIMEOUT = 300  # 5 minutes
    
    def __init__(self):
        self.api_key = getattr(settings, 'GOLD_API_KEY', '')
        
    def get_live_price(self):
        """
        Get current gold price per troy ounce (USD)
        Returns dict with prices for different karats
        """
        # Check cache first
        cached_price = cache.get(self.CACHE_KEY)
        if cached_price:
            return cached_price
        
        try:
            # Try primary API
            price_data = self._fetch_from_api()
            
            if price_data:
                # Calculate prices for different karats
                prices = self._calculate_karat_prices(price_data['price_per_oz'])
                cache.set(self.CACHE_KEY, prices, self.CACHE_TIMEOUT)
                return prices
                
        except Exception as e:
            logger.error(f"Gold price API error: {e}")
        
        # Return fallback prices if API fails
        return self._get_fallback_prices()
    
    def _fetch_from_api(self):
        """Fetch price from API"""
        
        # Try GoldAPI.io (requires free API key)
        if self.api_key:
            try:
                headers = {
                    'x-access-token': self.api_key,
                    'Content-Type': 'application/json'
                }
                response = requests.get(self.GOLD_API_URL, headers=headers, timeout=5)
                
                if response.status_code == 200:
                    data = response.json()
                    price = data.get('price', 0)
                    return {
                        'price_per_oz': Decimal(str(price)),
                        'timestamp': data.get('timestamp'),
                        'currency': 'USD'
                    }
            except Exception as e:
                logger.warning(f"GoldAPI failed: {e}")
        
        # Try Metals-API (backup)
        try:
            params = {
                'access_key': getattr(settings, 'METALS_API_KEY', ''),
                'base': 'USD',
                'symbols': 'XAU'
            }
            response = requests.get(self.METALS_API_URL, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('success'):
                    # Metals API returns price per gram, convert to oz
                    price_per_gram = data['rates'].get('XAU', 0)
                    price_per_oz = Decimal(str(1 / price_per_gram)) if price_per_gram else Decimal('0')
                    return {
                        'price_per_oz': price_per_oz,
                        'timestamp': data.get('timestamp'),
                        'currency': 'USD'
                    }
        except Exception as e:
            logger.warning(f"MetalsAPI failed: {e}")
        
        # Try free forex API (last resort)
        try:
            response = requests.get(self.FOREX_API_URL, timeout=5)
            if response.status_code == 200:
                data = response.json()
                # This returns rates against gold (XAU)
                usd_rate = data.get('rates', {}).get('USD', 0)
                if usd_rate:
                    price_per_oz = Decimal(str(usd_rate))
                    return {
                        'price_per_oz': price_per_oz,
                        'timestamp': data.get('date'),
                        'currency': 'USD'
                    }
        except Exception as e:
            logger.warning(f"ForexAPI failed: {e}")
        
        return None
    
    def _calculate_karat_prices(self, price_per_oz):
        """
        Calculate prices for different gold karats
        Pure gold (24K) = 100%, 22K = 91.67%, 18K = 75%, etc.
        """
        price_per_gram = price_per_oz / Decimal('31.1035')  # 1 oz = 31.1035 grams
        
        return {
            'price_per_oz': float(price_per_oz),
            'price_per_gram': float(price_per_gram),
            'karats': {
                '24k': {
                    'purity': '99.9%',
                    'price_per_gram': float(price_per_gram * Decimal('0.999')),
                    'price_per_oz': float(price_per_oz * Decimal('0.999'))
                },
                '22k': {
                    'purity': '91.7%',
                    'price_per_gram': float(price_per_gram * Decimal('0.917')),
                    'price_per_oz': float(price_per_oz * Decimal('0.917'))
                },
                '21k': {
                    'purity': '87.5%',
                    'price_per_gram': float(price_per_gram * Decimal('0.875')),
                    'price_per_oz': float(price_per_oz * Decimal('0.875'))
                },
                '18k': {
                    'purity': '75%',
                    'price_per_gram': float(price_per_gram * Decimal('0.750')),
                    'price_per_oz': float(price_per_oz * Decimal('0.750'))
                },
                '14k': {
                    'purity': '58.3%',
                    'price_per_gram': float(price_per_gram * Decimal('0.583')),
                    'price_per_oz': float(price_per_oz * Decimal('0.583'))
                },
                '10k': {
                    'purity': '41.7%',
                    'price_per_gram': float(price_per_gram * Decimal('0.417')),
                    'price_per_oz': float(price_per_oz * Decimal('0.417'))
                }
            },
            'timestamp': cache.get('gold_price_timestamp') or 'Live',
            'currency': 'USD'
        }
    
    def _get_fallback_prices(self):
        """
        Return estimated prices if API is unavailable
        Based on recent averages (update periodically)
        """
        # Fallback: $2,000/oz as baseline (update as needed)
        base_price = Decimal('2000.00')
        return self._calculate_karat_prices(base_price)
    
    def get_price_trend(self):
        """
        Get price trend (up/down) compared to 24h ago
        Returns: {'direction': 'up'/'down', 'change_percent': 1.5}
        """
        current_price = self.get_live_price()['price_per_oz']
        yesterday_price = cache.get('gold_price_24h_ago')
        
        if not yesterday_price:
            # Store current price for future comparison
            cache.set('gold_price_24h_ago', current_price, 86400)  # 24 hours
            return {'direction': 'stable', 'change_percent': 0}
        
        change = ((current_price - yesterday_price) / yesterday_price) * 100
        direction = 'up' if change > 0 else 'down' if change < 0 else 'stable'
        
        return {
            'direction': direction,
            'change_percent': abs(round(change, 2))
        }


def get_current_gold_price():
    """
    Convenience function to get current gold price
    Can be called from views or templates
    """
    api = GoldPriceAPI()
    return api.get_live_price()


def get_gold_price_trend():
    """Get price trend for last 24h"""
    api = GoldPriceAPI()
    return api.get_price_trend()
