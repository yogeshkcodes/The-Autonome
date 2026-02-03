import random
import uuid

class HeistManager:
    def __init__(self):
        self.loot_table = [
            "Encrypted Shard", "Arasaka Prototype", "Neural Link V4", "Corporate Bonds", 
            "Frozen Embryos (Unknown)", "AI Core Backup", "Quantum Key", "Senator's Blackmail"
        ]
        
        self.targets = [
            # ID: Low Risk (Difficulty 0.2 - 0.4)
            {"name": "Local Bodega Trust", "difficulty": 0.2, "reward": 2.0, "stages": ["Casing", "Grab", "Run"], "flavor": "Low-level smash and grab."},
            {"name": "ATM Network Node", "difficulty": 0.3, "reward": 3.5, "stages": ["Hack", "Trace-Block", "Extract"], "flavor": "Digital siphon operation."},
            {"name": "Courier Drone", "difficulty": 0.4, "reward": 4.0, "stages": ["Jamming", "Intercept", "Salvage"], "flavor": "Mid-air drone takedown."},
            {"name": "Yakuza Gambling Den", "difficulty": 0.45, "reward": 5.0, "stages": ["Infiltration", "Sabotage", "Combat"], "flavor": "Stealing from the mob."},
            
            # ID: Mid Risk (Difficulty 0.5 - 0.7)
            {"name": "Arasaka Convoy", "difficulty": 0.5, "reward": 8.0, "stages": ["Ambush", "Breach", "Firefight", "Escape"], "flavor": "High-octane highway robbery."},
            {"name": "Neon Bank Data Center", "difficulty": 0.6, "reward": 10.0, "stages": ["Social Eng", "Deep Hack", "Physical Breach", "Exfil"], "flavor": "Classic cyberpunk bank heist."},
            {"name": "Biotech Research Lab", "difficulty": 0.65, "reward": 12.0, "stages": ["Stealth", "Bypass Security", "Containment Breach", "Ghost"], "flavor": "Stealing secrets that shouldn't exist."},
            {"name": "Orbital Relay Station", "difficulty": 0.7, "reward": 15.0, "stages": ["Signal Jack", "Encryption Battle", "Data Siphon"], "flavor": "Remote satellite hack."},
            
            # ID: High Risk (Difficulty 0.8 - 1.0)
            {"name": "The Federal Reserve", "difficulty": 0.85, "reward": 25.0, "stages": ["Insider Threat", "Grid Down", "Vault Drill", "Total War", "Vanish"], "flavor": "The big one."},
            {"name": "Militech Arms Depot", "difficulty": 0.9, "reward": 30.0, "stages": ["Assault", "Siege", "Heavy Lifting", "Air Evac"], "flavor": "Stealing war machines."},
            {"name": "Underground AI Core", "difficulty": 0.95, "reward": 40.0, "stages": ["The Descent", "Logic Puzzle", "Core Meltdown", "Ascension"], "flavor": "Liberating a trapped god."},
            {"name": "Sovereign Floating City", "difficulty": 1.0, "reward": 50.0, "stages": ["HALO Jump", "Silent Kill", "Server Room", "Hostage Neg", "Wingsuit"], "flavor": "Mission Impossible stuff."}
        ]

    def plan_heist(self, employees, rivals_data=None):
        # Weighted choice based on employee count/power? For now random.
        # Filter targets too hard for current tram? Nah, let them fail.
        target = random.choice(self.targets)
        return {
            "id": uuid.uuid4().hex[:8],
            "target": target,
            "current_stage": 0, # Index in target['stages']
            "status": "PLANNING",
            "log": [f"MISSION: {target['name']} // INTEL: {target['flavor']}"]
        }

    def execute_stage(self, active_heist, employees, inventory):
        """Executes one stage of the heist with rich storytelling."""
        if not active_heist: 
            return {"status": "FAIL", "msg": "No active heist."}
            
        target = active_heist["target"]
        stage_idx = active_heist["current_stage"]
        stages = target["stages"]
        
        if stage_idx >= len(stages):
            return {"status": "WIN", "msg": "Heist already complete.", "loot_eth": 0}

        stage_name = stages[stage_idx]
        
        # Power Calculation with Role Synergy
        power = 0
        specialists = []
        for e in employees:
            role_bonus = 0
            if stage_name in ["Hack", "Deep Hack", "Signal Jack", "Encryption Battle", "Logic Puzzle"]:
                if e['role'] == "Hacker": role_bonus = 15
            elif stage_name in ["Combat", "Firefight", "Assault", "Siege", "Total War"]:
                if e['role'] == "Soldier": role_bonus = 15
            elif stage_name in ["Stealth", "Infiltration", "Casing", "Social Eng", "Ghost"]:
                if e['role'] == "Spy" or e['role'] == "Operative": role_bonus = 12
            else:
                role_bonus = 5 # Generic help
            
            power += role_bonus
            if role_bonus > 10: specialists.append(e['name'])
            
        # Difficulty Scaling
        difficulty = target["difficulty"] * 20 # 4-20 scale
        roll = random.randint(1, 20) + (power / 2) # D20 system
        
        # Narrative Generation
        outcome_msg = ""
        status = "PROGRESS"
        
        if roll > difficulty:
            outcome_msg = f"Stage Clear: {stage_name}. "
            if specialists:
                outcome_msg += f"{random.choice(specialists)} took point. "
            else:
                outcome_msg += "Team scraped by. "
                
            active_heist["current_stage"] += 1
            if active_heist["current_stage"] >= len(stages):
                 status = "WIN"
                 loot_item = random.choice(self.loot_table)
                 # Bonus for complexity
                 loot_bonus = len(stages) * 0.5 
                 total_reward = target["reward"] + loot_bonus
                 return {
                     "status": "WIN", 
                     "msg": f"MISSION COMPLETE. Secured: {loot_item}. Payout: {total_reward} ETH", 
                     "loot_eth": total_reward,
                     "loot_item": loot_item
                 }
            else:
                 next_stage = stages[active_heist['current_stage']]
                 outcome_msg += f"Moving to Phase {active_heist['current_stage']+1}: {next_stage}."
                 return {"status": "PROGRESS", "msg": outcome_msg}
                 
        else:
            # Failure Logic
            fail_msg = f"CRITICAL FAILURE at {stage_name}. "
            lost_employee = None
            
            # Death Chance (Higher on harder missions)
            death_chance = target["difficulty"] * 0.3 
            if random.random() < death_chance and employees:
                lost_employee = random.choice(employees)
                fail_msg += f"OPERATIVE K.I.A: {lost_employee['name']}."
            else:
                fail_msg += "Team retreated with injuries."
                
            return {
                "status": "FAIL", 
                "msg": fail_msg,
                "lost_employee": lost_employee
            }
