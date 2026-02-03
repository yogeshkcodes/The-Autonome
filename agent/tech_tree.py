import random

class TechTree:
    """
    Research & Development System.
    Unlocks new capabilities and modifiers.
    """
    def __init__(self):
        self.upgrades = {
            "quantum_decrypt": {
                "name": "Quantum Decryption",
                "level": 0,
                "max_level": 3,
                "cost": 5.0,
                "effect": "heist_success_bonus",
                "desc": "Increases heist success rate by 10% per level"
            },
            "flash_loan_bots": {
                "name": "Flash Loan Bots",
                "level": 0,
                "max_level": 2,
                "cost": 3.0,
                "effect": "new_trade_type",
                "desc": "Unlocks high-risk flash loan arbitrage"
            },
            "lobbying_firm": {
                "name": "Lobbying Firm",
                "level": 0,
                "max_level": 2,
                "cost": 10.0,
                "effect": "reduce_sec_risk",
                "desc": "Reduces SEC investigation probability"
            },
            "neural_art_gen": {
                "name": "Neural Art Generator V2",
                "level": 0,
                "max_level": 3,
                "cost": 4.0,
                "effect": "art_price_boost",
                "desc": "Increases NFT sale prices by 20% per level"
            },
            "stealth_protocols": {
                "name": "Stealth Protocols",
                "level": 0,
                "max_level": 2,
                "cost": 7.0,
                "effect": "reduce_rival_attacks",
                "desc": "Makes you harder to detect by rivals"
            }
        }
        
    def can_research(self, upgrade_id, treasury):
        """Check if upgrade can be researched."""
        if upgrade_id not in self.upgrades:
            return False, "Unknown upgrade"
        
        upgrade = self.upgrades[upgrade_id]
        if upgrade["level"] >= upgrade["max_level"]:
            return False, "Max level reached"
        
        cost = upgrade["cost"] * (upgrade["level"] + 1)  # Scaling cost
        if treasury < cost:
            return False, f"Insufficient funds. Need {cost} ETH"
        
        return True, cost
    
    def research(self, upgrade_id):
        """Upgrade a technology."""
        self.upgrades[upgrade_id]["level"] += 1
        return self.upgrades[upgrade_id]["level"]
    
    def get_modifier(self, effect_type):
        """Get total modifier for a specific effect."""
        total = 0
        for upgrade in self.upgrades.values():
            if upgrade["effect"] == effect_type:
                total += upgrade["level"] * 0.1  # 10% per level
        return total
    
    def get_status(self):
        """Return research status for UI."""
        return {
            uid: {
                "name": u["name"],
                "level": u["level"],
                "max": u["max_level"],
                "desc": u["desc"]
            }
            for uid, u in self.upgrades.items()
        }
