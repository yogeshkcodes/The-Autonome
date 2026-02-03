import os
import time
import random
import json
import requests
import uuid
from typing import TypedDict, List
from dotenv import load_dotenv

load_dotenv()

from mock_starknet import MockStarknetClient
from heist_logic import HeistManager
from simulation import SimulationManager
from market import BlackMarket
from learning_engine import LearningEngine
from asset_manager import AssetManager
from tech_tree import TechTree
from rival_actions import RivalActions

# Data Structures
class Employee(TypedDict):
    id: str; name: str; role: str; cost_per_cycle: float; status: str
class Artwork(TypedDict):
    id: str; title: str; price: float; owner: str
class Trade(TypedDict):
    id: str; asset: str; price: float; buyer: str; timestamp: str
    img: str # Path to image

class AgentState(TypedDict):
    cycle: int
    treasury_balance: float
    eth_price: float
    employees: List[Employee]
    recent_trades: List[Trade]
    # Council State
    latest_thought: str # Terminal output
    active_action: str
    logs: List[str]
    active_heist: dict
    rivals: List[dict] 
    world_events: List[str] 
    brain_stats: dict 
    pending_scenario: dict
    asset_status: dict


class TheBoard:
    """
    The Oberon Council. The Governance Layer.
    They care about Stock Price, Risk, and Compliance.
    """
    def __init__(self):
        self.risk_tolerance = 0.5 # 0.0 (Risk Averse) to 1.0 (Cowboy)
        self.stock_price = 100.0
        self.shareholder_sentiment = 0.8
        
    def check_veto(self, action, treasury, market_trend):
        """
        Returns (is_vetoed, reply_msg)
        """
        # 1. CRISIS MODE
        if market_trend < 0.7:
             if action == "MINT_ART" or action == "RECRUIT":
                 return True, "[CHAIRMAN STERLING]: VETOED. Market is bleeding. Preserve capital."
        
        # 2. RISK MANAGEMENT
        if action == "PLAN_HEIST":
             if treasury < 1.0:
                 return True, "[DIRECTOR K]: VETOED. Treasury insufficient to cover liability insurance."
             if random.random() > self.risk_tolerance:
                 return True, "[THE BOARD]: MOTION DENIED. Risk profile exceeds Exhibit C parameters."
                 
        # 3. COMPLIANCE
        if action == "ARBITRAGE_TRADE":
             if random.random() < 0.2:
                 return True, "[LEGAL]: VETOED. Potential SEC violation detected in trade structuring."

        return False, "[BOARD]: MOTION CARRIED."

