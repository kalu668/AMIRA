# OBS Setup: Video + Audio Recording (All-in-One)

## The Better Way - Record Everything Together!

Instead of:
❌ Record video → Record audio separately → Sync in editing

We do:
✅ OBS records browser + audio simultaneously → Done in one take!

---

## SETUP IN OBS STUDIO

### PART 1: Add Audio Source

1. **In OBS Studio**, under "Sources" section, click **'+'** 
2. Select **"Media Source"**
3. Name it: **"Voiceover Audio"**
4. In properties:
   - ✅ Check "Restart playback when source becomes active"
   - ✅ Check "Show nothing when playback ends"
   - Click **Browse** and select: `C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\audio\01-opening.mp3`
   - Click **OK**

5. **Repeat steps 1-4** for each audio file:
   - 01-opening.mp3
   - 02-collections.mp3
   - 03-products.mp3
   - etc. (all 13 files)

**TIP:** Name them clearly: "Audio 01", "Audio 02", etc.

---

### PART 2: OBS Scene Setup

**Option A: Simple (Recommended)**
- Create ONE scene with:
  - Browser Window Capture (video)
  - Audio playlist (we'll create a combined audio file)

**Option B: Advanced**
- Create 13 different scenes, each with:
  - Browser Window Capture
  - One audio file for that section
- Switch scenes during recording

---

## EVEN BETTER APPROACH: Combine All Audio First!

Instead of managing 13 separate audio sources, let's combine them into ONE long audio file:

**Run this PowerShell command:**
```powershell
cd "C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\audio"
ffmpeg -i "concat:01-opening.mp3|02-collections.mp3|03-products.mp3|04-features.mp3|05-quality.mp3|06-categories.mp3|07-jewelry.mp3|08-testimonials.mp3|09-gallery.mp3|10-social.mp3|11-trust.mp3|12-footer.mp3|13-closing.mp3" -acodec copy "full-voiceover.mp3"
```

This creates ONE audio file with all sections in order!

---

## FINAL WORKFLOW

1. **OBS Setup:**
   - Source 1: Browser Window Capture
   - Source 2: Media Source (full-voiceover.mp3)

2. **Start Recording:**
   - Press F9 in OBS
   - Run the auto-scroll script
   - Audio and video record together in perfect sync!

3. **Done:**
   - ONE video file with everything synced
   - No editing needed (except trimming/transitions if wanted)

---

**Want me to create the combined audio file for you?**
