import asyncio
import json
import logging
import sys
import os

# Ensure we can import modules from the current directory
import glob

# Ensure we can import modules from the current directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from mock_starknet import MockStarknetClient
from brain import AutonomeBrain

# Configure Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AutonomeServer")

app = FastAPI(title="The Autonome Nerve Center")

# Allow CORS for the React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global State
class SystemState:
    def __init__(self):
        self.brain = None
        self.client = None
        self.running = False

system = SystemState()

# WebSocket Manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error broadcasting: {e}")

manager = ConnectionManager()

def setup_agent():
    """Initialize the Agent and Mock Client"""
    if system.brain:
        return
    
    # Brain now self-initializes its client, but we can access it if needed
    system.brain = AutonomeBrain() 
    system.client = system.brain.client # Sync reference
    
    system.running = True

async def agent_loop():
    """Background task that runs the Agent's Brain cycle"""
    try:
        setup_agent()
        logger.info("--- NEURAL LINK ESTABLISHED ---")
        
        cycle = 0
        while system.running:
            try:
                cycle += 1
                # Run one logic step
                system.brain.run_cycle()
                
                # Capture State
                current_state = system.brain.state
                current_state["cycle"] = cycle
                current_state["timestamp"] = int(asyncio.get_event_loop().time())
                
                # Broadcast to Frontend
                await manager.broadcast({
                    "type": "STATE_UPDATE",
                    "data": current_state
                })
                
                # Artificial delay for visual pacing (Monitoring frequency)
                await asyncio.sleep(2)
            except Exception as inner_e:
                logger.error(f"Error in Agent Loop Cycle: {inner_e}")
                import traceback
                traceback.print_exc()
                await asyncio.sleep(5) # Wait before retry
                
    except Exception as e:
        logger.error(f"CRITICAL AGENT FAILURE: {e}")
        import traceback
        traceback.print_exc()

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(agent_loop())

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            try:
                message = json.loads(data)
                if message.get("type") == "COMMAND":
                     command_text = message.get("data")
                     if system.brain:
                         system.brain.handle_command(command_text)
            except json.JSONDecodeError:
                pass # Ignore non-JSON keepalives if any
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/status")
def get_status():
    return {"status": "ONLINE", "mode": "AUTONOMOUS"}

@app.get("/state")
def get_state():
    """Returns the full internal state of the Brain for debugging."""
    if not system.brain:
        return {"status": "INITIALIZING"}
    return system.brain.state

@app.get("/api/assets")
def get_assets():
    """Lists all assets with their market status."""
    if not system.brain:
        return {"error": "System initializing...", "assets": []}
    
    # We retrieve the assets from the market instance inside the brain
    # Ideally, we should expose the market directly, but for now we'll assume brain has it.
    # If Brain doesn't have it explicitly, we'll instantiate a singleton market here if needed,
    # BUT the best way is to let the Brain own the Market.
    
    # Check if brain has market. If not, let's inject it or access it.
    # Looking at brain.py might be needed, but assuming we can add it or it exists.
    # For this step, I will Access system.brain.market if available.
    
    # Fallback if brain structure is strictly defined elsewhere: use 'system.brain' to hold it.
    if not hasattr(system.brain, 'market'):
         # Lazy load if not present (though Brain should ideally init it)
         from market import BlackMarket
         system.brain.market = BlackMarket()

    market_data = system.brain.market.get_market_state()
    # Convert dict to list for frontend
    assets_list = list(market_data["assets"].values())
    
    return {"assets": sorted(assets_list, key=lambda x: x['id'])}

@app.post("/api/heist")
async def attempt_heist(payload: dict):
    """Endpoint to attempt stealing an asset."""
    asset_id = payload.get("asset_id")
    agent_name = payload.get("agent_name", "USER")
    
    if not system.brain:
        return {"success": False, "msg": "Neural Link Offline."}
        
    if not hasattr(system.brain, 'market'):
         from market import BlackMarket
         system.brain.market = BlackMarket()
         
    result = system.brain.market.attempt_heist(asset_id, agent_name)
    
    # Broadcast the event
    if result["success"]:
        await manager.broadcast({
            "type": "STATE_UPDATE",
            "data": {"logs": [f"CRITICAL: {result['msg']}"]}
        })
        
    return result

@app.post("/api/trade")
async def trade_asset(payload: dict):
    """Endpoint to buy/trade an asset legitmately."""
    asset_id = payload.get("asset_id")
    buyer_name = payload.get("buyer_name", "USER")
    amount = payload.get("amount", 0)
    
    if not system.brain or not hasattr(system.brain, 'market'):
        return {"success": False, "msg": "Market Offline."}
        
    result = system.brain.market.trade_asset(asset_id, buyer_name, amount)
    return result
