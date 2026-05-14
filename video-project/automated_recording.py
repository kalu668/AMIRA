"""
Automated Video Recording Script for Amira Gold Website
This script will automatically navigate the website and record all 13 sections
"""

import asyncio
import time
import subprocess
import pyautogui
from playwright.async_api import async_playwright
import os

# Configuration
WEBSITE_URL = "https://amiragold.trade"
RECORDINGS_DIR = r"C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\recordings"
AUDIO_DIR = r"C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\audio"

# OBS executable path
OBS_PATH = r"C:\Program Files\obs-studio\bin\64bit\obs64.exe"

# Recording sections with durations (in seconds)
SECTIONS = [
    {
        "name": "01-opening",
        "duration": 45,
        "actions": [
            {"type": "wait", "time": 2},
            {"type": "scroll", "amount": 500, "smooth": True},
            {"type": "wait", "time": 3},
            {"type": "scroll", "amount": 500, "smooth": True},
            {"type": "wait", "time": 3},
        ]
    },
    {
        "name": "02-collections",
        "duration": 75,
        "actions": [
            {"type": "click", "selector": "a[href*='wedding']", "wait_after": 3},
            {"type": "scroll", "amount": 800, "smooth": True},
            {"type": "wait", "time": 3},
            {"type": "goto", "url": f"{WEBSITE_URL}/shop"},
            {"type": "wait", "time": 3},
            {"type": "scroll", "amount": 1000, "smooth": True},
        ]
    },
    {
        "name": "03-product-details",
        "duration": 65,
        "actions": [
            {"type": "click", "selector": "article.product", "wait_after": 3},
            {"type": "scroll", "amount": 600, "smooth": True},
            {"type": "wait", "time": 4},
            {"type": "scroll", "amount": 600, "smooth": True},
            {"type": "wait", "time": 3},
        ]
    },
    {
        "name": "04-video-showcase",
        "duration": 35,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "scroll", "amount": 2000, "smooth": True},
            {"type": "wait", "time": 4},
            {"type": "scroll", "amount": 500, "smooth": True},
        ]
    },
    {
        "name": "05-shopping",
        "duration": 75,
        "actions": [
            {"type": "goto", "url": f"{WEBSITE_URL}/shop"},
            {"type": "wait", "time": 3},
            {"type": "click", "selector": ".wishlist-button", "wait_after": 2},
            {"type": "click", "selector": ".add-to-cart", "wait_after": 3},
            {"type": "click", "selector": ".cart-icon", "wait_after": 3},
            {"type": "scroll", "amount": 500, "smooth": True},
        ]
    },
    {
        "name": "06-checkout",
        "duration": 55,
        "actions": [
            {"type": "click", "selector": "a[href*='checkout']", "wait_after": 3},
            {"type": "scroll", "amount": 800, "smooth": True},
            {"type": "wait", "time": 4},
            {"type": "scroll", "amount": 500, "smooth": True},
        ]
    },
    {
        "name": "07-accounts",
        "duration": 55,
        "actions": [
            {"type": "goto", "url": f"{WEBSITE_URL}/accounts/login"},
            {"type": "wait", "time": 3},
            {"type": "scroll", "amount": 600, "smooth": True},
            {"type": "wait", "time": 3},
        ]
    },
    {
        "name": "08-reviews",
        "duration": 35,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "scroll", "amount": 3000, "smooth": True},
            {"type": "wait", "time": 4},
            {"type": "scroll", "amount": 500, "smooth": True},
        ]
    },
    {
        "name": "09-educational",
        "duration": 55,
        "actions": [
            {"type": "scroll", "amount": 1000, "smooth": True},
            {"type": "wait", "time": 3},
            {"type": "scroll", "amount": 1000, "smooth": True},
            {"type": "wait", "time": 3},
        ]
    },
    {
        "name": "10-support",
        "duration": 35,
        "actions": [
            {"type": "goto", "url": f"{WEBSITE_URL}/support"},
            {"type": "wait", "time": 3},
            {"type": "scroll", "amount": 800, "smooth": True},
        ]
    },
    {
        "name": "11-trust",
        "duration": 35,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "scroll", "amount": 4000, "smooth": True},
            {"type": "wait", "time": 4},
        ]
    },
    {
        "name": "12-social",
        "duration": 35,
        "actions": [
            {"type": "scroll", "amount": 1000, "smooth": True},
            {"type": "wait", "time": 4},
        ]
    },
    {
        "name": "13-closing",
        "duration": 35,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "wait", "time": 3},
            {"type": "scroll", "amount": 500, "smooth": True},
            {"type": "wait", "time": 2},
            {"type": "scroll_top"},
        ]
    },
]

class OBSController:
    """Control OBS recording using keyboard shortcuts"""
    
    def start_recording(self):
        """Start OBS recording using F9 hotkey"""
        print("   Starting OBS recording...")
        pyautogui.press('f9')
        time.sleep(2)  # Give OBS time to start
    
    def stop_recording(self):
        """Stop OBS recording using F10 hotkey"""
        print("   Stopping OBS recording...")
        pyautogui.press('f10')
        time.sleep(3)  # Give OBS time to save

