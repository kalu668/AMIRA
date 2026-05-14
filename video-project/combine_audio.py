"""
Combine all audio files into one complete voiceover
"""
from pydub import AudioSegment
import os

audio_dir = r"C:\Users\micha\OneDrive\Desktop\AMIRA\video-project\audio"

# Audio files in order
audio_files = [
    "01-opening.mp3",
    "02-collections.mp3",
    "03-product-details.mp3",
    "04-video-showcase.mp3",
    "05-shopping.mp3",
    "06-checkout.mp3",
    "07-accounts.mp3",
    "08-reviews.mp3",
    "09-educational.mp3",
    "10-support.mp3",
    "11-trust.mp3",
    "12-social.mp3",
    "13-closing.mp3"
]

print("🎵 Combining audio files...")
print(f"   Total sections: {len(audio_files)}\n")

# Start with silence
combined = AudioSegment.silent(duration=0)

for idx, filename in enumerate(audio_files, 1):
    filepath = os.path.join(audio_dir, filename)
    
    if os.path.exists(filepath):
        print(f"   [{idx}/13] Adding {filename}...")
        audio = AudioSegment.from_mp3(filepath)
        
        # Add the audio
        combined += audio
        
        # Add 2 second pause between sections (except last one)
        if idx < len(audio_files):
            combined += AudioSegment.silent(duration=2000)  # 2 seconds
    else:
        print(f"   ⚠️  Missing: {filename}")

# Export combined audio
output_path = os.path.join(audio_dir, "full-voiceover.mp3")
print(f"\n💾 Exporting combined audio...")
combined.export(output_path, format="mp3", bitrate="192k")

duration_minutes = len(combined) / 1000 / 60
print(f"\n✅ SUCCESS!")
print(f"   📁 Location: {output_path}")
print(f"   ⏱️  Duration: {duration_minutes:.1f} minutes")
print(f"   💿 Size: {os.path.getsize(output_path) / 1024 / 1024:.2f} MB")
