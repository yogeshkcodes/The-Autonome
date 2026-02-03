import logging
from dataclasses import dataclass
from typing import Optional

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MockStarknet")

@dataclass
class TransactionReceipt:
    hash: str
    status: str
    block_number: int

class MockStarknetClient:
    """
    Simulates interactions with the Starknet Blockchain and 
    specifically the Treasury Contract we wrote in Cairo.
    """
    def __init__(self, treasury_address: str, private_key: str):
        self.treasury_address = treasury_address
        self.private_key = private_key
        # Local state to simulate the contract storage
        self.contract_state = {
            "balance": 0.0,
            "locked_balance": 0.0,
            "gpu_lock_expiry": 0
        }
        logger.info(f"Initialized MockStarknetClient for Treasury: {treasury_address}")

    def get_balance(self) -> float:
        """Read the 'balance' from our simulated contract."""
        bal = self.contract_state["balance"]
        logger.info(f"[READ] Treasury Balance: {bal} ETH")
        return bal

    def deposit_fake_funds(self, amount: float):
        """Helper for testing: Simulate a sale adding funds."""
        self.contract_state["balance"] += amount
        logger.info(f"[TX] Deposited {amount} ETH. New Balance: {self.contract_state['balance']} ETH")

    def execute_payment(self, recipient: str, amount: float) -> TransactionReceipt:
        """Simulate the execute_payment function in Cairo."""
        logger.info(f"[TX-START] Executing payment of {amount} ETH to {recipient}...")
        
        if self.contract_state["balance"] < amount:
             logger.error("Transaction Failed: Insufficient Funds")
             return TransactionReceipt("0x0", "REVERTED", 0)

        self.contract_state["balance"] -= amount
        tx_hash = f"0x{abs(hash(str(amount) + recipient))}"
        logger.info(f"[TX-SUCCESS] Payment Sent. TxHash: {tx_hash}")
        return TransactionReceipt(tx_hash, "ACCEPTED_ON_L2", 12345)

    def lock_funds_for_gpu(self, provider: str, amount: float, duration: int) -> TransactionReceipt:
        """Simulate the lock_funds_for_gpu function in Cairo."""
        logger.info(f"[TX-START] Locking {amount} ETH for GPU Provider {provider} for {duration}s...")
        
        if self.contract_state["balance"] < amount:
             logger.error("Transaction Failed: Insufficient Funds to Lock")
             return TransactionReceipt("0x0", "REVERTED", 0)

        self.contract_state["balance"] -= amount
        self.contract_state["locked_balance"] += amount
        # In a real simulation we would track time, here we just assume it worked
        tx_hash = f"0x{abs(hash(str(amount) + provider))}"
        logger.info(f"[TX-SUCCESS] Funds Locked. TxHash: {tx_hash}")
        return TransactionReceipt(tx_hash, "ACCEPTED_ON_L2", 12345)
