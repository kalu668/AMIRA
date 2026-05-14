# OBS Studio Configuration Guide
## For Recording Amira Gold Website Video

**Goal:** Record clean 1920x1080 screen captures of website navigation

---

## 📺 STEP 1: LAUNCH OBS STUDIO

**Location:** `C:\Program Files\obs-studio\bin\64bit\obs64.exe`

**Shortcut:** Search for "OBS Studio" in Windows Start Menu

---

## ⚙️ STEP 2: INITIAL SETUP (First Launch Only)

When you first open OBS, you may see an Auto-Configuration Wizard:
- Select **"Optimize for recording, I will not be streaming"**
- Click **Next**
- Leave defaults and click **Next**
- Click **Apply Settings**

---

## 🎬 STEP 3: CONFIGURE VIDEO SETTINGS

### Go to: Settings → Video

Set the following:

| Setting | Value |
|---------|-------|
| **Base (Canvas) Resolution** | 1920x1080 |
| **Output (Scaled) Resolution** | 1920x1080 |
| **Downscale Filter** | Lanczos (best quality) |
| **Common FPS Values** | 30 FPS |

Click **OK** to save.

---

## 💾 STEP 4: CONFIGURE OUTPUT SETTINGS

### Go to: Settings → Output

#### Recording Tab:

| Setting | Value | Notes |
|---------|-------|-------|
| **Output Mode** | Advanced | More control |
| **Type** | Standard | |
| **Recording Path** | `C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\recordings` | Auto-save location |
| **Recording Format** | mp4 | Best compatibility |
| **Audio Track** | 1 | (no audio needed for now) |
| **Encoder** | x264 | Software encoding |
| **Rate Control** | CBR | Constant bitrate |
| **Bitrate** | 10000 Kbps | High quality |
| **Keyframe Interval** | 2 | |
| **CPU Usage Preset** | veryfast or faster | Balance speed/quality |
| **Profile** | high | |
| **Tune** | (none) | |

Click **OK** to save.

---

## 🖥️ STEP 5: ADD VIDEO SOURCE

### Method 1: Window Capture (Recommended)
**Best for:** Capturing just the browser window

1. In the **Sources** panel (bottom), click **+** (plus icon)
2. Select **"Window Capture"**
3. Name it: `Browser Window`
4. Click **OK**
5. In Properties:
   - **Window:** Select your browser (Chrome/Edge/Firefox)
   - **Capture Method:** Auto-detect
   - **Capture Cursor:** ☑ Checked (show mouse)
6. Click **OK**

### Method 2: Display Capture (Alternative)
**Best for:** Capturing entire screen

1. Click **+** in Sources
2. Select **"Display Capture"**
3. Name it: `Primary Monitor`
4. Click **OK**
5. Select your display
6. Click **OK**

---

## 🎨 STEP 6: ADJUST SOURCE

1. Click on the source in the preview
2. Drag red corners to fit the canvas perfectly
3. Right-click source → **Transform** → **Fit to screen**
4. Make sure browser fills the entire preview

---

## 🎙️ STEP 7: DISABLE AUDIO (Optional)

Since we're adding voiceover separately:

1. In **Audio Mixer** panel (bottom right)
2. Click the **speaker icon** to mute all audio sources
3. This prevents recording system sounds

---

## 📝 STEP 8: RECORDING WORKFLOW

### Before Recording:
1. ✅ Open amiragold.trade in browser
2. ✅ Set browser to fullscreen mode (F11)
3. ✅ Clear any notifications/popups
4. ✅ Have script ready for reference
5. ✅ Close unnecessary tabs/windows

### During Recording:
1. **Start Recording:** Click **"Start Recording"** button (bottom right)
2. **Navigate slowly** through website following script
3. **Pause on key features** for 2-3 seconds
4. **Smooth mouse movements** - no jerky scrolling
5. **Record 5-10 seconds extra** at start and end
6. **Stop Recording:** Click **"Stop Recording"** button

