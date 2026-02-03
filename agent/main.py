import time
import sys
import os

# Ensure we can import modules from the current directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mock_starknet import MockStarknetClient
from brain import AutonomeBrain

def main():
    print("Initializing The Autonome (v0.1 Prototype)...")
    print("Target Environment: Starknet Sepolia (Simulated)")
    
    # 1. Setup Identity
    tee_address = "0xTEE_SECURE_ENCLAVE_1"
    treasury_address = "0xTREASURY_CONTRACT"
    
    # 2. Connect to "Blockchain"
    client = MockStarknetClient(treasury_address, private_key="*******")
    
    # 3. Seed some initial funds (Simulate a grant or initial funding)
    print("\n[Bootstrap] Seeding initial treasury...")
    client.deposit_fake_funds(0.4) # 0.4 ETH start
    
    # 4. Start the Brain
    brain = AutonomeBrain(client)
    
    print("\nStarting Autonomous Loop. Press Ctrl+C to stop.")
    try:
        cycle = 1
        while True:
            print(f"\n=== CYCLE {cycle} ===")
            brain.run_cycle()
            cycle += 1
            print("\nWaiting for next block...", end="", flush=True)
            for _ in range(3):
                time.sleep(0.5)
                print(".", end="", flush=True)
            print() 
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nShutting down Autonome...")

if __name__ == "__main__":
    main()
