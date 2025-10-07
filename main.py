import os
import sys
import sqlite3
import argparse
from datetime import datetime
import shutil
import logging 
import json,base64
import win32crypt
from Crypto.Cipher import AES
from pathlib import path

# open and parse the database
'''
browser_cookie_path=r'C:\Users\Advik\AppData\Local\BraveSoftware\Brave-Browser\User Data\Default\Network\Cookies'
local_state_path=r'"C:\Users\Advik\AppData\Local\BraveSoftware\Brave-Browser\User Data\Local State"
'''
def home_dir():
    return Path(os.getenv("USERPROFILE") or os.getenv("HOME") or Path.home())

def get_browser_paths(browser: str = "brave", profile: str = "Default"):
    """
    Returns a dict with LOCAL_STATE_PATH, PROFILE_PATH, COOKIES_PATH.
    browser: 'brave', 'chrome', 'edge', 'chromium' (case-insensitive)
    profile: e.g. 'Default', 'Profile 1'
    """
    b = browser.strip().lower()
    home = _home_dir()
    platform = sys.platform  # 'win32', 'darwin', etc.

    if platform.startswith("win"):
        app_local = home / "AppData" / "Local"
        if b in ("chrome", "google-chrome"):
            base = app_local / "Google" / "Chrome" / "User Data"
        elif b == "brave":
            base = app_local / "BraveSoftware" / "Brave-Browser" / "User Data"
        elif b in ("edge", "microsoft-edge", "msedge"):
            base = app_local / "Microsoft" / "Edge" / "User Data"
        elif b == "chromium":
            base = app_local / "Chromium" / "User Data"
        else:
            raise ValueError(f"Unknown browser '{browser}' on Windows.")
        local_state = base / "Local State"
        profile_path = base / profile
        cookies_path = profile_path / "Network" / "Cookies"

    elif platform == "darwin":
        # macOS: Use Library/Application Support paths
        if b in ("chrome", "google-chrome"):
            base = home / "Library" / "Application Support" / "Google" / "Chrome"
        elif b == "brave":
            base = home / "Library" / "Application Support" / "BraveSoftware" / "Brave-Browser"
        elif b in ("edge", "microsoft-edge", "msedge"):
            base = home / "Library" / "Application Support" / "Microsoft Edge"
        elif b == "chromium":
            base = home / "Library" / "Application Support" / "Chromium"
        else:
            raise ValueError(f"Unknown browser '{browser}' on macOS.")
        local_state = base / "Local State"
        profile_path = base / profile
        cookies_path = profile_path / "Network" / "Cookies"

    else:
        # Linux removed per request
        raise OSError(f"Unsupported OS '{platform}'. This script supports only Windows and macOS.")

    return {
        "LOCAL_STATE_PATH": str(local_state),
        "PROFILE_PATH": str(profile_path),
        "COOKIES_PATH": str(cookies_path),
    }


banner=r'''
  /$$$$$$                      /$$       /$$                 /$$      /$$                                 /$$                        
 /$$__  $$                    | $$      |__/                | $$$    /$$$                                | $$                        
| $$  \__/  /$$$$$$   /$$$$$$ | $$   /$$ /$$  /$$$$$$       | $$$$  /$$$$  /$$$$$$  /$$$$$$$   /$$$$$$$ /$$$$$$    /$$$$$$   /$$$$$$ 
| $$       /$$__  $$ /$$__  $$| $$  /$$/| $$ /$$__  $$      | $$ $$/$$ $$ /$$__  $$| $$__  $$ /$$_____/|_  $$_/   /$$__  $$ /$$__  $$
| $$      | $$  \ $$| $$  \ $$| $$$$$$/ | $$| $$$$$$$$      | $$  $$$| $$| $$  \ $$| $$  \ $$|  $$$$$$   | $$    | $$$$$$$$| $$  \__/
| $$    $$| $$  | $$| $$  | $$| $$_  $$ | $$| $$_____/      | $$\  $ | $$| $$  | $$| $$  | $$ \____  $$  | $$ /$$| $$_____/| $$      
|  $$$$$$/|  $$$$$$/|  $$$$$$/| $$ \  $$| $$|  $$$$$$$      | $$ \/  | $$|  $$$$$$/| $$  | $$ /$$$$$$$/  |  $$$$/|  $$$$$$$| $$      
 \______/  \______/  \______/ |__/  \__/|__/ \_______/      |__/     |__/ \______/ |__/  |__/|_______/    \___/   \_______/|__/      
                                                                                                                                     
                                                                                                                                     
                                                                                                                                    
'''
print(banner)
parser=argparse.ArgumentParser(prog='Sus Cookie identifier',description='A tool to identify and manage suspicious cookies in browser databases.')
parser.add_argument('-b','--browser',help='browser name(brave,edge,chromium,chrome)',required=True,default='brave')
parser.add_argument("--profile", "-p", default="Default", help="profile folder name (Default, Profile 1, ...)")
args=parser.parse_args()
print("Welcome to Cookie Monster: Let's hunt some sus cookies!")

try:
    paths = get_browser_paths(browser=args.browser, profile=args.profile)
    print("Resolved paths:")
    for k, v in paths.items():
        print(f"{k} = {v}")
except Exception as e:
        print("Error:", e)
        sys.exit(1)