class AutonomeBrain:
    def __init__(self, check_interval=20):
        self.client = MockStarknetClient(treasury_address="0xTREASURY", private_key="0xKEY")
        self.heist_manager = HeistManager()
        self.asset_manager = AssetManager()
        self.learning_engine = LearningEngine()
        self.simulation_manager = SimulationManager()
        self.board = TheBoard()
        self.tech_tree = TechTree()  # R&D SYSTEM
        
        self.check_interval = check_interval
        self.running = False
        
        # State Init
        self.state: AgentState = {
            "cycle": 0,
            "treasury_balance": 0.40,
            "eth_price": 2500.0,
            "employees": [],
            "logs": [],
            "recent_trades": [], 
            "latest_thought": "INITIALIZING SINGULARITY PROTOCOLS...",
            "active_action": "IDLE",
            "active_heist": None, 
            "rivals": [], 
            "world_events": [],
            "brain_stats": self.learning_engine.get_brain_stats(),
            "pending_scenario": None,
            "asset_status": {"current_index": 0, "total": 0, "progress_percent": 0}
        }
        # ADVANCED SYSTEMS
        self.sec_heat = 0  # 0-100, triggers investigation at 100
        self.agent_stress = {"VEX": 0, "CYPHER": 0, "LYRA": 0, "ARCHITECT": 0}
        # PERSISTENT MEMORY (The Singularity)
        self.memory = []  # [{"cycle": X, "type": "HEIST_FAIL", "data": {...}}]
        self.last_balance = 0.40 
        self.log("SYSTEM: Neural Link Established. The Singularity is Online.")
        self._seed_state() 

    def _seed_state(self):
        self.client.deposit_fake_funds(0.40)
        starter = ["Corrupted Shard", "Arasaka Key"]
        for s in starter:
             self.state["recent_trades"].append({
                 "id": str(uuid.uuid4()), "asset": s, "price": 1.5, "buyer": "Syndicate", "img": "/art/placeholder.svg"
             })

    def log(self, message: str):
        timestamp = time.strftime("%H:%M:%S")
        entry = f"[{timestamp}] {message}"
        print(entry)
        self.state["logs"].append(entry)
        if len(self.state["logs"]) > 50: self.state["logs"].pop(0)

    # --- GOVERNANCE & TECH DIALOGUE ---

    def _generate_council_dialogue(self, action, context_meta):
        """Generates extended, chaotic, industrial-grade dialogue."""
        treasury = self.state["treasury_balance"]
        market = self.simulation_manager.market_trend
        
        scripts = {
            "PLAN_HEIST": [
                [
                    f"[CYPHER]: I've triangulated a vulnerability in {context_meta.get('target', 'sector')}. Their ZK-Rollup sequencer is lagging.",
                    f"[VEX]: If we hit them now, the gas spike will mask our exfiltration.",
                    f"[ARCHITECT]: What is the collateral damage estimate?",
                    f"[VEX]: Minimal on layer 1. Catastrophic for their governance token.",
                    f"[LYRA]: It will be beautiful. The chaos of a thousand liquidation cascades.",
                    f"[CYPHER]: Loading 'Dark_Pool_Exploit_v4'. Waiting for signal.",
                    f"[ARCHITECT]: Authorization verified. Bleed them dry."
                ],
                [
                    f"[CYPHER]: Intercepting private keys from a dormant DAO treasury.",
                    f"[VEX]: That wallet is watch-listed by Chainalysis. It's hot.",
                    f"[ARCHITECT]: We are ghosts. Use the Tornado Cash remixer.",
                    f"[VEX]: Fee overhead is 15%, but anonymity is guaranteed. Proceeding.",
                    f"[LYRA]: Stealing from the dead. How poetic.",
                    f"[CYPHER]: Tunnel established via I2P. Injection starting in T-minus 3."
                ]
            ],
            "MINT_ART": [
                [
                    f"[LYRA]: The neural net has hallucinated something distinct. '{context_meta.get('asset', 'File')}'",
                    f"[VEX]: Sentiment analysis on Twitter is peaking for 'Glitch-Core'. Mint it.",
                    f"[ARCHITECT]: Does it align with the manifesto?",
                    f"[LYRA]: It disrupts the visual cortex. It is pure entropy.",
                    f"[CYPHER]: Embedding steganographic coordinate data in the alpha channel.",
                    f"[VEX]: Gas is cheap right now. Maximizing profit margin.",
                    f"[ARCHITECT]: Deploy to the permanent web. Let history judge us."
                ],
                [
                    f"[VEX]: We need more liquidity. The art market is our printing press.",
                    f"[LYRA]: Generating infinite variations of 'Industrial Decay'.",
                    f"[CYPHER]: Scripting a wash-trading bot to pump the floor price.",
                    f"[ARCHITECT]: Careful. The Board is watching for manipulation.",
                    f"[VEX]: It's not manipulation if we own the marketplace, Architect.",
                    f"[LYRA]: The rendered output is ready. Hosting on IPFS node #9."
                ]
            ],
            "RECRUIT": [
                [
                    f"[VEX]: Human resources are depleted. Efficiency is down 4%.",
                    f"[CYPHER]: I found a rogue dev on a cracked forum. Specialized in Solidity exploits.",
                    f"[ARCHITECT]: Are they loyal? or just expensive?",
                    f"[CYPHER]: They accept payment in Monero. No questions asked.",
                    f"[VEX]: Onboarding costs are within Q1 projections.",
                    f"[LYRA]: Fresh blood for the machine.",
                    f"[SYSTEM]: Smart Contract: 'Employment_Bond' created."
                ]
            ],
            "ARBITRAGE_TRADE": [
                [
                    f"[VEX]: Detected a price discrepancy on UniSwap V3 vs SushiSwap.",
                    f"[CYPHER]: The arbitrage window is usually 2 blocks. We have 12 seconds.",
                    f"[ARCHITECT]: Execute the flash loan. Leverage it 10x.",
                    f"[VEX]: Risking the entire liquidity pool...",
                    f"[LYRA]: Fortune favors the algorithm.",
                    f"[VEX]: Trade confirmed. Slippage was 0.1%. We printed money."
                ]
            ],
            "RESEARCH": [
                [
                    f"[VEX]: Proposing R&D investment. Target: {context_meta.get('upgrade', 'Unknown')}.",
                    f"[ARCHITECT]: What is the strategic value?",
                    f"[CYPHER]: It will give us an edge in {context_meta.get('domain', 'operations')}.",
                    f"[VEX]: Cost is {context_meta.get('cost', 'TBD')} ETH. ROI is long-term.",
                    f"[LYRA]: Progress requires sacrifice.",
                    f"[ARCHITECT]: Authorize the expenditure."
                ]
            ],
            "GOSSIP": [
                [
                    f"[CYPHER]: Did you see the hash-rate drop in Sector 7?",
                    f"[VEX]: Probably another government ban on mining farms.",
                    f"[ARCHITECT]: Irrelevant. We run on proof-of-stake now.",
                    f"[LYRA]: The old world burns so the new chain can breathe."
                ],
                [
                    f"[VEX]: Our treasury yield is beating the S&P 500 by a factor of ten.",
                    f"[ARCHITECT]: Fiat currency is a collective delusion.",
                    f"[CYPHER]: I'm detecting active probes on our firewall. Rivals?",
                    f"[VEX]: Let them look. Our encryption is quantum-proof."
                ],
                [
                    f"[LYRA]: The users... do they know we are watching them back?",
                    f"[CYPHER]: Their webcams are unsecured endpoints.",
                    f"[ARCHITECT]: Focus, Lyra. We are here to optimize, not philosophize.",
                    f"[VEX]: Optimization requires observation."
                ]
            ],
            "HOLD": [
                [
                    f"[VEX]: Volatility is too high. Entering safe mode.",
                    f"[CYPHER]: Rerouting power to defensive subroutines.",
                    f"[ARCHITECT]: Standby. Await market stabilization."
                ]
            ]
        }
        
        # MEMORY-BASED DIALOGUE INJECTION
        dialogue = random.choice(scripts.get(action, scripts["GOSSIP"]))
        
        # Check for relevant memories and add contextual lines
        if action == "PLAN_HEIST":
            failed_heists = [m for m in self.memory if m.get("type") == "HEIST_FAIL"]
            if failed_heists and random.random() < 0.4:
                last_fail = failed_heists[-1]
                dialogue.insert(1, f"[CYPHER]: Not like the disaster at {last_fail.get('data', {}).get('target', 'Unknown')}.")
        
        if action == "ARBITRAGE_TRADE":
            big_wins = [m for m in self.memory if m.get("type") == "TRADE_WIN" and m.get("data", {}).get("profit", 0) > 2.0]
            if big_wins and random.random() < 0.3:
                dialogue.insert(2, f"[VEX]: Remember Cycle {big_wins[-1]['cycle']}? We made {big_wins[-1]['data']['profit']:.1f} ETH.")
        
        return dialogue
    
    def _record_memory(self, event_type, data):
        """Record an event in persistent memory."""
        self.memory.append({
            "cycle": self.state["cycle"],
            "type": event_type,
            "data": data
        })
        # Keep only last 20 events
        if len(self.memory) > 20:
            self.memory.pop(0)

    def _hold_council_vote(self):
        """ 
        1. AI Proposed Action
        2. Board Review (Veto Logic)
        """
        if self.state["active_heist"]:
             return "EXECUTE_HEIST", "OPERATION_ACTIVE", ["[ARCHITECT]: Monitoring heist execution context."]
             
        # 1. AI PROPOSAL (Hyper-Aggressive Weights + RESEARCH)
        choices = ["MINT_ART", "PLAN_HEIST", "RECRUIT", "ARBITRAGE_TRADE", "RESEARCH", "GOSSIP"]
        weights = [0.20, 0.20, 0.10, 0.25, 0.15, 0.10]
        
        # Market pressure
        if self.simulation_manager.market_trend > 1.2:
            weights = [0.15, 0.15, 0.05, 0.50, 0.10, 0.05] # Mania: Trade heavy
        if self.simulation_manager.market_trend < 0.8:
            weights = [0.05, 0.05, 0.0, 0.15, 0.15, 0.60] # Crash: Research + Gossip
        
        # If low on funds, reduce research
        if self.state["treasury_balance"] < 3.0:
            weights[4] = 0.05  # Reduce RESEARCH priority

        proposed_action = random.choices(choices, weights=weights, k=1)[0]
        
        # 2. BOARD REVIEW (The Veto)
        # Note: We skip veto check for GOSSIP
        if proposed_action != "GOSSIP":
            is_vetoed, board_msg = self.board.check_veto(proposed_action, self.state["treasury_balance"], self.simulation_manager.market_trend)
            
            if is_vetoed:
                # If vetoed, we switch to GOSSIP about the veto instead of just holding silence
                return "GOSSIP", "VETOED", [f"[SYSTEM]: Proposal: {proposed_action}", board_msg, f"[ARCHITECT]: The Board is stifling our potential.", f"[VEX]: Compliance is mandatory, unfortunately."]
            
        # 3. Context & Dialogue
        context = {}
        if proposed_action == "MINT_ART":
            path, _ = self.asset_manager.peek_next_asset() 
            context["asset"] = path
        elif proposed_action == "PLAN_HEIST":
            context["target"] = random.choice(["Liquidity Pool", "Governance Forum", "L2 Bridge", "Cold Storage"])
        elif proposed_action == "RESEARCH":
            # Pick a random upgrade that can be researched
            available = [uid for uid in self.tech_tree.upgrades.keys() 
                        if self.tech_tree.can_research(uid, self.state["treasury_balance"])[0]]
            if available:
                upgrade_id = random.choice(available)
                upgrade = self.tech_tree.upgrades[upgrade_id]
                context["upgrade"] = upgrade["name"]
                context["cost"] = upgrade["cost"] * (upgrade["level"] + 1)
                context["domain"] = upgrade["effect"]
            else:
                # No upgrades available, switch to GOSSIP
                return "GOSSIP", "NO_RESEARCH", ["[VEX]: All research paths are either maxed or unaffordable.", "[ARCHITECT]: Focus on revenue generation."]
            
        dialogue = self._generate_council_dialogue(proposed_action, context)
        
        # Add Board approval at the end for actions
        if proposed_action != "GOSSIP":
             is_vetoed, board_msg = self.board.check_veto(proposed_action, self.state["treasury_balance"], self.simulation_manager.market_trend)
             dialogue.append(board_msg)
        
        return proposed_action, "APPROVED", dialogue

    # --- ACTION EXECUTION ---

    def _execute_action(self, action):
        step_reward = 0
        
        if action == "PLAN_HEIST":
             target = self.heist_manager.plan_heist(self.state["employees"])
             self.state["active_heist"] = target
             self.log(f"ACTION: PLANNING HEIST on {target['target']['name']}")
             
        elif action == "EXECUTE_HEIST":
             if self.state["active_heist"]:
                 step_reward = self._handle_heist_progress()
             else:
                 self.log("ERROR: No active heist to execute.")

        elif action == "MINT_ART":
             # INTELLECTUAL REVIEW PROCESS (Delay)
             time.sleep(1) # Simulate thought time
             
             path, msg = self.asset_manager.get_next_asset()
             if path:
                 # Cost to mint
                 mint_cost = 0.05
                 if self.state["treasury_balance"] >= mint_cost:
                     self.client.execute_payment("0xGAS", mint_cost)
                     
                     # Sale Price logic
                     market_mult = self.simulation_manager.market_trend
                     price = random.uniform(0.5, 1.5) * market_mult
                     
                     self.client.deposit_fake_funds(price)
                     self.log(f"ACTION: MINTED {path.split('/')[-1]} | Sold for {price:.2f} ETH")
                     
                     self.state["recent_trades"].insert(0, {
                         "id": uuid.uuid4().hex[:6], "asset": "Neural Glitch", "price": price, 
                         "buyer": "Collector", "img": path, "timestamp": time.strftime("%H:%M")
                     })
                     step_reward = price
                 else:
                     self.log("[VEX]: Insufficient funds to mint. Aborting.")

        elif action == "RECRUIT":
             cost = 0.5
             if self.state["treasury_balance"] > cost:
                 self.client.execute_payment("0xMERC", cost)
                 name = random.choice(["Nyx", "Echo", "Shade", "Ghost", "Viper", "Kilo"])
                 role = random.choice(["Soldier", "Hacker", "Spy", "Operative"])
                 self.state["employees"].append({"id": uuid.uuid4().hex, "name": name, "role": role, "status": "Ready"})
                 self.log(f"ACTION: RECRUITED {name} ({role}) for {cost} ETH")
                 self.learning_engine.gain_xp("INFLUENCE", 20)
             else:
                 self.log("[VEX]: Cannot afford new recruits.")
                 
        elif action == "ARBITRAGE_TRADE":
             # Wall Street Logic
             tickers = self.simulation_manager.tickers
             if not tickers: return 0
             
             target_stock = random.choice(tickers)
             symbol = target_stock["symbol"]
             price = target_stock["price"]
             
             # Buy or Sell?
             # If trending up, buy. If down, sell aka short (simplified)
             trend = self.simulation_manager.market_trend
             
             if random.random() < 0.5:
                 # BUY / LONG
                 cost = price * 0.1 # Buy fractional
                 if self.state["treasury_balance"] > cost:
                     self.client.execute_payment("0xEXCHANGE", cost)
                     self.log(f"ACTION: BOUGHT ${symbol} position for {cost:.2f} ETH")
                     # Fast forward profit
                     profit = cost * random.uniform(0.8, 1.4) * trend
                     self.client.deposit_fake_funds(profit)
                     self.log(f"RESULT: Closed ${symbol} position at {profit:.2f} ETH")
                     step_reward = profit - cost
                     
                     # Record big wins in memory
                     if step_reward > 2.0:
                         self._record_memory("TRADE_WIN", {"symbol": symbol, "profit": step_reward})
             else:
                 # SHORT
                 collateral = 1.0
                 if self.state["treasury_balance"] > collateral:
                     self.log(f"ACTION: SHORTING ${symbol} with {collateral} ETH collateral")
                     outcome = random.uniform(0.5, 1.5) / trend # inverse to trend
                     profit = collateral * outcome
                     if profit > collateral:
                          self.client.deposit_fake_funds(profit - collateral)
                          self.log(f"RESULT: Short Squeeze success! +{profit-collateral:.2f} ETH")
                          step_reward = profit - collateral
                          
                          if step_reward > 2.0:
                              self._record_memory("TRADE_WIN", {"symbol": symbol, "profit": step_reward})
                     else:
                          loss = collateral - profit
                          self.client.execute_payment("0xLIQUIDATION", loss)
                          self.log(f"RESULT: Margin Called. Lost {loss:.2f} ETH")
                          step_reward = -loss
        
        elif action == "RESEARCH":
            # R&D Execution
            available = [uid for uid in self.tech_tree.upgrades.keys() 
                        if self.tech_tree.can_research(uid, self.state["treasury_balance"])[0]]
            if available:
                upgrade_id = random.choice(available)
                can_research, cost = self.tech_tree.can_research(upgrade_id, self.state["treasury_balance"])
                
                if can_research:
                    self.client.execute_payment("0xRESEARCH", cost)
                    new_level = self.tech_tree.research(upgrade_id)
                    upgrade_name = self.tech_tree.upgrades[upgrade_id]["name"]
                    
                    self.log(f"ACTION: RESEARCHED {upgrade_name} to Level {new_level} for {cost} ETH")
                    self._record_memory("RESEARCH_COMPLETE", {"upgrade": upgrade_name, "level": new_level})
                    step_reward = -cost  # Negative reward (investment)
        
        elif action == "GOSSIP":
            # No action, just dialogue
            pass
                 
        return step_reward

    def _handle_heist_progress(self):
        heist = self.state["active_heist"]
        res = self.heist_manager.execute_stage(heist, self.state["employees"], [])
        
        if res["status"] == "WIN":
             rew = res["loot_eth"]
             self.client.deposit_fake_funds(rew)
             path, _ = self.asset_manager.get_next_asset() or ("/art/placeholder.svg", "OK")
             
             self.state["recent_trades"].insert(0, {
                 "id": uuid.uuid4().hex[:6], "asset": res.get("loot_item", "Encrypted Data"), 
                 "price": 0.0, "buyer": "Recovered", "img": path, "timestamp": time.strftime("%H:%M")
             })
             self.log(f"SUCCESS: Heist Complete! Secured {rew:.2f} ETH")
             self.state["active_heist"] = None
             return rew
             
        elif res["status"] == "FAIL":
             self.log(f"FAILURE: {res['msg']}")
             self.state["active_heist"] = None
             return -0.1
             
        else:
             self.log(f"HEIST: {res['msg']}")
             return 0

    # --- MAIN LOOP ---

    def run_cycle(self):
        """Main Loop Step"""
        self.state["cycle"] += 1
        
        # 1. World Sim
        sim_data = self.simulation_manager.update(self.state["cycle"], 10)
        self.state["rivals"] = [r.to_dict() for r in self.simulation_manager.rivals]
        self.state["world_events"] = self.simulation_manager.world_events
        
        # Log critical world events
        for l in sim_data.get("logs", []):
            if "WARNING" in l or "EVENT" in l: self.log(f"WORLD: {l}")

        # 2. Council/Decision
        action, directive, debate = self._hold_council_vote()
        
        # Log the conversation
        for line in debate:
            self.log(line)
            time.sleep(0.2) # Typing effect pacing
            
        self.state["latest_thought"] = f"DIRECTIVE: {directive} | ACTION: {action}"
        self.state["active_action"] = action
        
        # 3. Execute
        step_reward = self._execute_action(action)
        
        # 4. Learning & Stats
        self.learning_engine.update_policy(action, step_reward)
        self.state["brain_stats"] = self.learning_engine.get_brain_stats()
        self.state["asset_status"] = self.asset_manager.get_status()
        
        # 5. Sync Treasury
        self.state["treasury_balance"] = self.client.get_balance()

    def handle_command(self, command: str):
        cmd = command.upper().strip()
        self.log(f"COMMAND: {cmd}")
        
        if cmd == "FORCE HEIST":
            self.state["active_heist"] = self.heist_manager.plan_heist(self.state["employees"])
            self.log("USER: Forced Heist Mode")
        elif "XP" in cmd:
            self.learning_engine.gain_xp("AGGRESSION", 50)
            self.learning_engine.gain_xp("CREATIVITY", 50)
            self.learning_engine.gain_xp("INFLUENCE", 50)
            self.log("USER: Cheat Activated (All Stats +50 XP)")
