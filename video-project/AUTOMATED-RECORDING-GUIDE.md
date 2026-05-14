# 🤖 AUTOMATED RECORDING GUIDE
## Let AI Record Your Video Automatically!

This script will automatically:
- Navigate the website
- Scroll and interact with pages
- Control OBS recording
- Record all 13 sections without manual intervention

---

## 🚀 QUICK START (3 Steps)

### Step 1: Configure OBS Hotkeys (2 minutes)

1. Open OBS Studio
2. Go to **File → Settings → Hotkeys**
3. Set these hotkeys:
   - **Start Recording:** F9
   - **Stop Recording:** F10
4. Click **OK**

### Step 2: Add Window Capture (1 minute)

1. In OBS Sources panel, click **+**
2. Select **Window Capture**
3. Name it **"Browser"**
4. In the window dropdown, select **[chrome.exe]** or your browser
5. Check "Capture Cursor"
6. Click **OK**

### Step 3: Run The Script!

Open PowerShell and run:

```powershell
cd "C:\Users\micha\OneDrive\Desktop\AMIRA\video-project"
python automated_recording.py
```

**That's it!** The AI will handle everything else!

---

## 📋 WHAT HAPPENS WHEN YOU RUN IT:

1. **Browser opens automatically** in fullscreen (1920x1080)
2. **Navigates to** amiragold.trade
3. **Asks if you want** to record all sections or specific ones
4. **For each section:**
   - Presses F9 (starts OBS recording)
   - Navigates the website following the script
   - Scrolls, clicks, and interacts automatically
   - Presses F10 (stops OBS recording)
   - Saves as 01-opening.mp4, 02-collections.mp4, etc.
5. **After 10-15 minutes:** All 13 videos ready!

---

## ⚙️ DETAILED SETUP

### OBS Configuration

1. **Video Settings:**
   - File → Settings → Video
   - Base Resolution: 1920x1080
   - Output Resolution: 1920x1080
   - FPS: 30

2. **Output Settings:**
   - File → Settings → Output
   - Recording Path: `C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\recordings`
   - Recording Format: mp4
   - Encoder: x264

3. **Hotkeys (IMPORTANT!):**
   - File → Settings → Hotkeys
   - Start Recording: **F9**
   - Stop Recording: **F10**

### Test The Hotkeys

Before running the script:
1. Make sure OBS is open
2. Press **F9** - should start recording
3. Press **F10** - should stop recording
4. Check if file appears in recordings folder

If hotkeys don't work, set them in OBS settings!

---

## 🎬 RECORDING WORKFLOW

### Full Automatic Mode

```powershell
python automated_recording.py
```

When asked "Record all sections?", type **y** and press Enter

The script will record all 13 sections automatically.

### Selective Recording

If you only want specific sections:

When asked "Record all sections?", enter section numbers like:
- `1,2,3` - Records sections 1, 2, and 3
- `1` - Records only section 1
- `5,10,13` - Records sections 5, 10, and 13

### What Each Section Does:

| Section | Duration | Actions |
|---------|----------|---------|
| 01 - Opening | 45s | Scrolls homepage, shows hero section |
| 02 - Collections | 75s | Navigates collections, shows categories |
| 03 - Product Details | 65s | Opens product, shows specifications |
| 04 - Video Showcase | 35s | Scrolls to video section, shows TikTok |
| 05 - Shopping | 75s | Adds to wishlist, cart, shows shopping flow |
| 06 - Checkout | 55s | Shows checkout page, crypto payments |
| 07 - Accounts | 55s | Shows login/account pages |
| 08 - Reviews | 35s | Scrolls to reviews section |
| 09 - Educational | 55s | Shows FAQ, gold guide sections |
| 10 - Support | 35s | Shows support/contact page |
| 11 - Trust | 35s | Shows certifications and trust badges |
| 12 - Social | 35s | Shows social proof, live activity |
| 13 - Closing | 35s | Returns to homepage, final CTA |

---

## 🔧 TROUBLESHOOTING

### Problem: "OBS is not recording"

**Solution:**
- Make sure OBS is open
- Test F9/F10 hotkeys manually in OBS
- Check OBS → Settings → Hotkeys

### Problem: "Browser doesn't appear in OBS"

**Solution:**
- Make sure you added Window Capture source
- Select the correct browser window in source properties
- Browser must be running when recording starts

### Problem: "Script crashes with error"

**Solution:**
- Make sure Playwright is installed: `python -m pip install playwright`
- Install browsers: `python -m playwright install chromium`
- Make sure pyautogui is installed: `python -m pip install pyautogui`

### Problem: "Recordings are blank/black"

**Solution:**
- In OBS Window Capture properties, try changing "Capture Method"
- Or use Display Capture instead of Window Capture

---

## 💡 TIPS FOR BEST RESULTS

### Before Recording:
- ✅ Close unnecessary applications
- ✅ Disable notifications (Do Not Disturb mode)
- ✅ Make sure internet is stable
- ✅ Test one section first before recording all

### During Recording:
- ⏸️ Don't touch mouse or keyboard
- ⏸️ Let the script run uninterrupted
- ⏸️ You can watch but don't interfere
- ⏸️ Takes 10-15 minutes for all sections

### After Recording:
- ✓ Review each video file
- ✓ Check quality and timing
- ✓ Re-record any poor quality sections
- ✓ Proceed to video editing phase

---

## 📊 EXPECTED OUTPUT

After running, you'll have:

```
recordings/
  ├── 01-opening.mp4      (45 seconds)
  ├── 02-collections.mp4  (75 seconds)
  ├── 03-product-details.mp4 (65 seconds)
  ├── 04-video-showcase.mp4  (35 seconds)
  ├── 05-shopping.mp4     (75 seconds)
  ├── 06-checkout.mp4     (55 seconds)
  ├── 07-accounts.mp4     (55 seconds)
  ├── 08-reviews.mp4      (35 seconds)
  ├── 09-educational.mp4  (55 seconds)
  ├── 10-support.mp4      (35 seconds)
  ├── 11-trust.mp4        (35 seconds)
  ├── 12-social.mp4       (35 seconds)
  └── 13-closing.mp4      (35 seconds)
```

**Total:** ~10 minutes of footage

---

## 🎨 NEXT STEPS AFTER RECORDING

1. **Review Videos** - Make sure all recordings are good
2. **Open OpenShot** - Video editor
3. **Import Files:**
   - All 13 video files (recordings folder)
   - All 13 audio files (audio folder)
4. **Sync Audio & Video** - Match each pair
5. **Add Transitions** - Between sections
6. **Export** - Final MP4 video!

---

## 🚀 READY TO GO!

**Run this command to start:**

```powershell
cd "C:\Users\micha\OneDrive\Desktop\AMIRA\video-project"
python automated_recording.py
```

**The AI will do the rest!** 🤖✨

Sit back, relax, and watch the automation magic happen!
