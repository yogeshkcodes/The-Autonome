import os
import json
import random
import logging

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AssetManager")

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
MANIFEST_FILE = os.path.join(DATA_DIR, "asset_manifest.json")

# The path where the user has the 4k+ images
# We assume the user runs the agent from `d:\SOIP\TheAutonome` or similar, 
# and the dashboard is at `../dashboard`.
# Or absolute: D:\SOIP\TheAutonome\dashboard\public\art\dataset\cyberpunk
IMAGE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "../dashboard/public/art/dataset/cyberpunk"))

class AssetManager:
    def __init__(self):
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
            
        self.state = self._load_state()
        self._scan_assets()
        
    def _load_state(self):
        if os.path.exists(MANIFEST_FILE):
            with open(MANIFEST_FILE, "r") as f:
                return json.load(f)
        return {"current_index": 0, "total_assets": 0, "minted_count": 0}

    def _save_state(self):
        with open(MANIFEST_FILE, "w") as f:
            json.dump(self.state, f, indent=4)

    def _scan_assets(self):
        """Scans the directory and sorts files to ensure deterministic order."""
        if not os.path.exists(IMAGE_DIR):
            logger.error(f"Asset Directory Not Found: {IMAGE_DIR}")
            self.assets = []
            return

        # Get all valid images
        files = [f for f in os.listdir(IMAGE_DIR) if f.lower().endswith(('.jpg', '.png', '.jpeg', '.gif'))]
        # Sort them legally/alphabetically so "sequential" means the same thing every time
        self.assets = sorted(files)
        
        count = len(self.assets)
        self.state["total_assets"] = count
        if count != self.state.get("total_assets", 0):
             logger.info(f"Asset Library Updated: {count} images found.")
        self._save_state()

    def get_status(self):
        return {
            "current_index": self.state["current_index"],
            "total": len(self.assets),
            "progress_percent": (self.state["current_index"] / len(self.assets)) * 100 if self.assets else 0
        }
        
    def peek_next_asset(self):
        """Returns the next asset without incrementing the pointer."""
        if not self.assets:
             return None, "NO_ASSETS"
        idx = self.state["current_index"]
        if idx >= len(self.assets): idx = 0 # loop
        filename = self.assets[idx]
        return f"/art/dataset/cyberpunk/{filename}", "OK"

    def get_next_asset(self):
        """Returns the next asset in the sequence and increments pointer."""
        if not self.assets:
            return None, "NO_ASSETS_FOUND"

        idx = self.state["current_index"]
        
        # Check if we are done
        if idx >= len(self.assets):
            # Loop or Stop? For now, we'll wrap around but maybe warn?
            # User said "not all together", "one by one".
            # Usually users want to know when it's done. 
            # I'll wrap for infinite uptime but log it.
            logger.warning("All assets minted! Restarting sequence loop.")
            self.state["current_index"] = 0
            idx = 0
            
        filename = self.assets[idx]
        
        # Increment
        self.state["current_index"] += 1
        self.state["minted_count"] += 1
        self._save_state()
        
        # Return logical path for frontend
        # Frontend is at dashboard/public, so path is /art/dataset/cyberpunk/...
        return f"/art/dataset/cyberpunk/{filename}", "OK"

    def reset_manifest(self):
        self.state["current_index"] = 0
        self.state["minted_count"] = 0
        self._save_state()
        logger.info("Asset Manifest Reset.")

if __name__ == "__main__":
    # Test
    am = AssetManager()
    print(f"Status: {am.get_status()}")
    print(f"Next: {am.get_next_asset()}")
