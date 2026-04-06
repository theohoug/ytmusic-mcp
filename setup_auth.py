"""
@file YouTube Music Authentication Setup
@author Cleanlystudio

Run this script to authenticate with YouTube Music.
You'll need to paste your browser request headers from YouTube Music.

Steps:
1. Open https://music.youtube.com in Chrome (logged in)
2. Open DevTools (F12) > Network tab
3. Click on any request to music.youtube.com
4. Right-click the request > Copy > Copy request headers
5. Run this script and paste when prompted
"""
from ytmusicapi import YTMusic
from pathlib import Path

auth_file = Path(__file__).parent / "browser.json"

print("=" * 60)
print("  YouTube Music — Authentication Setup")
print("=" * 60)
print()
print("1. Open https://music.youtube.com (logged in)")
print("2. Open DevTools (F12) > Network tab")
print("3. Filter requests by '/browse'")
print("4. Click any request > Headers tab")
print("5. Copy ALL request headers (from 'accept:' to the end)")
print()
print("Paste your headers below, then press Enter twice:")
print("-" * 60)

lines = []
while True:
    try:
        line = input()
        if line == "" and lines and lines[-1] == "":
            break
        lines.append(line)
    except EOFError:
        break

headers_raw = "\n".join(lines).strip()

if not headers_raw:
    print("\nNo headers provided. Trying interactive setup...")
    YTMusic.setup(filepath=str(auth_file))
else:
    YTMusic.setup(filepath=str(auth_file), headers_raw=headers_raw)

print()
print(f"Auth saved to: {auth_file}")
print("You can now use the MCP server!")
