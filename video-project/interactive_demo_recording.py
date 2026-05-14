"""
Interactive Website Demo Recording - Real User Simulation
Shows actual interaction: clicking products, adding to cart, browsing, etc.
"""
import asyncio
import random
from playwright.async_api import async_playwright
from obswebsocket import obsws, requests as obs_requests

# Configuration
WEBSITE_URL = "https://amiragold.trade/"
OBS_HOST = "172.20.10.2"
OBS_PORT = 4455
OBS_PASSWORD = "cToeBjfmldLVbIME"

# Interactive demo sections
DEMO_SECTIONS = [
    {
        "id": "01-homepage-intro",
        "name": "Homepage & Brand Introduction",
        "duration": 45,
        "script": """
        - Start on homepage
        - Let hero carousel auto-rotate (3 slides)
        - Scroll down slowly to show featured collections
        """
    },
    {
        "id": "02-browse-wedding",
        "name": "Browse Wedding Collection",
        "duration": 60,
        "script": """
        - Click "Wedding" collection
        - Scroll through products
        - Hover over 2-3 products to show quick view
        - Click on one product to see details
        """
    },
    {
        "id": "03-product-details",
        "name": "Product Details & Images",
        "duration": 55,
        "script": """
        - View product images (click through gallery)
        - Scroll to see specifications
        - Show price, karat, weight
        - Click "Add to Cart"
        """
    },
    {
        "id": "04-continue-shopping",
        "name": "Continue Shopping - Browse More",
        "duration": 50,
        "script": """
        - Go back to collections
        - Click "Luxury Collection"
        - Browse products
        - Click another product
        - Add to cart
        """
    },
    {
        "id": "05-view-cart",
        "name": "View Shopping Cart",
        "duration": 45,
        "script": """
        - Click cart icon
        - Show items in cart
        - Update quantity (increase/decrease)
        - View cart total
        """
    },
    {
        "id": "06-checkout-process",
        "name": "Checkout Demo",
        "duration": 60,
        "script": """
        - Click "Proceed to Checkout"
        - Show checkout form fields
        - Scroll through shipping options
        - Show payment methods
        - (Don't actually complete - just demo)
        """
    },
    {
        "id": "07-search-feature",
        "name": "Search Functionality",
        "duration": 40,
        "script": """
        - Click search bar
        - Type "gold necklace"
        - Show search results
        - Filter by price/karat
        """
    },
    {
        "id": "08-account-features",
        "name": "Account & Wishlist",
        "duration": 50,
        "script": """
        - Click account icon
        - Show "Create Account" / "Login" options
        - Click wishlist heart on a product
        - View wishlist
        """
    },
    {
        "id": "09-customer-reviews",
        "name": "Customer Reviews",
        "duration": 45,
        "script": """
        - Scroll to reviews section on product page
        - Show star ratings
        - Read 2-3 customer reviews
        - Show verified purchase badges
        """
    },
    {
        "id": "10-social-media",
        "name": "Social Media Integration",
        "duration": 40,
        "script": """
        - Scroll to TikTok gallery
        - Click to play a video
        - Show social media links
        - Display follower counts
        """
    },
    {
        "id": "11-footer-info",
        "name": "Footer & Trust Badges",
        "duration": 35,
        "script": """
        - Scroll to footer
        - Show payment methods
        - Display security badges
        - Show customer service info
        """
    },
    {
        "id": "12-mobile-view",
        "name": "Mobile Experience",
        "duration": 45,
        "script": """
        - Resize to mobile viewport
        - Show hamburger menu
        - Navigate mobile version
        - Show mobile cart
        """
    },
    {
        "id": "13-final-cta",
        "name": "Final Call-to-Action",
        "duration": 30,
        "script": """
        - Return to homepage
        - Highlight "Shop Now" button
        - Show contact information
        - End on brand logo
        """
    }
]


class OBSController:
    """Controls OBS via WebSocket"""
    
    def __init__(self, host=OBS_HOST, port=OBS_PORT, password=OBS_PASSWORD):
        self.host = host
        self.port = port
        self.password = password
        self.ws = None
    
    def connect(self):
        try:
            self.ws = obsws(self.host, self.port, self.password)
            self.ws.connect()
            print(f"   ✓ Connected to OBS WebSocket")
            return True
        except Exception as e:
            print(f"   ❌ Failed to connect to OBS: {e}")
            return False
    
    def start_recording(self):
        try:
            self.ws.call(obs_requests.StartRecord())
            print("   ▶️  Recording started")
            return True
        except Exception as e:
            print(f"   ❌ Start failed: {e}")
            return False
    
    def stop_recording(self):
        try:
            self.ws.call(obs_requests.StopRecord())
            print("   ⏹️  Recording stopped")
            return True
        except Exception as e:
            print(f"   ❌ Stop failed: {e}")
            return False
    
    def disconnect(self):
        if self.ws:
            self.ws.disconnect()


