# Generate All Voiceover Files
# For Amira Gold Video Project

$voice = "en-US-AriaNeural"  # Professional, confident female voice
$baseDir = "C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\audio"

Write-Host "=== GENERATING ALL VOICEOVER FILES ===" -ForegroundColor Cyan
Write-Host "Voice: $voice"
Write-Host "Output: $baseDir"
Write-Host ""

# Section 1: Opening (40 seconds)
Write-Host "[1/13] Generating Opening..." -ForegroundColor Yellow
$text1 = "Welcome to Amira Gold, where luxury meets tradition in the world of fine jewelry. For years, we've been handcrafting exquisite gold pieces that capture the essence of elegance and sophistication. From the purest 24-karat gold to stunning contemporary designs, each piece in our collection tells a story of craftsmanship and quality. With over twelve thousand five hundred satisfied customers worldwide and a rating of 4.9 out of 5 stars, Amira Gold has become the trusted choice for those seeking authentic, certified luxury gold jewelry. Let me show you what makes Amira Gold truly special."
python -m edge_tts --voice $voice --text $text1 --write-media "$baseDir\01-opening.mp3"
Write-Host "✓ 01-opening.mp3" -ForegroundColor Green

# Section 2: Product Collections (70 seconds)
Write-Host "[2/13] Generating Product Collections..." -ForegroundColor Yellow
$text2 = "At Amira Gold, we believe every occasion deserves the perfect piece of jewelry. That's why we've carefully curated distinct collections to match your every need. Our Wedding Collection features elegant bridal jewelry designed to make your special day truly unforgettable. Each piece radiates timeless beauty. For the discerning collector, our Luxury Collection showcases exclusive, high-end pieces that epitomize sophistication. Looking for exceptional value? Our On Sale section offers limited-time opportunities on premium gold jewelry you don't want to miss. We haven't forgotten the gentlemen. Our Men's Collection features bold, sophisticated pieces designed specifically for the modern man. And for those who appreciate tradition, our Heritage Collection brings you classic Arabic and Middle Eastern designs that have been treasured for generations. Whether you're shopping for bangles, chains, watches, rings, necklaces, or bracelets, we have something perfect waiting for you. Every category features an extensive range of styles, from classic to contemporary, vintage to minimalist."
python -m edge_tts --voice $voice --text $text2 --write-media "$baseDir\02-collections.mp3"
Write-Host "✓ 02-collections.mp3" -ForegroundColor Green

# Section 3: Product Details (60 seconds)
Write-Host "[3/13] Generating Product Details..." -ForegroundColor Yellow
$text3 = "Let's take a closer look at one of our stunning pieces to show you the level of detail we provide. Each product page features multiple high-resolution images, so you can see every angle and appreciate the intricate craftsmanship. We believe in complete transparency. That's why every listing clearly displays the gold karat - from 24-karat, which is 99.9% pure gold, perfect for investment pieces - down to 14-karat and 10-karat options that offer exceptional durability for everyday wear. You'll see the gold color - whether it's classic yellow gold, elegant white gold, romantic rose gold, or even exclusive options like champagne and tri-color designs. The weight is precisely measured in grams, and we specify the style - whether it's classic, modern, vintage, or luxury. Pricing is always transparent, with any special discounts clearly shown. You'll immediately see if an item is in stock, low stock, or available for pre-order. And thanks to our AI-powered search tags, finding your perfect piece is easier than ever. Every product is categorized and tagged to help you discover exactly what you're looking for."
python -m edge_tts --voice $voice --text $text3 --write-media "$baseDir\03-product-details.mp3"
Write-Host "✓ 03-product-details.mp3" -ForegroundColor Green

# Section 4: Video Showcases (30 seconds)
Write-Host "[4/13] Generating Video Showcases..." -ForegroundColor Yellow
$text4 = "But don't just look at pictures - see our jewelry come to life! Our Video Showcase section lets you watch how our gold pieces truly sparkle and shine in real lighting conditions. There's nothing quite like seeing the way light dances across authentic gold. We're proud to partner with Amira Aldahab on TikTok, where over seven million followers enjoy daily showcases of the latest gold jewelry trends. With more than sixty-three million likes and thousands of videos, you can see real people wearing and loving our jewelry every single day."
python -m edge_tts --voice $voice --text $text4 --write-media "$baseDir\04-video-showcase.mp3"
Write-Host "✓ 04-video-showcase.mp3" -ForegroundColor Green

