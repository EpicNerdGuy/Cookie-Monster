import os
import sys
import sqlite3
import argparse
from datetime import datetime
import shutil
import logging 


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
parser.add_argument('-f','--file',help='Path to the browser cookie database file (e.g., Cookies for Chrome, cookies.sqlite for Firefox).',required=True)
args=parser.parse_args()
print("Welcome to Cookie Monster: Let's hunt some sus cookies!")
file=args.file 
if args.exit_now:
    print("Exiting as per user request.")
    sys.exit(0)
if not file:
    print('Error: no file path provided. Use -f or --file to specify the database file path')
    sys.exit(0)
if not os.path.exists(file):
    print(f'Error: file {file} does not exist.')
    sys.exit(0)

