"""
Launch browser for OBS setup - keep window open
"""
import asyncio
from playwright.async_api import async_playwright

async def main():
    print("🌐 Launching browser window for OBS setup...")
    print("   Configure OBS Window Capture to capture this window")
    print("   Press Ctrl+C when done to close\n")
    
    async with async_playwright() as p:
        browser = await p.chromium.launch(
            headless=False,
            args=['--start-maximized']
        )
        context = await browser.new_context(no_viewport=True)
        page = await context.new_page()
        
        print("📡 Loading website...")
        await page.goto('https://amiragold.trade/', wait_until='domcontentloaded', timeout=60000)
        
        print("\n✅ Browser ready!")
        print("   Now go to OBS and set up Window Capture:")
        print("   1. Add 'Window Capture' source")
        print("   2. Select this Chromium/Chrome window")
        print("   3. Resize to fill canvas")
        print("\n   Press Ctrl+C here when OBS is configured...\n")
        
        # Keep browser open
        try:
            while True:
                await asyncio.sleep(1)
        except KeyboardInterrupt:
            print("\n👍 Closing browser...")
            await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
