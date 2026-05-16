# 💰 NOWPayments Wallet Setup Guide
**AMIRA Project - Complete Wallet Configuration**

---

## ✅ Fixes Applied Successfully

1. ✓ **Fixed checkout routing** - Now using views.py with NOWPayments integration
2. ✓ **Added IPN_SECRET placeholder** to .env file
3. ✓ **Verified database migrations** - Payment fields (payment_id, payment_status) exist
4. ✓ **Fixed syntax errors** in views.py

---

## 🔐 Step 1: Get Your NOWPayments IPN Secret

### What is IPN Secret?
The IPN (Instant Payment Notification) secret is a security key used to verify that webhook callbacks are genuinely from NOWPayments, not fake requests.

### How to Get It:
1. **Login** to NOWPayments Dashboard:
   ```
   https://account.nowpayments.io/
   ```

2. **Navigate to Settings** → **API** section

3. **Find "IPN Secret Key"** section
   - If you don't have one, click **"Generate IPN Secret"**
   - Copy the secret key (it looks like: `abc123def456...`)

4. **Add to your .env file**:
   ```env
   NOWPAYMENTS_IPN_SECRET=your_ipn_secret_here
   ```
   Replace `your_ipn_secret_here` with the actual secret key

5. **Save** the .env file

---

## 💳 Step 2: Add Your Crypto Wallet Addresses

### Why You Need This:
NOWPayments needs to know WHERE to send the crypto payments you receive. You must add your wallet addresses for each cryptocurrency you want to accept.

---

### 🪙 **Option A: Use NOWPayments Custody Wallet (Recommended for Beginners)**

If you don't have crypto wallets yet, NOWPayments can hold the funds for you:

1. **Login** to NOWPayments Dashboard
2. Go to **"Settings"** → **"Wallet Settings"**
3. Enable **"NOWPayments Custody"**
4. Your payments will be held by NOWPayments
5. You can withdraw to your bank account or exchange later

**Pros:**
- ✅ No crypto wallet needed
- ✅ Easy to use
- ✅ Can convert to fiat (USD/EUR)
- ✅ Auto-converts crypto to stablecoin

**Cons:**
- ❌ NOWPayments holds your funds
- ❌ Withdrawal fees apply
- ❌ Not truly decentralized

---

### 🪙 **Option B: Use Your Own Crypto Wallets (Advanced)**

For each cryptocurrency you want to accept, you need a wallet address.

#### **Step-by-Step: Add Wallet Addresses**

1. **Login** to NOWPayments Dashboard:
   ```
   https://account.nowpayments.io/
   ```

2. **Navigate to:** Settings → **"Wallet Addresses"**

3. **Add Addresses for Each Crypto:**

   Click **"+ Add Wallet"** and enter:

---

