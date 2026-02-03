
import random
import uuid

class RivalSyndicate:
    def __init__(self, name, style, color, description):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.style = style  # 'Aggressive', 'Corporate', 'Cyber-Cult'
        self.color = color
        self.description = description
        self.power = random.randint(20, 80) # Military Strength
        self.treasury = random.uniform(5.0, 50.0) # ETH
        self.aggression = random.uniform(0.1, 1.0) # propensity to attack

    def grow(self):
        """Simulate rival faction developing over time."""
        growth = random.uniform(0.1, 0.8)
        self.power += growth
        self.treasury += growth * 0.1
        
        # Spend money to buy power (Industrialize the mafia)
        if self.treasury > 15 and random.random() < 0.4:
             self.power += 10 
             self.treasury -= 5
             return f"{self.name} hired a PMC battalion."
             
        if self.power > 100:
             self.aggression += 0.05 # Power corrupts
             
        return None

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "style": self.style,
            "color": self.color,
            "power": self.power,
            "treasury": self.treasury,
            "aggression": self.aggression,
            "desc": self.description
        }

class SimulationManager:
    def __init__(self):
        self.rivals = [
            RivalSyndicate("Arasaka_Black_Ops", "Corporate", "red", "High-tech para-military wing of the conglomerate."),
            RivalSyndicate("Neon_Dragons_Yakuza", "Aggressive", "yellow", "Old-school honor meets cybernetic blades."),
            RivalSyndicate("The_Null_Set_Cult", "Cyber-Cult", "purple", "Worshipping the AI Singularity from the sewers."),
            RivalSyndicate("Militech_Sec", "Corporate", "orange", "Government-backed weapons manufacturers."),
            RivalSyndicate("Lazarus_Collective", "Hacker", "cyan", "Decentralized anarchist node.")
        ]
        self.world_events = []
        self.market_trend = 1.0
        self.cycle_count = 0
        self.tickers = [
            {"symbol": "AI", "price": 120.0},
            {"symbol": "CYBR", "price": 45.0},
            {"symbol": "DATA", "price": 80.0},
            {"symbol": "CORP", "price": 210.0},
            {"symbol": "BIO", "price": 65.0}
        ]

    def update(self, cycle, user_power):
        """Runs one turn of the world simulation."""
        logs = []
        self.cycle_count = cycle
        
        # 1. Update Rivals
        for rival in self.rivals:
            action = rival.grow()
            if action:
                logs.append(f"INTEL: {action}")
            
            # Chatty Rivals (More "Mafia" Dialogue)
            if random.random() < 0.05:
                 msgs = [
                     f"intercepted encrypted comms from {rival.name}: 'The user is weak. We strike soon.'",
                     f"{rival.name} is buying up all the GPUs in Sector 9.",
                     f"{rival.name} just bribed a Senator. Influence rising.",
                     f"{rival.name} assassinated a rival CEO publicly.",
                     f"{rival.name} is deploying hunter-killer drones near your subnet.",
                     f"{rival.name}: 'We will own everything. Resistance is value-subtracted.'"
                 ]
                 logs.append(random.choice(msgs))
            
            # ATTACK LOGIC (More Dominance)
            # If rival is much stronger and aggressive, they attack
            if rival.power > user_power * 1.5 and random.random() < (rival.aggression * 0.15):
                damage = int(rival.power * 0.1)
                logs.append(f"⚠ WAR DECLARED: {rival.name} IS SIEGING YOUR NODES! (-{damage} Power)")
                return {"type": "RAID", "attacker": rival, "damage": damage, "logs": logs}

        # 2. Update Market Tickers (Wall Street Logic)
        stock_updates = []
        for ticker in self.tickers:
            change = random.uniform(-0.05, 0.05) * self.market_trend
            ticker["price"] *= (1 + change)
            ticker["price"] = max(0.1, ticker["price"]) # No zero
            
            # Volatility check
            if abs(change) > 0.04:
                direction = "SURGED" if change > 0 else "PLUNGED"
                stock_updates.append(f"MARKET ALERT: ${ticker['symbol']} {direction} to {ticker['price']:.2f}")

        if stock_updates and random.random() < 0.3:
            logs.append(random.choice(stock_updates))

        if stock_updates and random.random() < 0.3:
            logs.append(random.choice(stock_updates))

        # 3. CHAOS ENGINE (Crisis & Techno-Events)
        if random.random() < 0.06:
            events = [
                {"name": "SEC Sweep", "effect": 0.5, "dmg_type": "TREASURY", "amt": 2.0, "msg": "CRISIS: Regulatory crackdown on DeFi pools. Assets frozen (-2.0 ETH)."},
                {"name": "Zero-Day Exploit", "effect": 0.7, "dmg_type": "POWER", "amt": 15, "msg": "CRITICAL: Smart Contract vulnerability exploited. Drone fleet compromised (-15 Power)."},
                {"name": "Governance Fork", "effect": 0.9, "dmg_type": "NONE", "amt": 0, "msg": "ALERT: DAO voting for hard fork. Network congestion high."},
                {"name": "Quantum Bull Run", "effect": 2.5, "dmg_type": "NONE", "amt": 0, "msg": "EUPHORIA: Quantum-resistant ledger announced. Markets going parabolic!"},
                {"name": "Utility Token Collapse", "effect": 0.4, "dmg_type": "TREASURY", "amt": 1.5, "msg": "PANIC: Native token de-pegged. Liquidity crisis (-1.5 ETH)."},
                {"name": "Generative Renaissance", "effect": 1.3, "dmg_type": "NONE", "amt": 0, "msg": "TREND: AI Art winning prestige awards. NFT demand spiking."}
            ]
            ev = random.choice(events)
            self.market_trend = ev["effect"]
            self.world_events.append(ev["name"])
            logs.append(f"GLOBAL EVENT: {ev['msg']} (Trend: {self.market_trend}x)")
            
            # Direct System Damage (The "Loss" the user asked for)
            if ev["dmg_type"] == "TREASURY":
                # Signal to main loop to drain funds (simulated here via log, handled in brain via balance sync or explicit penalty if linked)
                pass 
            
        # 4. Market Bleed (Slow death if trend is bad)
        if self.market_trend < 0.8 and random.random() < 0.2:
             logs.append("MARKET: Bear market persisting. Portfolio value down 2%.")

        # Slowly revert trend to mean
        if self.market_trend > 1.0: self.market_trend -= 0.01
        if self.market_trend < 1.0: self.market_trend += 0.01

        return {
            "type": "UPDATE", 
            "logs": logs, 
            "market_trend": self.market_trend,
            "tickers": self.tickers,
            "latest_event": self.world_events[-1] if self.world_events else None
        }
