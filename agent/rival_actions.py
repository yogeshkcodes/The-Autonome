import random

class RivalActions:
    """
    Hostile actions that rival syndicates can take against the player.
    """
    
    @staticmethod
    def counter_heist(rival_name, rival_power, rival_aggression, player_treasury):
        """Rival attempts to steal from player."""
        if random.random() < rival_aggression * 0.1:
            steal_amount = min(player_treasury * 0.2, rival_power * 0.05)
            return {
                "success": True,
                "amount": steal_amount,
                "message": f"[THREAT]: {rival_name} breached our defenses! Lost {steal_amount:.2f} ETH."
            }
        return {"success": False}
    
    @staticmethod
    def market_warfare(rival_name, target_ticker):
        """Rival manipulates stock prices."""
        if random.random() < 0.15:
            direction = random.choice(["PUMP", "DUMP"])
            magnitude = random.uniform(0.1, 0.3)
            return {
                "success": True,
                "direction": direction,
                "magnitude": magnitude,
                "ticker": target_ticker,
                "message": f"[INTEL]: {rival_name} is {direction}ing ${target_ticker}!"
            }
        return {"success": False}
    
    @staticmethod
    def talent_poaching(rival_name, player_employees):
        """Rival recruits player's employees."""
        if player_employees and random.random() < 0.08:
            target = random.choice(player_employees)
            return {
                "success": True,
                "employee_id": target['id'],
                "employee_name": target['name'],
                "message": f"[BETRAYAL]: {target['name']} defected to {rival_name}!"
            }
        return {"success": False}
