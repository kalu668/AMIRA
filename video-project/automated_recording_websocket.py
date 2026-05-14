"""
Automated Website Recording with OBS WebSocket
Records 13 sections of amiragold.trade with browser automation
"""
import asyncio
import time
from playwright.async_api import async_playwright
from obswebsocket import obsws, requests as obs_requests

# Configuration
WEBSITE_URL = "https://amiragold.trade/"
OBS_HOST = "172.20.10.2"
OBS_PORT = 4455
OBS_PASSWORD = "cToeBjfmldLVbIME"

# Recording sections with navigation instructions
SECTIONS = [
    {
        "id": "01-opening",
        "name": "Opening & Hero Section",
        "duration": 45,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "wait", "seconds": 3}
        ]
    },
    {
        "id": "02-collections",
        "name": "Collections Preview",
        "duration": 60,
        "actions": [
            {"type": "scroll", "amount": 800},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "03-product-details",
        "name": "Product Detail View",
        "duration": 70,
        "actions": [
            {"type": "scroll", "amount": 1200},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "04-video-showcase",
        "name": "Video Showcase",
        "duration": 50,
        "actions": [
            {"type": "scroll", "amount": 800},
            {"type": "wait", "seconds": 3}
        ]
    },
    {
        "id": "05-shopping",
        "name": "Shopping Features",
        "duration": 70,
        "actions": [
            {"type": "scroll", "amount": 1000},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "06-checkout",
        "name": "Checkout Process",
        "duration": 60,
        "actions": [
            {"type": "scroll", "amount": 800},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "07-accounts",
        "name": "Account Features",
        "duration": 55,
        "actions": [
            {"type": "scroll", "amount": 600},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "08-reviews",
        "name": "Customer Reviews",
        "duration": 50,
        "actions": [
            {"type": "scroll", "amount": 800},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "09-social",
        "name": "Social Media Integration",
        "duration": 45,
        "actions": [
            {"type": "scroll", "amount": 600},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "10-footer",
        "name": "Footer & Information",
        "duration": 40,
        "actions": [
            {"type": "scroll", "amount": 800},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "11-mobile",
        "name": "Mobile Experience",
        "duration": 50,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "12-trust",
        "name": "Trust & Security",
        "duration": 45,
        "actions": [
            {"type": "scroll", "amount": 1000},
            {"type": "wait", "seconds": 2}
        ]
    },
    {
        "id": "13-closing",
        "name": "Closing & CTA",
        "duration": 40,
        "actions": [
            {"type": "goto", "url": WEBSITE_URL},
            {"type": "scroll", "amount": 400},
            {"type": "wait", "seconds": 2}
        ]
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
        """Connect to OBS WebSocket"""
        try:
            self.ws = obsws(self.host, self.port, self.password)
            self.ws.connect()
            print(f"   ✓ Connected to OBS WebSocket at {self.host}:{self.port}")
            return True
        except Exception as e:
            print(f"   ❌ Failed to connect to OBS: {e}")
            return False
    
    def start_recording(self):
        """Start OBS recording"""
        try:
            self.ws.call(obs_requests.StartRecord())
            print("   ▶️  Recording started")
            time.sleep(1)
            return True
        except Exception as e:
            print(f"   ❌ Failed to start recording: {e}")
            return False
    
    def stop_recording(self):
        """Stop OBS recording"""
        try:
            self.ws.call(obs_requests.StopRecord())
            print("   ⏹️  Recording stopped")
            time.sleep(2)
            return True
        except Exception as e:
            print(f"   ❌ Failed to stop recording: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from OBS"""
        if self.ws:
            self.ws.disconnect()
            print("   ✓ Disconnected from OBS")


class WebsiteNavigator:
    """Handles browser navigation"""
    
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
    
    async def setup(self):
        """Initialize browser"""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=False,
            args=['--start-maximized']
        )
        self.context = await self.browser.new_context(
            no_viewport=True
        )
        self.page = await self.context.new_page()
        print("   ✓ Browser ready")
    
    async def goto(self, url):
        """Navigate to URL"""
        await self.page.goto(url, wait_until='domcontentloaded', timeout=60000)
        await asyncio.sleep(3)
    
    async def scroll(self, amount, smooth=True):
        """Scroll page"""
        if smooth:
            increments = 10
            for _ in range(increments):
                await self.page.evaluate(f"window.scrollBy(0, {amount // increments})")
                await asyncio.sleep(0.1)
        else:
            await self.page.evaluate(f"window.scrollBy(0, {amount})")
        await asyncio.sleep(1)
    
    async def click(self, selector):
        """Click element"""
        try:
            await self.page.click(selector, timeout=5000)
            await asyncio.sleep(2)
        except Exception as e:
            print(f"   Could not click {selector}: {e}")
    
    async def wait(self, seconds):
        """Wait for specified seconds"""
        await asyncio.sleep(seconds)
    
    async def execute_actions(self, actions):
        """Execute a list of navigation actions"""
        for action in actions:
            action_type = action.get("type")
            
            if action_type == "goto":
                await self.goto(action["url"])
            elif action_type == "scroll":
                await self.scroll(action["amount"])
            elif action_type == "click":
                await self.click(action["selector"])
            elif action_type == "wait":
                await self.wait(action["seconds"])
    
    async def cleanup(self):
        """Close browser"""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()


async def record_section(section, navigator, obs):
    """Record a single section"""
    print(f"\n{'='*60}")
    print(f"📹 Recording: {section['id']}")
    print(f"   {section['name']}")
    print(f"{'='*60}")
    
    # Start recording
    if not obs.start_recording():
        return False
    
    # Execute navigation actions
    try:
        await navigator.execute_actions(section['actions'])
    except Exception as e:
        print(f"   ⚠️  Navigation error: {e}")
    
    # Wait for section duration
    print(f"   ⏱️  Recording for {section['duration']} seconds...")
    await asyncio.sleep(section['duration'])
    
    # Stop recording
    obs.stop_recording()
    
    print(f"   ✓ {section['id']}.mp4 completed!")
    return True


async def main():
    """Main recording workflow"""
    print("🤖 Starting automated recording with OBS WebSocket...")
    print("   This will take approximately 10-15 minutes\n")
    
    print("╔══════════════════════════════════════════════════════════╗")
    print("║              AUTOMATED VIDEO RECORDING                   ║")
    print("║                 Amira Gold Website                       ║")
    print("╚══════════════════════════════════════════════════════════╝\n")
    
    # Connect to OBS
    print("🔌 Connecting to OBS...")
    obs = OBSController()
    if not obs.connect():
        print("\n❌ ERROR: Could not connect to OBS WebSocket")
        print("   Make sure OBS is running and WebSocket is enabled:")
        print("   Tools > WebSocket Server Settings > Enable WebSocket Server")
        return
    
    # Setup browser
    print("\n🌐 Setting up browser...")
    navigator = WebsiteNavigator()
    await navigator.setup()
    
    print(f"\n🌐 Opening {WEBSITE_URL}...")
    await navigator.goto(WEBSITE_URL)
    
    # Get user input
    print(f"\n{'='*60}")
    print(f"📊 WILL RECORD {len(SECTIONS)} SECTIONS")
    print(f"{'='*60}\n")
    
    choice = input("Record all sections? (y/n) or enter section numbers (e.g., 1,2,3): ").strip().lower()
    
    sections_to_record = []
    if choice == 'y' or choice == 'yes':
        sections_to_record = SECTIONS
    elif choice == 'n' or choice == 'no':
        print("Cancelled.")
        await navigator.cleanup()
        obs.disconnect()
        return
    else:
        try:
            indices = [int(x.strip()) - 1 for x in choice.split(',')]
            sections_to_record = [SECTIONS[i] for i in indices if 0 <= i < len(SECTIONS)]
        except:
            print("Invalid input. Exiting.")
            await navigator.cleanup()
            obs.disconnect()
            return
    
    # Record sections
    total = len(sections_to_record)
    for idx, section in enumerate(sections_to_record, 1):
        print(f"\n[{idx}/{total}]")
        success = await record_section(section, navigator, obs)
        
        if not success:
            print("   ⚠️  Recording failed, but continuing...")
        
        if idx < total:
            print("\n⏸️  Waiting 5 seconds before next section...")
            await asyncio.sleep(5)
    
    # Cleanup
    print("\n\n✅ All recordings complete!")
    print(f"   📁 Check your OBS recording folder for {total} video files")
    
    await navigator.cleanup()
    obs.disconnect()


if __name__ == "__main__":
    asyncio.run(main())