### File Location:
Recording automatically saves to:
`C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\recordings\`

---

## 🎬 RECORDING CHECKLIST

### Section 1: Opening (40s)
- [ ] Homepage hero section
- [ ] Carousel images
- [ ] Trust indicators (4.9/5 rating)
- [ ] Navigation overview

### Section 2: Product Collections (70s)
- [ ] Browse Wedding Collection
- [ ] Browse Luxury Collection
- [ ] Browse Men's Collection
- [ ] Browse On Sale section
- [ ] Show category grid (Bangles, Chains, etc.)

### Section 3: Product Details (60s)
- [ ] Open a product detail page
- [ ] Show multiple images
- [ ] Zoom on product
- [ ] Scroll through specifications
- [ ] Show price and availability
- [ ] Highlight add to cart button

### Section 4: Video Showcases (30s)
- [ ] Scroll to video section
- [ ] Show video thumbnails
- [ ] Show TikTok integration

### Section 5: Shopping Experience (70s)
- [ ] Browse products with filters
- [ ] Add item to wishlist (heart icon)
- [ ] View wishlist page
- [ ] Add item to cart
- [ ] View cart page
- [ ] Update quantity
- [ ] Show cart counter

### Section 6: Checkout (50s)
- [ ] Click checkout button
- [ ] Show shipping form
- [ ] Show order summary
- [ ] Highlight crypto payment options
- [ ] **Do not complete purchase**

### Section 7: User Accounts (50s)
- [ ] Navigate to account/register
- [ ] Show login page
- [ ] Show dashboard (if you have test account)
- [ ] Show order history section
- [ ] Show profile settings

### Section 8: Reviews (30s)
- [ ] Scroll to product reviews
- [ ] Show star ratings
- [ ] Show written reviews
- [ ] Show customer testimonials section

### Section 9: Educational (50s)
- [ ] Scroll to FAQ section
- [ ] Show Gold Purity Guide
- [ ] Show Shipping Information
- [ ] Show Jewelry Care tips
- [ ] Show Ring Sizing guide

### Section 10: Support (30s)
- [ ] Show live chat widget (bottom right)
- [ ] Open chat interface
- [ ] Show contact information
- [ ] Show WhatsApp button

### Section 11: Trust & Security (30s)
- [ ] Scroll to certifications section
- [ ] Show trust badges
- [ ] Show guarantee information
- [ ] Show security indicators

### Section 12: Social Proof (30s)
- [ ] Show live activity feed
- [ ] Show TikTok section (7M followers)
- [ ] Show social media links
- [ ] Show newsletter signup

### Section 13: Closing (30s)
- [ ] Return to homepage
- [ ] Show call-to-action buttons
- [ ] Final brand message
- [ ] Show footer with contact info

---

## 💡 RECORDING TIPS

### Browser Setup:
- Use **incognito/private mode** (no personal data visible)
- **Zoom:** Set to 100% (Ctrl+0)
- **Hide bookmarks bar** (Ctrl+Shift+B)
- **Clear cache** for fresh page loads
- **Disable auto-translate popups**

### Mouse Movements:
- Move **slowly and deliberately**
- Pause on important elements
- Use **smooth scrolling** (not quick jumps)
- Hover over buttons to show interaction

### Pacing:
- **Speak the script** as you record (even without recording audio)
- This helps you maintain proper timing
- Leave **5-10 seconds buffer** at start/end of each clip
- Pause **2-3 seconds** on key features

### Quality:
- **Good lighting** if recording screen is visible
- **Clean desktop** background (if visible)
- **No notifications** - enable Do Not Disturb mode
- **Close unnecessary apps** (reduce lag)

---

## 🔧 TROUBLESHOOTING

### Issue: Recording is laggy
**Solution:** 
- Lower CPU Usage Preset to "ultrafast"
- Reduce bitrate to 5000 Kbps
- Close other applications

### Issue: Can't see browser window in OBS
**Solution:**
- Try Display Capture instead of Window Capture
- Make sure browser is not minimized
- Check if "Capture Method" is set correctly

### Issue: Recording files are too large
**Solution:**
- Reduce bitrate to 5000-8000 Kbps
- Use mp4 format (not mkv)
- Record shorter segments

### Issue: Mouse cursor not showing
**Solution:**
- Window Capture → Properties → Enable "Capture Cursor"
- Or use Display Capture which always shows cursor

---

## ⚡ HOTKEYS (Optional Setup)

### Settings → Hotkeys:

| Action | Suggested Hotkey |
|--------|------------------|
| Start Recording | F9 |
| Stop Recording | F10 |
| Pause Recording | F11 |

This lets you control recording without clicking OBS window.

---

## 📋 POST-RECORDING CHECKLIST

After each recording session:

1. ✅ **Review recordings** in file explorer
2. ✅ **Rename files** appropriately (01-opening.mp4, 02-collections.mp4, etc.)
3. ✅ **Check video quality** - play each file
4. ✅ **Verify timing** - does it match script section?
5. ✅ **Re-record if needed** - don't settle for poor quality
6. ✅ **Organize files** in recordings folder

---

## 📂 FILE NAMING CONVENTION

Save recordings as:
```
01-opening.mp4           (40 seconds)
02-collections.mp4       (70 seconds)
03-product-details.mp4   (60 seconds)
04-video-showcase.mp4    (30 seconds)
05-shopping.mp4          (70 seconds)
06-checkout.mp4          (50 seconds)
07-accounts.mp4          (50 seconds)
08-reviews.mp4           (30 seconds)
09-educational.mp4       (50 seconds)
10-support.mp4           (30 seconds)
11-trust.mp3             (30 seconds)
12-social.mp4            (30 seconds)
13-closing.mp4           (30 seconds)
```

This matches your audio files exactly!

---

## ✅ OBS CONFIGURATION COMPLETE

**You're Ready to Record!**

**Estimated Recording Time:** 2-3 hours (including retakes)

**Next Phase:** Video editing in OpenShot