# Section 5: Shopping Experience (70 seconds)
Write-Host "[5/13] Generating Shopping Experience..." -ForegroundColor Yellow
$text5 = "Shopping at Amira Gold is designed to be effortless and enjoyable. Browse our entire catalog or filter by category to find exactly what you need. Our advanced search helps you narrow down by style, karat, price range, or color. Found something you love but not ready to buy? Simply add it to your Wishlist with one click. Your favorites are saved securely to your account, so you can come back anytime. When you're ready to purchase, adding items to your cart is instant. You'll see a live count of items in your cart at all times, and you can easily update quantities or remove items with just a tap. Need more information about a specific piece? Use our Product Inquiry feature to ask our jewelry experts any questions. You'll get personalized assistance through our live chat support. Everything is designed to give you confidence in your purchase - from detailed descriptions to transparent pricing to instant customer support. Shopping for luxury gold jewelry has never been this easy."
python -m edge_tts --voice $voice --text $text5 --write-media "$baseDir\05-shopping.mp3"
Write-Host "✓ 05-shopping.mp3" -ForegroundColor Green

# Section 6: Checkout Process (50 seconds)
Write-Host "[6/13] Generating Checkout Process..." -ForegroundColor Yellow
$text6 = "Ready to make your purchase? Our checkout process is secure, straightforward, and fast. Enter your shipping information, review your order summary with itemized pricing, and proceed to payment. Here's what makes Amira Gold truly modern: we accept cryptocurrency payments exclusively. That means fast, secure, and global transactions without the hassles of traditional payment methods. We accept Bitcoin, Ethereum, USDT and USDC stablecoins, Binance Coin, Litecoin, and XRP. Crypto payments mean lower fees, faster processing, and complete security for both you and us. Your order is protected every step of the way with encrypted transactions and full purchase insurance. We take your security seriously, so you can shop with complete peace of mind."
python -m edge_tts --voice $voice --text $text6 --write-media "$baseDir\06-checkout.mp3"
Write-Host "✓ 06-checkout.mp3" -ForegroundColor Green

# Section 7: User Account Features (50 seconds)
Write-Host "[7/13] Generating User Account Features..." -ForegroundColor Yellow
$text7 = "Creating an account at Amira Gold gives you access to powerful features that enhance your shopping experience. Your personal dashboard is your command center. Here you can manage your profile, update your information, and keep everything organized. Track all your orders in one place. View your complete order history, check the status of current orders, and see detailed information about every purchase you've made. Your Wishlist syncs across all your devices, so your favorite items are always just a click away. Save multiple shipping addresses for convenience, manage your account security settings, and keep track of all your interactions with us. Everything is designed to make your experience personalized, convenient, and completely under your control. Your account, your way."
python -m edge_tts --voice $voice --text $text7 --write-media "$baseDir\07-accounts.mp3"
Write-Host "✓ 07-accounts.mp3" -ForegroundColor Green

# Section 8: Reviews & Ratings (30 seconds)
Write-Host "[8/13] Generating Reviews & Ratings..." -ForegroundColor Yellow
$text8 = "Don't just take our word for it - hear from our satisfied customers around the world. Every product features genuine customer reviews with star ratings, so you can see what real buyers think about their purchases. Our customers from the UAE, across the GCC region, and internationally share their experiences. From wedding jewelry to investment pieces, from gifts to personal collections, our reviews speak to the quality and authenticity of every item we sell. We're proud that thousands of customers have rated us 4.9 out of 5 stars. Your trust is our greatest achievement."
python -m edge_tts --voice $voice --text $text8 --write-media "$baseDir\08-reviews.mp3"
Write-Host "✓ 08-reviews.mp3" -ForegroundColor Green

# Section 9: Educational Content (50 seconds)
Write-Host "[9/13] Generating Educational Content..." -ForegroundColor Yellow
$text9 = "At Amira Gold, we believe informed customers make the best decisions. That's why we provide comprehensive educational resources. Our Gold Purity Guide explains the differences between 24-karat, 22-karat, 18-karat, and 14-karat gold. You'll learn which purity is best for investment, which is ideal for intricate designs, and which offers the most durability for everyday wear. Wondering about shipping? We deliver locally in the UAE within one to two business days, to GCC countries in three to five days, and internationally in seven to fourteen business days - all with full insurance coverage. Our Jewelry Care Guide shows you how to clean your gold at home, provides daily care tips, and reminds you that we offer free professional cleaning at our stores anytime you need it. Need help with ring sizing? We provide multiple measurement methods and even offer a free ring sizer mailed directly to you. Interested in custom designs? Learn about our four-step custom jewelry creation process, from initial consultation to insured delivery to your door."
python -m edge_tts --voice $voice --text $text9 --write-media "$baseDir\09-educational.mp3"
Write-Host "✓ 09-educational.mp3" -ForegroundColor Green

