import os
import json
import random
import logging

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
BRAIN_STATE_FILE = os.path.join(DATA_DIR, "learning_state.json")

class LearningEngine:
    def __init__(self):
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)
        
        # Base Actions
        self.actions = ["RECRUIT", "PLAN_HEIST", "MINT_ART"]
        
        # Capability Tree (Unlocks at certain levels)
        self.unlocks = {
            "AGGRESSION": {
                3: "INTIMIDATE_RIVAL",
                5: "CYBER_WARFARE",
                10: "HOSTILE_TAKEOVER"
            },
            "CREATIVITY": {
                3: "HYPE_MARKETING",
                5: "ARBITRAGE_TRADING",
                10: "CREATE_DAO"
            },
            "INFLUENCE": { # Gained via Recruiting
                3: "BRIBE_AUTHORITY",
                5: "CORPORATE_ESPIONAGE",
                10: "POLITICAL_LOBBYING"
            }
        }
        
        self.state = self._load_state()

    def _load_state(self):
        defaults = {
            "cycle": 0,
            "weights": { "RECRUIT": 1.0, "PLAN_HEIST": 1.0, "MINT_ART": 1.0 },
            "xp": { "AGGRESSION": 0, "CREATIVITY": 0, "INFLUENCE": 0 },
            "levels": { "AGGRESSION": 1, "CREATIVITY": 1, "INFLUENCE": 1 },
            "unlocked_abilities": [],
            "epsilon": 0.2, # Exploration rate
            "history": []
        }
        
        if os.path.exists(BRAIN_STATE_FILE):
            with open(BRAIN_STATE_FILE, "r") as f:
                data = json.load(f)
                # Merge defaults for backward compatibility
                for k, v in defaults.items():
                    if k not in data:
                        data[k] = v
                return data
        return defaults

    def _save_state(self):
        with open(BRAIN_STATE_FILE, "w") as f:
            json.dump(self.state, f, indent=4)

    def gain_xp(self, category, amount):
        """Adds XP and handles Level Ups."""
        self.state["xp"][category] += amount
        
        # Simple Level Formula: Level = sqrt(XP) or just /100
        # Let's do: Level N requires N * 100 XP total? 
        # Simpler: Level Up every 50 XP
        new_level = 1 + int(self.state["xp"][category] / 50)
        
        if new_level > self.state["levels"][category]:
            self.state["levels"][category] = new_level
            self._check_unlocks(category, new_level)
            return True, f"LEVEL UP! {category} is now Level {new_level}"
            
        self._save_state()
        return False, None

    def _check_unlocks(self, category, level):
        """Checks if new abilities are unlocked."""
        potential = self.unlocks.get(category, {})
        if level in potential:
            ability = potential[level]
            if ability not in self.state["unlocked_abilities"]:
                self.state["unlocked_abilities"].append(ability)
                # Also add to weights so it can be selected
                self.state["weights"][ability] = 1.0 
                self.actions.append(ability) # Add to possible actions
                return ability
        return None

    def select_action(self):
        """Epsilon-Greedy Action Selection"""
        self.state["cycle"] += 1
        
        # Refresh actions list from weights keys (to include unlocked ones)
        available_actions = list(self.state["weights"].keys())
        
        # Exploration
        if random.random() < self.state["epsilon"]:
            action = random.choice(available_actions)
            decision_type = "EXPLORE"
        else:
            # Exploitation
            max_weight = max(self.state["weights"].values())
            best_actions = [k for k, v in self.state["weights"].items() if v == max_weight]
            action = random.choice(best_actions)
            decision_type = "EXPLOIT"
            
        self._save_state()
        return action, decision_type

    def update_policy(self, action, reward):
        current_w = self.state["weights"].get(action, 1.0)
        alpha = 0.1
        new_w = max(0.1, current_w + (alpha * reward))
        self.state["weights"][action] = new_w
        
        # Assign XP based on action type
        xp_gain = 10 if reward > 0 else 2
        level_up_msg = None
        
        if action in ["PLAN_HEIST", "EXECUTE_HEIST", "CYBER_WARFARE"]:
            leveled, msg = self.gain_xp("AGGRESSION", xp_gain)
        elif action in ["MINT_ART", "ARBITRAGE_TRADING", "HYPE_MARKETING"]:
            leveled, msg = self.gain_xp("CREATIVITY", xp_gain)
        elif action in ["RECRUIT", "BRIBE_AUTHORITY", "CORPORATE_ESPIONAGE"]:
            leveled, msg = self.gain_xp("INFLUENCE", xp_gain)
        else:
            leveled, msg = False, None
            
        self.state["history"].append({
            "cycle": self.state["cycle"],
            "action": action,
            "reward": reward,
            "new_weight": new_w,
            "level_event": msg if leveled else None
        })
        if len(self.state["history"]) > 50:
            self.state["history"].pop(0)
            
        self._save_state()
        return new_w, msg

    def get_brain_stats(self):
        total_w = sum(self.state["weights"].values())
        probs = {k: (v/total_w)*100 for k,v in self.state["weights"].items()}
        
        # Determine Mood
        levels = self.state["levels"]
        dominant = max(levels, key=levels.get)
        
        if dominant == "INFLUENCE":
            era = "EXPANSIONIST"
            color = "green"
        elif dominant == "AGGRESSION":
            era = "WARLORD"
            color = "red"
        else:
            era = "VISIONARY"
            color = "purple"
            
        return {
            "probabilities": probs,
            "intelligence": sum(levels.values()) * 10, # arbitrary IQ
            "era": era,
            "era_color": color,
            "levels": levels,
            "xp": self.state["xp"],
            "unlocks": self.state["unlocked_abilities"]
        }

if __name__ == "__main__":
    le = LearningEngine()
    print(le.select_action())
    print(le.gain_xp("AGGRESSION", 150)) # Should level up
    print(le.get_brain_stats())