#### **Bitcoin (BTC)**
- **Get a wallet:** Use [Coinbase](https://coinbase.com), [Trust Wallet](https://trustwallet.com), or [Exodus](https://exodus.com)
- **Address format:** `bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjhx0wlh` (starts with `bc1`, `1`, or `3`)
- **Network:** Bitcoin Mainnet
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add BTC address

---

#### **Ethereum (ETH)**
- **Get a wallet:** Use [MetaMask](https://metamask.io), [Trust Wallet](https://trustwallet.com), or [Coinbase Wallet](https://wallet.coinbase.com)
- **Address format:** `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb` (starts with `0x`)
- **Network:** Ethereum Mainnet (ERC-20)
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add ETH address

---

#### **USDT (Tether) - TRC20 (Tron Network) - RECOMMENDED!**
**Why TRC20?** Low fees (~$1), fast transactions, stable value

- **Get a wallet:** Use [Trust Wallet](https://trustwallet.com), [TronLink](https://www.tronlink.org/), or [Binance](https://binance.com)
- **Address format:** `TXYZopYRdj2D9XRtbG411XZZ3kM5VkAeBf` (starts with `T`)
- **Network:** Tron (TRC-20)
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add USDT (TRC20)

---

#### **USDT (Tether) - ERC20 (Ethereum Network)**
**Note:** Higher gas fees than TRC20

- **Get a wallet:** Use [MetaMask](https://metamask.io) or [Trust Wallet](https://trustwallet.com)
- **Address format:** Same as ETH (starts with `0x`)
- **Network:** Ethereum (ERC-20)
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add USDT (ERC20)

---

#### **BNB (Binance Coin) - BSC Network**
- **Get a wallet:** Use [Trust Wallet](https://trustwallet.com) or [MetaMask](https://metamask.io) (with BSC network)
- **Address format:** `0x742d35Cc6634C0532925a3b844Bc9e7595f0bEb` (starts with `0x`)
- **Network:** Binance Smart Chain (BSC)
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add BNB (BSC)

---

#### **Litecoin (LTC)**
- **Get a wallet:** Use [Exodus](https://exodus.com), [Trust Wallet](https://trustwallet.com), or [Coinbase](https://coinbase.com)
- **Address format:** `LaMQk3Y4U7rWmDc8gqYVYqXLFc` (starts with `L` or `M`)
- **Network:** Litecoin Mainnet
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add LTC address

---

#### **Dogecoin (DOGE)**
- **Get a wallet:** Use [Trust Wallet](https://trustwallet.com), [Exodus](https://exodus.com), or [Coinbase](https://coinbase.com)
- **Address format:** `DH5yaieqoZN36fDVciNyRueRGvGLR3mr7L` (starts with `D`)
- **Network:** Dogecoin Mainnet
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add DOGE address

---

#### **Tron (TRX)**
- **Get a wallet:** Use [TronLink](https://www.tronlink.org/) or [Trust Wallet](https://trustwallet.com)
- **Address format:** `TXYZopYRdj2D9XRtbG411XZZ3kM5VkAeBf` (starts with `T`)
- **Network:** Tron Mainnet
- **Enter in NOWPayments:** Settings → Wallet Addresses → Add TRX address

---

## 📝 Step 3: Configure NOWPayments Settings

After adding wallet addresses:

1. **Go to:** Settings → **"Payment Settings"**

2. **Set Minimum Payment Amount:**
   - Example: `$10 USD` (prevents dust payments)
   - Click Save

3. **Enable Auto-Conversion (Optional):**
   - If you want all payments converted to one currency (e.g., USDT)
   - Go to: Settings → "Auto Exchange"
   - Select target currency
   - Enable auto-conversion

4. **Set Up Email Notifications:**
   - Settings → "Notifications"
   - Enable: "Payment Received", "Payment Confirmed"
   - Enter your email

---

## 🔗 Step 4: Register Your Webhook URL

### What is a Webhook?
A webhook is a URL that NOWPayments calls to notify your site when payment status changes (pending → confirmed → finished).

### For Development (localhost):
You CANNOT receive webhooks on localhost. Use one of these solutions:

#### **Option 1: Use ngrok (Easy)**
```bash
# Install ngrok: https://ngrok.com/download
ngrok http 8000

# You'll get a URL like: https://abc123.ngrok.io
# Use this as your webhook URL: https://abc123.ngrok.io/payments/nowpayments/callback/
```

#### **Option 2: Skip webhook testing locally**
- Payments will still work
- But order status won't auto-update
- You'll need to manually check NOWPayments dashboard

---

### For Production:

1. **Deploy your site** to:
   - Render: `https://amiragold.onrender.com`
   - Vercel: `https://amiragold.vercel.app`
   - AWS: `https://amiragold.com`
   - Or your custom domain

2. **Get your production URL**, e.g.:
   ```
   https://amiragold.trade
   ```

3. **Register webhook in NOWPayments:**
   - Login → Settings → **"IPN Settings"**
   - **IPN Callback URL:** `https://amiragold.trade/payments/nowpayments/callback/`
   - Click **"Save"**

4. **Test webhook:**
   - Make a test payment (use sandbox mode)
   - Check if your order status updates automatically

---

## 🧪 Step 5: Test Your Integration

### Enable Sandbox Mode (Test Payments):

1. **In your .env file:**
   ```env
   NOWPAYMENTS_SANDBOX=True
   ```

2. **Restart your Django server:**
   ```bash
   python manage.py runserver
   ```

3. **Make a test purchase:**
   - Add products to cart
   - Go to checkout
   - Select a cryptocurrency (e.g., BTC)
   - Complete the payment flow
   - NOWPayments will show test payment page

4. **Check order status:**
   - Go to your orders page
   - Order should show "Pending" initially
   - In NOWPayments sandbox, you can manually mark payment as "Finished"
   - Your order status should update to "Paid"

---

### Disable Sandbox for Real Payments:

1. **In your .env file:**
   ```env
   NOWPAYMENTS_SANDBOX=False
   ```

2. **Restart your Django server**

3. **Now you're accepting real crypto payments!** 💰

---

## 🎯 Quick Start Checklist

- [ ] 1. Get NOWPayments IPN Secret from dashboard
- [ ] 2. Add `NOWPAYMENTS_IPN_SECRET` to .env file
- [ ] 3. Choose custody wallet OR add your own wallet addresses
- [ ] 4. Configure minimum payment amount in NOWPayments
- [ ] 5. Deploy your site to production
- [ ] 6. Register webhook URL in NOWPayments dashboard
- [ ] 7. Test with sandbox mode first
- [ ] 8. Switch to live mode and start accepting payments!

---

## 🆘 Common Issues

### Issue: "Invalid API Key"
**Solution:** Check that `NOWPAYMENTS_API_KEY` in .env is correct

### Issue: "Webhook not receiving callbacks"
**Solution:** 
- Verify webhook URL is publicly accessible (not localhost)
- Check that URL ends with: `/payments/nowpayments/callback/`
- Verify IPN secret is correct

### Issue: "Payment not showing in dashboard"
**Solution:** You're using sandbox mode. Switch to production API key.

### Issue: "Order status not updating"
**Solution:** 
- Check webhook is registered
- Verify IPN secret is correct
- Check Django logs for webhook errors

---

## 📞 Support

- **NOWPayments Support:** support@nowpayments.io
- **NOWPayments Docs:** https://documenter.getpostman.com/view/7907941/S1a32n38
- **API Status:** https://nowpayments.io/status
- **Live Chat:** Available in NOWPayments dashboard

---

## 🎉 You're Ready!

Once you complete these steps, your AMIRA jewelry store will be able to:

✅ Accept 150+ cryptocurrencies
✅ Receive payments directly to your wallet
✅ Auto-update order status via webhooks
✅ Send confirmation emails to customers
✅ View payment history in NOWPayments dashboard

**Happy selling! 💎🪙**
