"""
Simple Auto-Scroll Recording - No Complex Interactions
Just smooth scrolling through website sections
Audio will be synced in video editing later
"""
import asyncio
from playwright.async_api import async_playwright
from obswebsocket import obsws, requests as obs_requests

# Configuration
WEBSITE_URL = "https://amiragold.trade/"
OBS_HOST = "172.20.10.2"
OBS_PORT = 4455
OBS_PASSWORD = "cToeBjfmldLVbIME"

# Simple scroll-through sections
SECTIONS = [
    {
        "id": "01-opening",
        "name": "Homepage Hero & Introduction",
        "duration": 45,
        "scroll_to": 0,  # Top of page
        "scroll_speed": "slow"
    },
    {
        "id": "02-collections",
        "name": "Collections Overview",
        "duration": 60,
        "scroll_to": 800,
        "scroll_speed": "medium"
    },
    {
        "id": "03-products",
        "name": "Product Showcase",
        "duration": 55,
        "scroll_to": 1600,
        "scroll_speed": "slow"
    },
    {
        "id": "04-features",
        "name": "Features & Benefits",
        "duration": 50,
        "scroll_to": 2400,
        "scroll_speed": "medium"
    },
    {
        "id": "05-quality",
        "name": "Quality & Craftsmanship",
        "duration": 50,
        "scroll_to": 3200,
        "scroll_speed": "slow"
    },
    {
        "id": "06-categories",
        "name": "Product Categories",
        "duration": 45,
        "scroll_to": 4000,
        "scroll_speed": "medium"
    },
    {
        "id": "07-jewelry",
        "name": "Jewelry Details",
        "duration": 55,
        "scroll_to": 4800,
        "scroll_speed": "slow"
    },
    {
        "id": "08-testimonials",
        "name": "Customer Testimonials",
        "duration": 50,
        "scroll_to": 5600,
        "scroll_speed": "medium"
    },
    {
        "id": "09-gallery",
        "name": "Photo Gallery",
        "duration": 45,
        "scroll_to": 6400,
        "scroll_speed": "slow"
    },
    {
        "id": "10-social",
        "name": "Social Media",
        "duration": 40,
        "scroll_to": 7200,
        "scroll_speed": "medium"
    },
    {
        "id": "11-trust",
        "name": "Trust & Security",
        "duration": 40,
        "scroll_to": 8000,
        "scroll_speed": "slow"
    },
    {
        "id": "12-footer",
        "name": "Footer Information",
        "duration": 35,
        "scroll_to": 9000,
        "scroll_speed": "medium"
    },
    {
        "id": "13-closing",
        "name": "Final Call to Action",
        "duration": 30,
        "scroll_to": 0,  # Back to top
        "scroll_speed": "slow"
    }
]


class OBSController:
    def __init__(self):
        self.ws = None
    
    def connect(self):
        try:
            self.ws = obsws(OBS_HOST, OBS_PORT, OBS_PASSWORD)
            self.ws.connect()
            print(f"   ✓ OBS Connected")
            return True
        except Exception as e:
            print(f"   ❌ OBS Connection Failed: {e}")
            return False
    
    def start_recording(self):
        try:
            self.ws.call(obs_requests.StartRecord())
            print("   🔴 Recording STARTED")
            return True
        except Exception as e:
            print(f"   ❌ Start failed: {e}")
            return False
    
    def stop_recording(self):
        try:
            self.ws.call(obs_requests.StopRecord())
            print("   ⏹️  Recording STOPPED")
            return True
        except Exception as e:
            print(f"   ❌ Stop failed: {e}")
            return False
    
    def disconnect(self):
        if self.ws:
            self.ws.disconnect()


