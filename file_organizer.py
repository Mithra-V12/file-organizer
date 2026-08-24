"""
Background File Organizer - Real-Time Folder Monitor
Watches your Downloads folder. Sorts files automatically.
Run once. Never manually organize again.
"""

import os
import time
import shutil
from pathlib import Path

# ===== CONFIGURATION =====
# Change this to the folder you want to watch
WATCH_FOLDER = str(Path.home() / "Downloads")

# How often to check (seconds)
CHECK_INTERVAL = 2

# Sorting rules: Folder name -> file extensions
RULES = {
    "📷 Images": ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp', '.svg', '.ico'],
    "📄 Documents": ['.pdf', '.docx', '.doc', '.txt', '.xlsx', '.xls', '.pptx', '.ppt', '.csv', '.md'],
    "🎬 Videos": ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm'],
    "🎵 Music": ['.mp3', '.wav', '.aac', '.flac', '.ogg', '.m4a'],
    "📦 Archives": ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2', '.xz'],
    "💻 Code": ['.py', '.js', '.html', '.css', '.json', '.xml', '.cpp', '.java', '.c', '.h', '.go', '.rs'],
    "⚙️ Programs": ['.exe', '.msi', '.sh', '.bat', '.cmd', '.app', '.dmg'],
    "📁 Others": []  # Anything not matched above
}

# ===== MAIN CODE =====
class FileOrganizer:
    def __init__(self, folder):
        self.folder = folder
        self.seen_files = set()
        self.total_sorted = 0
        
    def get_target_folder(self, filename):
        """Determine which folder this file belongs to"""
        ext = Path(filename).suffix.lower()
        
        for folder_name, extensions in RULES.items():
            if ext in extensions:
                return folder_name
        
        return "📁 Others"
    
    def organize_file(self, filename):
        """Move a single file to its proper folder"""
        source = os.path.join(self.folder, filename)
        
        # Skip if not a file or doesn't exist
        if not os.path.isfile(source):
            return False
        
        # Get destination folder
        dest_name = self.get_target_folder(filename)
        dest_path = os.path.join(self.folder, dest_name)
        
        # Create folder if needed
        os.makedirs(dest_path, exist_ok=True)
        
        # Move the file
        destination = os.path.join(dest_path, filename)
        
        # Handle duplicate filenames
        if os.path.exists(destination):
            name, ext = os.path.splitext(filename)
            counter = 1
            while os.path.exists(os.path.join(dest_path, f"{name}_{counter}{ext}")):
                counter += 1
            destination = os.path.join(dest_path, f"{name}_{counter}{ext}")
        
        shutil.move(source, destination)
        self.total_sorted += 1
        return True
    
    def scan_and_organize(self):
        """Check for new files and organize them"""
        current_files = set()
        
        for item in os.listdir(self.folder):
            item_path = os.path.join(self.folder, item)
            
            # Only care about files, not folders
            if os.path.isfile(item_path):
                current_files.add(item)
                
                # New file detected?
                if item not in self.seen_files:
                    if self.organize_file(item):
                        print(f"✓ Sorted: {item}")
        
        self.seen_files = current_files
    
    def run(self):
        """Main loop - runs forever"""
        print("=" * 50)
        print("   📁 BACKGROUND FILE ORGANIZER")
        print("=" * 50)
        print(f"Watching: {self.folder}")
        print(f"Check every: {CHECK_INTERVAL} seconds")
        print("Press Ctrl+C to stop")
        print("=" * 50)
        
        # First pass - organize existing files
        print("\n📦 Organizing existing files...")
        self.scan_and_organize()
        
        print(f"\n✅ Done! Sorted {self.total_sorted} files.")
        print("🔄 Now monitoring for new files...\n")
        
        # Main monitoring loop
        try:
            while True:
                self.scan_and_organize()
                time.sleep(CHECK_INTERVAL)
        except KeyboardInterrupt:
            print("\n\n👋 File Organizer stopped.")
            print(f"📊 Total files sorted this session: {self.total_sorted}")

# ===== RUN =====
if __name__ == "__main__":
    # Check if folder exists
    if not os.path.exists(WATCH_FOLDER):
        print(f"Error: Folder '{WATCH_FOLDER}' not found!")
        print("Please update WATCH_FOLDER in the code.")
    else:
        organizer = FileOrganizer(WATCH_FOLDER)
        organizer.run()