# Section 10: Customer Support (30 seconds)
Write-Host "[10/13] Generating Customer Support..." -ForegroundColor Yellow
$text10 = "Have questions? We're here to help, twenty-four hours a day, seven days a week. Connect with our jewelry experts instantly through live chat. Get immediate answers, personalized recommendations, and expert guidance right on our website. Prefer email? Reach us at support at amiragold dot trade. We're powered by professional Zoho Mail for reliable, fast responses. Need quick answers on the go? Use our WhatsApp button for convenient mobile communication. Whether you're asking about a specific product, need help with your order, or want jewelry consultation, our dedicated support team is always ready to assist you. Your satisfaction is our priority."
python -m edge_tts --voice $voice --text $text10 --write-media "$baseDir\10-support.mp3"
Write-Host "✓ 10-support.mp3" -ForegroundColor Green

# Section 11: Trust & Security (30 seconds)
Write-Host "[11/13] Generating Trust & Security..." -ForegroundColor Yellow
$text11 = "Your trust matters to us, which is why authenticity and security are at the heart of everything we do. Every piece of Amira Gold jewelry comes with a 100% authentic gold guarantee. We provide proper hallmark stamps indicating karat purity, certificates signed by master jewelers, and lab reports for any pieces with diamonds or gemstones. Need an appraisal for insurance? We include that too. Our lifetime guarantee means if any authenticity test fails, you receive a full refund - no questions asked. Your online security is protected with CSRF protection, secure HTTPS encryption, and industry-standard data protection measures. Quality inspection happens before every delivery, ensuring your piece arrives exactly as promised."
python -m edge_tts --voice $voice --text $text11 --write-media "$baseDir\11-trust.mp3"
Write-Host "✓ 11-trust.mp3" -ForegroundColor Green

# Section 12: Social Proof (30 seconds)
Write-Host "[12/13] Generating Social Proof..." -ForegroundColor Yellow
$text12 = "Join a thriving community of gold jewelry enthusiasts! Our live activity feed shows real-time purchases and product views from customers around the world. See what others are buying and discover trending pieces as they happen. Follow Amira Aldahab on TikTok - with over seven million followers and sixty-three million likes, you'll get daily inspiration, styling tips, and first looks at new arrivals. Connect with us across all social media platforms for exclusive content, special promotions, and to be part of our growing community. Sign up for our newsletter to receive insider updates, special offers, and jewelry care tips delivered straight to your inbox."
python -m edge_tts --voice $voice --text $text12 --write-media "$baseDir\12-social.mp3"
Write-Host "✓ 12-social.mp3" -ForegroundColor Green

# Section 13: Closing (30 seconds)
Write-Host "[13/13] Generating Closing..." -ForegroundColor Yellow
$text13 = "Whether you're searching for the perfect wedding ring, a special gift, an investment piece, or simply want to treat yourself to something extraordinary - Amira Gold is ready to help you find it. Explore our collections, connect with our jewelry experts, or start designing your custom piece today. Visit us at amiragold dot trade, where luxury, authenticity, and exceptional service come together. Amira Gold - Exquisite jewelry, handcrafted with perfection. Your perfect piece is waiting."
python -m edge_tts --voice $voice --text $text13 --write-media "$baseDir\13-closing.mp3"
Write-Host "✓ 13-closing.mp3" -ForegroundColor Green

Write-Host ""
Write-Host "=== VOICEOVER GENERATION COMPLETE ===" -ForegroundColor Green
Write-Host "All 13 audio files created successfully!"
Write-Host "Location: $baseDir"
Write-Host ""
Write-Host "Files generated:"
Get-ChildItem $baseDir -Filter "*.mp3" | Where-Object { $_.Name -match '^\d+' } | Sort-Object Name | ForEach-Object {
    $size = [math]::Round($_.Length / 1KB, 2)
    Write-Host "  ✓ $($_.Name) ($size KB)"
}