class WebsiteNavigator:
    """Automate website navigation"""
    
    def __init__(self):
        self.page = None
        self.browser = None
        self.context = None
    
    async def setup(self):
        """Initialize browser"""
        print("🌐 Setting up browser...")
        playwright = await async_playwright().start()
        self.browser = await playwright.chromium.launch(
            headless=False,  # Show browser
            args=['--start-maximized']
        )
        self.context = await self.browser.new_context(
            viewport={'width': 1920, 'height': 1080}
        )
        self.page = await self.context.new_page()
        print("   ✓ Browser ready")
    
    async def goto(self, url):
        """Navigate to URL"""
        # Use 'domcontentloaded' instead of 'networkidle' for faster/more reliable loading
        # Increase timeout to 60 seconds for slow connections
        await self.page.goto(url, wait_until='domcontentloaded', timeout=60000)
        await asyncio.sleep(3)  # Extra time for page to fully render
    
    async def scroll(self, amount, smooth=True):
        """Scroll page"""
        if smooth:
            # Smooth scroll in increments
            increments = 10
            for _ in range(increments):
                await self.page.evaluate(f"window.scrollBy(0, {amount // increments})")
                await asyncio.sleep(0.1)
        else:
            await self.page.evaluate(f"window.scrollBy(0, {amount})")
        await asyncio.sleep(1)
    
    async def scroll_to_top(self):
        """Scroll to top of page"""
        await self.page.evaluate("window.scrollTo(0, 0)")
        await asyncio.sleep(1)
    
    async def click_element(self, selector):
        """Click an element"""
        try:
            element = await self.page.query_selector(selector)
            if element:
                await element.click()
                return True
        except Exception as e:
            print(f"      Could not click {selector}: {e}")
        return False
    
    async def execute_actions(self, actions):
        """Execute a series of actions"""
        for action in actions:
            action_type = action.get("type")
            
            if action_type == "wait":
                await asyncio.sleep(action["time"])
            
            elif action_type == "scroll":
                await self.scroll(action["amount"], action.get("smooth", False))
            
            elif action_type == "scroll_top":
                await self.scroll_to_top()
            
            elif action_type == "goto":
                await self.goto(action["url"])
            
            elif action_type == "click":
                await self.click_element(action["selector"])
                if "wait_after" in action:
                    await asyncio.sleep(action["wait_after"])
    
    async def cleanup(self):
        """Close browser"""
        if self.browser:
            await self.browser.close()

async def record_section(navigator, obs, section):
    """Record a single section"""
    section_name = section["name"]
    print(f"\n{'='*60}")
    print(f"📹 Recording: {section_name}")
    print(f"{'='*60}")
    
    # Start recording
    obs.start_recording()
    
    # Execute navigation actions
    try:
        await navigator.execute_actions(section["actions"])
        
        # Wait for remaining duration
        total_duration = section["duration"]
        await asyncio.sleep(total_duration - sum(
            a.get("time", 0) + a.get("wait_after", 0) 
            for a in section["actions"]
        ))
    except Exception as e:
        print(f"   ⚠ Error during navigation: {e}")
    
    # Stop recording
    obs.stop_recording()
    
    print(f"   ✓ {section_name}.mp4 completed!")

async def main():
    """Main recording function"""
    print("╔" + "═"*58 + "╗")
    print("║" + " "*14 + "AUTOMATED VIDEO RECORDING" + " "*19 + "║")
    print("║" + " "*17 + "Amira Gold Website" + " "*23 + "║")
    print("╚" + "═"*58 + "╝")
    print()
    
    # Initialize
    navigator = WebsiteNavigator()
    obs = OBSController()
    
    print("⚙️  SETUP INSTRUCTIONS:")
    print("   1. Make sure OBS Studio is OPEN and configured")
    print("   2. In OBS, set up hotkeys:")
    print("      • F9 = Start Recording")
    print("      • F10 = Stop Recording")
    print("   3. Add Window Capture for browser window")
    print()
    input("   Press ENTER when OBS is ready...")
    
    try:
        # Setup browser
        await navigator.setup()
        
        # Navigate to website initially
        print(f"\n🌐 Opening {WEBSITE_URL}...")
        await navigator.goto(WEBSITE_URL)
        
        print("\n" + "="*60)
        print(f"📊 WILL RECORD {len(SECTIONS)} SECTIONS")
        print("="*60)
        print()
        
        # Ask which sections to record
        response = input("Record all sections? (y/n) or enter section numbers (e.g., 1,2,3): ").strip().lower()
        
        if response == 'y' or response == 'yes' or response == '':
            sections_to_record = SECTIONS
        elif response == 'n' or response == 'no':
            print("Recording cancelled.")
            await navigator.cleanup()
            return
        else:
            # Parse section numbers
            try:
                indices = [int(x.strip()) - 1 for x in response.split(',')]
                sections_to_record = [SECTIONS[i] for i in indices if 0 <= i < len(SECTIONS)]
            except:
                print("Invalid input. Recording all sections.")
                sections_to_record = SECTIONS
        
        # Record each section
        for i, section in enumerate(sections_to_record, 1):
            print(f"\n[{i}/{len(sections_to_record)}]")
            await record_section(navigator, obs, section)
            
            if i < len(sections_to_record):
                print(f"\n⏸️  Waiting 5 seconds before next section...")
                await asyncio.sleep(5)
        
        print("\n" + "═"*60)
        print("✅ ALL RECORDINGS COMPLETE!")
        print("═"*60)
        print(f"\n📁 Videos saved to: {RECORDINGS_DIR}")
        print("\n🎬 Next steps:")
        print("   1. Review all recordings")
        print("   2. Open OpenShot Video Editor")
        print("   3. Import videos and audio files")
        print("   4. Sync and edit")
        print("   5. Export final video!")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
    
    finally:
        # Cleanup
        await navigator.cleanup()
        print("\n✓ Browser closed")

if __name__ == "__main__":
    print("\n🤖 Starting automated recording system...")
    print("   This will take approximately 10-15 minutes")
    print()
    asyncio.run(main())