class InteractiveBrowser:
    """Simulates real user interaction with website"""
    
    def __init__(self):
        self.page = None
        self.browser = None
        self.context = None
    
    async def setup(self):
        p = await async_playwright().start()
        self.browser = await p.chromium.launch(
            headless=False,
            args=['--start-maximized']
        )
        self.context = await self.browser.new_context(no_viewport=True)
        self.page = await self.context.new_page()
        print("   ✓ Browser ready")
    
    async def smooth_scroll(self, pixels):
        """Smooth human-like scrolling"""
        increments = 15
        for _ in range(increments):
            await self.page.evaluate(f"window.scrollBy(0, {pixels // increments})")
            await asyncio.sleep(random.uniform(0.05, 0.15))
    
    async def click_when_visible(self, selector, timeout=10000):
        """Click element when visible"""
        try:
            await self.page.wait_for_selector(selector, timeout=timeout)
            await self.page.click(selector)
            await asyncio.sleep(random.uniform(0.5, 1.5))
            return True
        except Exception as e:
            print(f"      ⚠️  Could not click {selector}: {e}")
            return False
    
    async def type_text(self, selector, text):
        """Type text human-like"""
        try:
            await self.page.fill(selector, "")
            for char in text:
                await self.page.type(selector, char, delay=random.uniform(50, 150))
            await asyncio.sleep(0.5)
            return True
        except Exception as e:
            print(f"      ⚠️  Could not type in {selector}: {e}")
            return False
    
    async def hover(self, selector):
        """Hover over element"""
        try:
            await self.page.hover(selector, timeout=5000)
            await asyncio.sleep(random.uniform(0.3, 0.8))
            return True
        except:
            return False
    
    async def goto(self, url):
        """Navigate to URL"""
        try:
            await self.page.goto(url, wait_until='domcontentloaded', timeout=60000)
            await asyncio.sleep(2)
            return True
        except Exception as e:
            print(f"      ⚠️  Navigation failed: {e}")
            return False
    
    # === DEMO ACTIONS ===
    
    async def demo_homepage(self):
        """Demo homepage interaction"""
        print("      → Showing homepage hero")
        await self.goto(WEBSITE_URL)
        await asyncio.sleep(3)  # Let carousel rotate
        await self.smooth_scroll(800)
        await asyncio.sleep(2)
    
    async def demo_wedding_collection(self):
        """Browse wedding collection"""
        print("      → Clicking Wedding collection")
        await self.click_when_visible("a[href*='wedding'], .collection-wedding, nav a:has-text('Wedding')")
        await asyncio.sleep(2)
        await self.smooth_scroll(600)
        
        # Hover over products
        print("      → Hovering products")
        products = await self.page.query_selector_all(".product-card, .product-item, .collection-item")
        if products and len(products) > 0:
            await products[0].hover()
            await asyncio.sleep(1)
        
        # Click first product
        print("      → Opening product details")
        await self.click_when_visible(".product-card:first-child, .product-item:first-child")
        await asyncio.sleep(2)
    
    async def demo_product_details(self):
        """View product details"""
        print("      → Viewing product images")
        await self.smooth_scroll(300)
        await asyncio.sleep(2)
        await self.smooth_scroll(400)
        
        # Click add to cart
        print("      → Adding to cart")
        await self.click_when_visible("button:has-text('Add to Cart'), .add-to-cart, [data-action='add-to-cart']")
        await asyncio.sleep(2)
    
    async def demo_continue_shopping(self):
        """Continue browsing"""
        print("      → Going back to collections")
        await self.page.go_back()
        await asyncio.sleep(2)
        await self.smooth_scroll(600)
        
        # Click another product
        print("      → Opening another product")
        await self.click_when_visible(".product-card:nth-child(2), .product-item:nth-child(2)")
        await asyncio.sleep(2)
        await self.click_when_visible("button:has-text('Add to Cart'), .add-to-cart")
        await asyncio.sleep(1)
    
    async def demo_view_cart(self):
        """View shopping cart"""
        print("      → Opening cart")
        await self.click_when_visible(".cart-icon, a[href*='cart'], button:has-text('Cart')")
        await asyncio.sleep(2)
        await self.smooth_scroll(400)
        await asyncio.sleep(2)
    
    async def demo_checkout(self):
        """Demo checkout process"""
        print("      → Starting checkout")
        await self.click_when_visible("button:has-text('Checkout'), a:has-text('Proceed'), .checkout-btn")
        await asyncio.sleep(3)
        await self.smooth_scroll(600)
        await asyncio.sleep(2)
    
    async def demo_search(self):
        """Demo search functionality"""
        print("      → Using search")
        await self.click_when_visible("input[type='search'], .search-input, #search")
        await self.type_text("input[type='search'], .search-input, #search", "gold necklace")
        await self.page.keyboard.press("Enter")
        await asyncio.sleep(2)
        await self.smooth_scroll(500)
    
    async def demo_account(self):
        """Show account features"""
        print("      → Showing account options")
        await self.click_when_visible(".account-icon, a[href*='account'], .user-menu")
        await asyncio.sleep(2)
        
        # Click wishlist on a product
        await self.goto(WEBSITE_URL)
        await self.smooth_scroll(800)
        await self.click_when_visible(".wishlist-btn:first-child, .heart-icon:first-child")
        await asyncio.sleep(1)
    
    async def demo_reviews(self):
        """Show customer reviews"""
        print("      → Scrolling to reviews")
        await self.smooth_scroll(1000)
        await asyncio.sleep(3)
    
    async def demo_social_media(self):
        """Show social integration"""
        print("      → Showing social media")
        await self.smooth_scroll(800)
        await asyncio.sleep(2)
    
    async def demo_footer(self):
        """Show footer info"""
        print("      → Scrolling to footer")
        await self.smooth_scroll(1200)
        await asyncio.sleep(2)
    
    async def demo_mobile_view(self):
        """Show mobile experience"""
        print("      → Switching to mobile view")
        await self.page.set_viewport_size({"width": 375, "height": 667})
        await asyncio.sleep(1)
        await self.goto(WEBSITE_URL)
        await asyncio.sleep(2)
        await self.click_when_visible(".hamburger, .mobile-menu-toggle, button:has-text('Menu')")
        await asyncio.sleep(2)
        # Switch back to desktop
        await self.page.set_viewport_size({"width": 1920, "height": 1080})
    
    async def demo_final_cta(self):
        """Final call to action"""
        print("      → Final homepage view")
        await self.goto(WEBSITE_URL)
        await asyncio.sleep(2)
        await self.smooth_scroll(400)
        await asyncio.sleep(2)
    
    async def cleanup(self):
        if self.browser:
            await self.browser.close()


