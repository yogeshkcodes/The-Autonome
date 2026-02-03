import random
import os
import glob

class BlackMarket:
    def __init__(self):
        self.catalog = {
            "Specter_Camo": {"price": 1.5, "desc": "+20% Extraction Success", "effect": "extraction_boost"},
            "Neural_Overclock": {"price": 1.0, "desc": "+15% Breach Success", "effect": "breach_boost"},
            "Auto_Turret": {"price": 3.0, "desc": "+50 Defense vs Rivals", "effect": "defense_boost"},
            "Insider_Intel": {"price": 0.5, "desc": "Reveals Rival Locations", "effect": "intel_boost"}
        }
        self.assets = {} # {asset_path: {owner: str, price: float, status: 'LOCKED'|'OPEN', 'id': str}}
        self._initialize_assets()

    def _initialize_assets(self):
        """Loads assets from the CyberVerse dataset into the market system."""
        dataset_path = r"D:\SOIP\TheAutonome\dashboard\public\art\dataset\CyberVerse(Cyberpunk_ImagesDataset)"
        if not os.path.exists(dataset_path):
            print(f"Warning: Dataset path not found: {dataset_path}")
            return

        extensions = ['*.jpg', '*.jpeg', '*.png', '*.gif']
        files = []
        for ext in extensions:
            files.extend(glob.glob(os.path.join(dataset_path, ext)))
        
        for f in files:
            # Create a unique ID from the filename
            filename = os.path.basename(f)
            asset_id = filename.split('.')[0]
            
            # Web-accessible path
            web_path = f.replace("\\", "/")
            if "public/" in web_path:
                web_path = "/" + web_path.split("public/", 1)[1]
            
            self.assets[asset_id] = {
                "id": asset_id,
                "path": web_path,
                "owner": "SYSTEM",
                "price": round(random.uniform(0.1, 5.0), 3),
                "status": "LOCKED",
                "security_level": random.randint(1, 100) # Difficulty to steal
            }

    def get_market_state(self):
        return {
            "catalog": self.catalog,
            "assets": self.assets
        }

    def buy_item(self, item_name, current_balance, buyer_id="USER"):
        """Buy a utility item from the static catalog."""
        if item_name not in self.catalog:
            return {"success": False, "msg": "Item not found."}
        
        item = self.catalog[item_name]
        if current_balance >= item["price"]:
            return {"success": True, "item": item_name, "cost": item["price"], "msg": f"Purchased {item_name}."}
        else:
            return {"success": False, "msg": "Insufficient Funds."}

    def attempt_heist(self, asset_id, agent_name="USER"):
        """Attempt to steal an asset from the system or another agent."""
        if asset_id not in self.assets:
            return {"success": False, "msg": "Asset target lost."}
        
        asset = self.assets[asset_id]
        
        # Calculate success chance
        # Base chance 30%, modified by asset security. High security = lower chance.
        security_factor = asset["security_level"] / 200 # 0.005 to 0.5
        chance = 0.4 - security_factor
        
        roll = random.random()
        
        if roll < chance:
            previous_owner = asset["owner"]
            asset["owner"] = agent_name
            asset["status"] = "OPEN" # Unlocked after stealing
            return {
                "success": True, 
                "msg": f"HEIST SUCCESSFUL! {agent_name} seized {asset_id} from {previous_owner}.",
                "asset": asset
            }
        else:
            # Random penalty mechanism could go here
            return {
                "success": False, 
                "msg": f"HEIST FAILED. {agent_name} detected by ICE countermeasures."
            }

    def trade_asset(self, asset_id, buyer_name, bid_amount):
        """Legitimate purchase of an asset."""
        if asset_id not in self.assets:
            return {"success": False, "msg": "Asset not found."}
        
        asset = self.assets[asset_id]
        
        if bid_amount >= asset["price"]:
            seller = asset["owner"]
            asset["owner"] = buyer_name
            # simplified: price goes up after every trade
            asset["price"] = round(asset["price"] * 1.2, 3) 
            return {
                "success": True,
                "msg": f"TRANSACTION VERIFIED. {buyer_name} acquired {asset_id} from {seller}."
            }
        
        return {"success": False, "msg": "Insufficient funds or bid rejected."}