class SmoothScroller:
    def __init__(self):
        self.page = None
        self.browser = None
    
    async def setup(self):
        """Initialize browser"""
        p = await async_playwright().start()
        self.browser = await p.chromium.launch(
            headless=False,
            args=['--start-maximized', '--disable-blink-features=AutomationControlled']
        )
        
        context = await self.browser.new_context(
            no_viewport=True,
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        )
        
        self.page = await context.new_page()
        print("   ✓ Browser Ready")
        
        # Load website
        print(f"   📡 Loading {WEBSITE_URL}...")
        try:
            await self.page.goto(WEBSITE_URL, wait_until='domcontentloaded', timeout=60000)
            await asyncio.sleep(3)
            print("   ✓ Website Loaded")
        except Exception as e:
            print(f"   ⚠️  Load warning: {e}")
            await asyncio.sleep(5)
    
    async def smooth_scroll_to(self, target_position, speed="medium"):
        """Smooth scroll to position"""
        # Get current scroll position
        current = await self.page.evaluate("window.pageYOffset")
        distance = target_position - current
        
        # Set speed (steps and delay)
        if speed == "slow":
            steps = 40
            delay = 0.08
        elif speed == "fast":
            steps = 20
            delay = 0.04
        else:  # medium
            steps = 30
            delay = 0.06
        
        # Smooth scroll in increments
        step_size = distance / steps
        for i in range(steps):
            await self.page.evaluate(f"window.scrollBy(0, {step_size})")
            await asyncio.sleep(delay)
        
        await asyncio.sleep(0.5)
    
    async def gentle_pan(self, duration):
        """Gentle continuous panning motion during recording"""
        pan_distance = 200  # pixels to pan
        increments = int(duration * 2)  # 2 increments per second
        step = pan_distance / increments
        delay = duration / increments
        
        for _ in range(increments):
            await self.page.evaluate(f"window.scrollBy(0, {step})")
            await asyncio.sleep(delay)
    
    async def cleanup(self):
        if self.browser:
            await self.browser.close()


async def record_section(section, scroller, obs):
    """Record one section with auto-scrolling"""
    print(f"\n{'='*60}")
    print(f"📹 [{section['id']}] {section['name']}")
    print(f"{'='*60}")
    
    # Scroll to starting position
    print(f"   📍 Scrolling to position {section['scroll_to']}...")
    await scroller.smooth_scroll_to(section['scroll_to'], section['scroll_speed'])
    await asyncio.sleep(1)
    
    # Start OBS recording
    if not obs.start_recording():
        return False
    
    await asyncio.sleep(1)
    
    # Record with gentle panning
    print(f"   🎬 Recording for {section['duration']} seconds...")
    await scroller.gentle_pan(section['duration'])
    
    # Stop recording
    obs.stop_recording()
    await asyncio.sleep(2)
    
    print(f"   ✅ {section['id']}.mp4 complete!")
    return True


async def main():
    print("\n" + "="*60)
    print("🎬 AUTO-SCROLL VIDEO RECORDING")
    print("   Smooth scrolling through website sections")
    print("   Audio will be synced in editing later")
    print("="*60 + "\n")
    
    # Connect OBS
    print("🔌 Connecting to OBS WebSocket...")
    obs = OBSController()
    if not obs.connect():
        print("\n❌ Cannot connect to OBS. Make sure:")
        print("   1. OBS Studio is running")
        print("   2. WebSocket is enabled (Tools > WebSocket Server Settings)")
        return
    
    # Setup browser
    print("\n🌐 Setting up browser...")
    scroller = SmoothScroller()
    await scroller.setup()
    
    # Confirm start
    print(f"\n{'='*60}")
    print(f"📊 Ready to record {len(SECTIONS)} sections")
    print(f"   Total time: ~{sum(s['duration'] for s in SECTIONS)} seconds")
    print(f"{'='*60}\n")
    
    choice = input("Start recording all sections? (y/n): ").strip().lower()
    
    if choice != 'y':
        print("❌ Cancelled")
        await scroller.cleanup()
        obs.disconnect()
        return
    
    # Record all sections
    print("\n🎬 Starting recordings...\n")
    
    total = len(SECTIONS)
    for idx, section in enumerate(SECTIONS, 1):
        print(f"\n[{idx}/{total}]")
        
        success = await record_section(section, scroller, obs)
        
        if not success:
            print("   ⚠️  Recording had issues, but continuing...")
        
        if idx < total:
            print(f"\n⏸️  Pausing 3 seconds before next section...")
            await asyncio.sleep(3)
    
    # Done
    print("\n\n" + "="*60)
    print("✅ ALL RECORDINGS COMPLETE!")
    print("="*60)
    print(f"\n📁 Location: C:\\Users\\micha\\Videos\\")
    print(f"📝 Files: {total} MP4 files recorded")
    print(f"\n🎵 Next Step: Open video editor to sync with audio files")
    print(f"   Audio files: video-project/audio/*.mp3")
    
    # Cleanup
    await scroller.cleanup()
    obs.disconnect()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n⏹️  Recording stopped by user")
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
