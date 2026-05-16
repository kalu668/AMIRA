"""
Direct Crypto Wallet Configuration
Customer sends crypto directly to these addresses
"""

# Your Cryptocurrency Wallet Addresses
CRYPTO_WALLETS = {
    'btc': {
        'name': 'Bitcoin',
        'symbol': 'BTC',
        'address': '1Hju8HqMDtAfPzVNbP6k5qVUStuLWsxheX',
        'network': 'Bitcoin Mainnet',
        'icon': '₿',
        'explorer': 'https://blockchain.com/btc/address/',
    },
    'eth': {
        'name': 'Ethereum',
        'symbol': 'ETH',
        'address': '0x678c53a729ba948e98a92ebcf3c7f22ea822f73f',
        'network': 'Ethereum Mainnet (ERC-20)',
        'icon': 'Ξ',
        'explorer': 'https://etherscan.io/address/',
    },
    'usdt_trc20': {
        'name': 'USDT (Tron)',
        'symbol': 'USDT',
        'address': 'TYRGL2Ry35DVvvNvAncwAB2GqrAcYMrTv3',
        'network': 'Tron (TRC-20) - Low Fees!',
        'icon': '₮',
        'explorer': 'https://tronscan.org/#/address/',
        'recommended': True,  # Mark as recommended
    },
    'usdt_erc20': {
        'name': 'USDT (Ethereum)',
        'symbol': 'USDT',
        'address': '0x678c53a729ba948e98a92ebcf3c7f22ea822f73f',
        'network': 'Ethereum (ERC-20)',
        'icon': '₮',
        'explorer': 'https://etherscan.io/address/',
    },
    'bnb_bsc': {
        'name': 'BNB (BSC)',
        'symbol': 'BNB',
        'address': '0x678c53a729ba948e98a92ebcf3c7f22ea822f73f',
        'network': 'Binance Smart Chain (BEP-20)',
        'icon': 'BNB',
        'explorer': 'https://bscscan.com/address/',
    },
    'ton': {
        'name': 'Toncoin',
        'symbol': 'TON',
        'address': 'UQDABqauLfY6hr003dOzwfuX7xDGnaL4ORPh2XsZ04URT58k',
        'network': 'TON Network',
        'icon': '💎',
        'explorer': 'https://tonscan.org/address/',
    },
    'mantle': {
        'name': 'Mantle',
        'symbol': 'MNT',
        'address': '0x678c53a729ba948e98a92ebcf3c7f22ea822f73f',
        'network': 'Mantle Network',
        'icon': '🔷',
        'explorer': 'https://explorer.mantle.xyz/address/',
    },
}


def get_wallet_info(crypto_code):
    """Get wallet information for a specific cryptocurrency"""
    return CRYPTO_WALLETS.get(crypto_code.lower())


def get_all_wallets():
    """Get all available wallets"""
    return CRYPTO_WALLETS


def get_recommended_wallets():
    """Get recommended wallets (low fees)"""
    return {k: v for k, v in CRYPTO_WALLETS.items() if v.get('recommended', False)}


def generate_qr_code_url(address):
    """Generate QR code URL for wallet address"""
    from urllib.parse import quote
    return f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data={quote(address)}"


def get_payment_instructions(crypto_code):
    """Get payment instructions for specific cryptocurrency"""
    wallet = get_wallet_info(crypto_code)
    if not wallet:
        return None
    
    instructions = {
        'btc': [
            'Open your Bitcoin wallet app',
            'Select "Send" or "Transfer"',
            f'Send the exact amount to: {wallet["address"]}',
            'Include transaction fee (recommended: medium priority)',
            'Wait for 1-3 confirmations (~30-60 minutes)',
            'Keep transaction ID for your records',
        ],
        'eth': [
            'Open your Ethereum wallet (MetaMask, Trust Wallet, etc.)',
            'Select "Send ETH"',
            f'Paste recipient address: {wallet["address"]}',
            'Send the exact amount shown',
            'Confirm transaction and pay gas fee',
            'Wait for 12-35 confirmations (~3-5 minutes)',
            'Save transaction hash',
        ],
        'usdt_trc20': [
            '⚡ RECOMMENDED: Low fees (~$1)',
            'Open Trust Wallet or TronLink',
            'Select "USDT (TRC20)"',
            f'Send to: {wallet["address"]}',
            'Transaction fee: ~1 TRX (~$0.10)',
            'Confirmation time: ~3 minutes',
            'Save transaction hash',
        ],
        'usdt_erc20': [
            'Open MetaMask or Trust Wallet',
            'Select "USDT (ERC20)"',
            f'Send to: {wallet["address"]}',
            'Note: Higher gas fees on Ethereum',
            'Wait for confirmations (~5 minutes)',
            'Save transaction hash',
        ],
        'bnb_bsc': [
            'Open Trust Wallet or MetaMask (with BSC network)',
            'Switch to Binance Smart Chain network',
            'Select "Send BNB"',
            f'Send to: {wallet["address"]}',
            'Low fees (~$0.20)',
            'Fast confirmation (~3 seconds)',
            'Save transaction hash',
        ],
        'ton': [
            'Open Tonkeeper or TON Wallet',
            'Select "Send"',
            f'Paste address: {wallet["address"]}',
            'Send exact amount',
            'Very low fees and fast',
            'Save transaction hash',
        ],
        'mantle': [
            'Open MetaMask with Mantle Network',
            'Add Mantle Network if not added',
            f'Send to: {wallet["address"]}',
            'Confirm transaction',
            'Save transaction hash',
        ],
    }
    
    return instructions.get(crypto_code.lower(), [
        f'Send the exact amount to: {wallet["address"]}',
        f'Network: {wallet["network"]}',
        'Save your transaction hash/ID',
        'Contact support with your transaction details',
    ])
