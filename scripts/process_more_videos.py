"""
This script is superseded by process_videos.py which now handles all videos.
Run process_videos.py instead:

    python scripts/process_videos.py
    # or with a custom folder:
    python scripts/process_videos.py "C:\\Users\\micha\\Videos\\my gold images\\video"
"""
import subprocess, sys, os
from pathlib import Path

script = Path(__file__).parent / 'process_videos.py'
sys.exit(subprocess.call([sys.executable, str(script)] + sys.argv[1:]))
