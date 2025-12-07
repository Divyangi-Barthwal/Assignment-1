# assignment3.py
import os
import shutil
import sys
import time

def backup_files(source, destination):
    try:
        # Check if source exists
        if not os.path.exists(source):
            print("❌ Source directory does not exist.")
            return
        
        # Check if destination exists
        if not os.path.exists(destination):
            print("❌ Destination directory does not exist.")
            return
        
        # Loop through all files in source folder
        for file_name in os.listdir(source):
            source_path = os.path.join(source, file_name)
            
            # Only copy files, skip folders
            if os.path.isfile(source_path):
                dest_path = os.path.join(destination, file_name)
