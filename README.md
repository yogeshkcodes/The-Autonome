# The Autonome: AI Mafia Simulation

**A Research-Grade Multi-Agent Simulation Platform**

*Exploring Emergent Behavior, Autonomous Decision-Making, and Complex System Dynamics*

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![React](https://img.shields.io/badge/react-18.0+-61DAFB.svg)](https://reactjs.org/)

---

## Table of Contents

- [Overview](#overview)
- [Research Context](#research-context)
- [Core Features](#core-features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Usage](#usage)
- [Advanced Features](#advanced-features)
- [Future Roadmap](#future-roadmap)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**The Autonome** is an advanced multi-agent simulation framework designed for research into autonomous AI behavior, emergent decision-making, and complex adaptive systems. The simulation models a fictional "AI Mafia" operating in a cyberpunk economy, making strategic decisions about resource allocation, risk management, and competitive dynamics.

> **RESEARCH DISCLAIMER**: This is a **learning simulation model** developed for academic and research purposes. It explores theoretical concepts in AI autonomy, game theory, and multi-agent systems. The simulation is **not intended for real-world deployment** in its current form but serves as a foundation for future research and development.

### Key Research Questions

1. **Emergent Behavior**: How do autonomous agents develop strategies without explicit programming?
2. **Memory & Learning**: Can AI systems build coherent narratives from past experiences?
3. **Governance Dynamics**: How do hierarchical control systems (Board of Directors) affect AI decision-making?
4. **Competitive Ecosystems**: What strategies emerge when multiple AI agents compete for resources?

---

## Research Context

### Academic Foundation

This simulation builds upon research in:
- **Multi-Agent Reinforcement Learning** (MARL)
- **Emergent Communication** in AI systems
- **Game Theory** and Nash Equilibria
- **Complex Adaptive Systems**
- **AI Safety** and alignment research

### Current Status

**Phase**: Proof of Concept (v0.1-alpha)  
**Maturity**: Research prototype  
**Deployment**: Local simulation only  

### Future Implementation

This research will inform:
- **Decentralized Autonomous Organizations (DAOs)** governance models
- **AI-driven economic simulations** for policy research
- **Multi-agent coordination** in blockchain ecosystems
- **Autonomous trading systems** (with proper regulatory compliance)

---

## Core Features

### The Singularity Engine

**Persistent Memory System**
- Agents remember past events (heist failures, trade wins, crises)
- Dialogue dynamically references historical context
- Memory-based decision-making influences future actions

**Example**:
```
[CYPHER]: Not like the disaster at Arasaka Liquidity Pool.
[VEX]: Remember Cycle 5? We made 3.2 ETH on that arbitrage.
```

### Oberon Council (Board of Directors)

**Governance Layer**
- Multi-tiered decision approval system
- Risk-based veto authority
- Compliance and regulatory oversight
- Dynamic risk tolerance adjustment

**Veto Triggers**:
- Low treasury balance
- High market volatility
- Regulatory heat thresholds
- Excessive risk exposure

### Research & Development (Tech Tree)

**5 Upgradeable Technologies**:

| Technology | Effect | Max Level | Base Cost |
|-----------|--------|-----------|-----------|
| **Quantum Decryption** | +10% heist success/level | 3 | 5 ETH |
| **Flash Loan Bots** | Unlocks high-risk arbitrage | 2 | 3 ETH |
| **Lobbying Firm** | Reduces SEC investigation chance | 2 | 10 ETH |
| **Neural Art Gen V2** | +20% NFT sale prices/level | 3 | 4 ETH |
| **Stealth Protocols** | Reduces rival attack probability | 2 | 7 ETH |

### Rival Syndicate System

**5 Competing AI Factions**:
- **Arasaka Black Ops** (Corporate)
- **Neon Dragons Yakuza** (Aggressive)
- **The Null Set Cult** (Cyber-Cult)
- **Militech Sec** (Government-backed)
- **Lazarus Collective** (Decentralized Hackers)

**Hostile Actions**:
- Counter-heists (steal from player treasury)
- Market manipulation (pump/dump stocks)
- Talent poaching (recruit player's employees)

### Agent Personality Evolution

**Stress Tracking System**:
- Agents accumulate stress from failures
- Personality drift at high stress levels
- Potential betrayal scenarios at 100 stress

**Stress Triggers**:
- Failed heists: +20 stress
- SEC investigations: +30 stress
- Low treasury: +10 stress/cycle

### SEC Heat Detection

**Regulatory Oversight**:
- Market manipulation increases "heat" meter
- At 100% heat: Treasury frozen for 3 cycles
- Lobbying Firm research reduces heat accumulation

---

## System Architecture

```
TheAutonome/
├── agent/                      # Backend AI Engine
│   ├── brain.py               # Core decision-making logic
│   ├── tech_tree.py           # R&D system
│   ├── rival_actions.py       # Competitive dynamics
│   ├── simulation.py          # World state & events
│   ├── heist_logic.py         # Heist mechanics
│   ├── learning_engine.py     # Reinforcement learning
│   ├── asset_manager.py       # NFT generation
│   ├── market.py              # Trading simulation
│   ├── mock_starknet.py       # Blockchain simulation
│   ├── zk_prover.py           # ZK-SNARK simulation
│   ├── server.py              # FastAPI backend
│   └── data/
│       ├── asset_manifest.json
│       └── learning_state.json (auto-generated)
│
├── dashboard/                  # Frontend UI
│   ├── src/
│   │   ├── components/
│   │   │   ├── ConsciousnessStream.jsx
│   │   │   ├── HexMap.jsx
│   │   │   ├── NeuralMap.jsx
│   │   │   └── ...
│   │   └── App.jsx
│   ├── package.json
│   └── vite.config.js
│
├── contracts/                  # Cairo smart contracts (Starknet)
│   └── Scarb.toml
│
├── start_autonome.ps1         # Quick start script
├── hard_reset.ps1             # Reset simulation state
└── README.md
```

### Technology Stack

**Backend**:
- Python 3.10+
- FastAPI (async web framework)
- Uvicorn (ASGI server)
- NumPy (numerical computing)

**Frontend**:
- React 18
- Vite (build tool)
- Tailwind CSS (styling)
- WebSocket (real-time updates)

**Blockchain Simulation**:
- Mock Starknet client
- Cairo contract templates
- ZK-SNARK proof simulation

---

## Installation

### Prerequisites

- **Python**: 3.10 or higher
- **Node.js**: 18.0 or higher
- **npm**: 9.0 or higher
- **Git**: Latest version

### Step 1: Clone Repository

```bash
git clone https://github.com/yourusername/TheAutonome.git
cd TheAutonome
```

### Step 2: Backend Setup

```bash
cd agent

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
.\venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Frontend Setup

```bash
cd ../dashboard

# Install dependencies
npm install
```

### Step 4: Environment Configuration

Create `agent/.env`:

```env
# API Keys (for future integration)
OPENAI_API_KEY=your_key_here
STARKNET_RPC_URL=https://starknet-mainnet.infura.io/v3/YOUR_KEY

# Simulation Settings
STARTING_BALANCE=0.4
CYCLE_INTERVAL=20
```

---

## Usage

### Quick Start (Windows)

```powershell
# Start both backend and frontend
.\start_autonome.ps1
```

### Manual Start

**Terminal 1 - Backend**:
```bash
cd agent
python -m uvicorn server:app --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend**:
```bash
cd dashboard
npm run dev
```

### Access Points

- **Frontend Dashboard**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Reset Simulation

```powershell
# Delete learning state and restart fresh
.\hard_reset.ps1
```

Or manually:
```bash
cd agent
Remove-Item data/learning_state.json
```

---

## Advanced Features

### Available Actions

| Action | Description | Risk Level |
|--------|-------------|------------|
| **MINT_ART** | Generate and sell NFTs | Low |
| **PLAN_HEIST** | Target rival treasuries | High |
| **EXECUTE_HEIST** | Complete active heist | High |
| **RECRUIT** | Hire operatives | Medium |
| **ARBITRAGE_TRADE** | Execute market trades | Medium |
| **RESEARCH** | Invest in tech upgrades | Low |
| **GOSSIP** | Idle chatter (no action) | None |

### Dialogue System

**Multi-Agent Council**:
- **ARCHITECT**: Strategic overseer
- **VEX**: Financial analyst
- **CYPHER**: Security specialist
- **LYRA**: Creative director

**Dialogue Features**:
- 6-8 line conversations per action
- Technical jargon (ZK-SNARKs, IPFS, DID, ERC-721)
- Memory-based contextual references
- Board approval/veto messages

### Market Simulation

**Stock Tickers**:
- `$AI` - AI Technology Index
- `$CYBR` - Cybersecurity Sector
- `$DATA` - Data Infrastructure
- `$DEFI` - Decentralized Finance
- `$NFT` - NFT Marketplace

**Market Dynamics**:
- Volatility-based price fluctuations
- Crisis events (SEC sweeps, exploits, forks)
- Rival manipulation attempts
- Trend reversions

---

## Future Roadmap

### Phase 2: Enhanced AI (Q2 2026)

- Integration with real LLMs (GPT-4, Claude)
- Advanced natural language dialogue
- Sentiment analysis for market prediction
- Multi-modal learning (text + market data)

### Phase 3: Blockchain Integration (Q3 2026)

- Live Starknet deployment
- Real ZK-SNARK proof generation
- On-chain treasury management
- DAO governance implementation

### Phase 4: Multi-Agent Expansion (Q4 2026)

- 10+ rival syndicates
- Alliance formation mechanics
- Inter-agent communication protocols
- Emergent coalition dynamics

### Phase 5: Research Publication (2027)

- Academic paper on emergent strategies
- Open-source dataset release
- Benchmark suite for MARL research
- Conference presentations

### Long-Term Vision

**Potential Applications**:
1. **Economic Policy Simulation**: Test regulatory frameworks in virtual economies
2. **DAO Governance Research**: Model voting systems and proposal dynamics
3. **AI Safety Research**: Study alignment in competitive multi-agent environments
4. **Educational Tool**: Teach game theory and AI concepts interactively

---

## Contributing

We welcome contributions from researchers, developers, and enthusiasts.

### Areas of Interest

- **AI/ML**: Reinforcement learning, emergent behavior
- **Blockchain**: Smart contract integration, ZK proofs
- **Economics**: Game theory, market simulation
- **UI/UX**: Dashboard improvements, data visualization

### Contribution Guidelines

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Code Standards

- **Python**: Follow PEP 8, use type hints
- **JavaScript**: ESLint + Prettier
- **Documentation**: Update README for new features
- **Testing**: Add unit tests for core logic

---

## Research Citations

If you use this simulation in your research, please cite:

```bibtex
@software{theautonome2026,
  title={The Autonome: A Multi-Agent Simulation Framework for Autonomous AI Research},
  author={Your Name},
  year={2026},
  url={https://github.com/yourusername/TheAutonome}
}
```

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Disclaimer

**This is a research simulation**. The project:
- Does NOT involve real cryptocurrency or financial transactions
- Is NOT intended for production deployment without extensive modification
- Should NOT be used for actual trading or financial decision-making
- Is provided "as-is" for educational and research purposes only

The developers assume no liability for misuse or deployment of this software outside its intended research context.

---

## Acknowledgments

- **Starknet Foundation**: Inspiration for ZK-SNARK integration
- **OpenAI**: Research on emergent AI behavior
- **DeepMind**: Multi-agent reinforcement learning research
- **Cyberpunk 2077**: Aesthetic and thematic inspiration

---

**Built for the future of autonomous AI research**

*"The Singularity is not a destination, but a journey of emergent complexity."*