async def record_interactive_section(section, browser, obs):
    """Record one interactive demo section"""
    print(f"\n{'='*60}")
    print(f"📹 {section['id']}: {section['name']}")
    print(f"{'='*60}")
    
    # Start recording
    obs.start_recording()
    await asyncio.sleep(1)
    
    # Execute demo actions based on section ID
    try:
        if "homepage" in section['id']:
            await browser.demo_homepage()
        elif "wedding" in section['id']:
            await browser.demo_wedding_collection()
        elif "product-details" in section['id']:
            await browser.demo_product_details()
        elif "continue-shopping" in section['id']:
            await browser.demo_continue_shopping()
        elif "view-cart" in section['id']:
            await browser.demo_view_cart()
        elif "checkout" in section['id']:
            await browser.demo_checkout()
        elif "search" in section['id']:
            await browser.demo_search()
        elif "account" in section['id']:
            await browser.demo_account()
        elif "reviews" in section['id']:
            await browser.demo_reviews()
        elif "social" in section['id']:
            await browser.demo_social_media()
        elif "footer" in section['id']:
            await browser.demo_footer()
        elif "mobile" in section['id']:
            await browser.demo_mobile_view()
        elif "final" in section['id']:
            await browser.demo_final_cta()
    except Exception as e:
        print(f"      ⚠️  Demo error: {e}")
    
    # Wait remaining time
    print(f"   ⏱️  Holding for {section['duration']} seconds...")
    await asyncio.sleep(section['duration'])
    
    # Stop recording
    obs.stop_recording()
    await asyncio.sleep(2)
    
    print(f"   ✓ {section['id']}.mp4 completed!")
    return True


async def main():
    print("🎬 Starting INTERACTIVE Website Demo Recording")
    print("   This shows real user interaction with the website\n")
    
    # Connect OBS
    print("🔌 Connecting to OBS...")
    obs = OBSController()
    if not obs.connect():
        print("\n❌ Could not connect to OBS WebSocket")
        return
    
    # Setup browser
    print("\n🌐 Setting up interactive browser...")
    browser = InteractiveBrowser()
    await browser.setup()
    
    print(f"\n{'='*60}")
    print(f"📊 WILL RECORD {len(DEMO_SECTIONS)} INTERACTIVE SECTIONS")
    print(f"{'='*60}\n")
    
    choice = input("Record all sections? (y/n): ").strip().lower()
    
    if choice != 'y':
        print("Cancelled.")
        await browser.cleanup()
        obs.disconnect()
        return
    
    # Record each section
    total = len(DEMO_SECTIONS)
    for idx, section in enumerate(DEMO_SECTIONS, 1):
        print(f"\n[{idx}/{total}]")
        await record_interactive_section(section, browser, obs)
        
        if idx < total:
            print("\n⏸️  Waiting 5 seconds before next section...")
            await asyncio.sleep(5)
    
    # Cleanup
    print("\n\n✅ All interactive recordings complete!")
    print(f"   📁 Check OBS recording folder: C:\\Users\\micha\\Videos\\")
    
    await browser.cleanup()
    obs.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
