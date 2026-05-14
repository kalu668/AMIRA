"""Quick test to see if website loads"""
import asyncio
from playwright.async_api import async_playwright

async def test():
    print("🔍 Testing website loading...")
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})
        
        print("📡 Attempting to load amiragold.trade...")
        try:
            await page.goto('https://amiragold.trade/', wait_until='domcontentloaded', timeout=60000)
            print("✅ SUCCESS! Website loaded")
            await asyncio.sleep(5)
        except Exception as e:
            print(f"❌ FAILED: {e}")
        finally:
            await browser.close()

if __name__ == "__main__":
    asyncio.run(test())
