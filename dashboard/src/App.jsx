import React, { useState, useEffect, useRef } from 'react';
import { Shield, Activity, Command, Brain, Zap, DollarSign, Database, Trophy } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import ConsciousnessStream from './components/ConsciousnessStream';

const xpColors = {
  AGGRESSION: "red",
  CREATIVITY: "purple",
  INFLUENCE: "green"
};

function Dashboard() {
  const [state, setState] = useState({
    logs: [],
    employees: [],
    recent_trades: [],
    treasury_balance: 0,
    eth_price: 3200,
    latest_thought: "Initializing...",
    rivals: [],
    brain_stats: { probabilities: {}, era: "NEUTRAL", era_color: "purple", intelligence: 0, xp: {}, unlocks: [] },
    asset_status: { current_index: 0, total: 0, progress_percent: 0 },
    pending_scenario: null // New
  });

  const [command, setCommand] = useState("");
  const [isConnected, setIsConnected] = useState(false);
  const [showManual, setShowManual] = useState(false); // Help Modal
  const wsRef = useRef(null);

  useEffect(() => {
    const connect = () => {
      const ws = new WebSocket("ws://localhost:8000/ws"); // Reverted to 8000
      wsRef.current = ws;

      ws.onopen = () => setIsConnected(true);
      ws.onclose = () => {
        setIsConnected(false);
        setTimeout(connect, 3000); // Auto-reconnect
      };

      ws.onmessage = (event) => {
        try {
          const payload = JSON.parse(event.data);
          if (payload.type === "STATE_UPDATE") {
            setState(payload.data);
          }
        } catch (e) {
          console.error("WS Parse Error", e);
        }
      };
    };
    connect();

    return () => {
      if (wsRef.current?.readyState === WebSocket.OPEN) wsRef.current.close();
    };
  }, []);

  const sendCommand = (cmd) => {
    if (wsRef.current && wsRef.current.readyState === WebSocket.OPEN) {
      wsRef.current.send(JSON.stringify({ type: "COMMAND", data: cmd }));
    }
  };

  // Theme Color based on Era
  const themeColor = state.brain_stats?.era_color || "purple";

  return (
    <div className="h-[100dvh] w-full max-w-[100vw] bg-black text-green-500 overflow-hidden flex font-mono select-none text-sm leading-tight">

      {/* --- COL 1: SYSTEM MONITOR --- */}
      <div className="w-[260px] border-r border-green-900 flex flex-col bg-black/90 z-20 shrink-0">
        <div className="p-3 border-b border-green-900 bg-green-900/10 cursor-pointer hover:bg-green-900/20" onClick={() => setShowManual(!showManual)}>
          <h1 className="text-lg font-black tracking-widest text-green-400">THE AUTONOME</h1>
          <div className="text-[9px] text-green-600 uppercase flex justify-between mt-1">
            <span>Self-Learning v3.0</span>
            <span className="text-white underline">? INFO</span>
          </div>
        </div>

        <div className="flex-1 overflow-y-auto p-3 space-y-4 scrollbar-hide">
          {/* STATS PANEL */}
          <div className="bg-gray-900/50 p-3 rounded border border-gray-800">
            <div className="text-[10px] text-gray-400 mb-2 font-bold uppercase flex items-center gap-2">
              <Database size={12} /> Neural Evolution
            </div>

            <div className="space-y-3">
              {/* XP BARS */}
              {Object.entries(state.brain_stats?.xp || { AGGRESSION: 0, CREATIVITY: 0, INFLUENCE: 0 }).map(([cat, val]) => (
                <div key={cat}>
                  <div className="flex justify-between text-[9px] uppercase text-gray-400 mb-0.5">
                    <span>{cat}</span>
                    <span>Lvl {Math.floor(val / 50) + 1}</span>
                  </div>
                  <div className="w-full bg-black h-1 rounded overflow-hidden">
                    <motion.div
                      initial={{ width: 0 }}
                      animate={{ width: `${(val % 50) * 2}%` }}
                      className={`h-full bg-${xpColors[cat]}-500 shadow-[0_0_10px_2px_rgba(255,255,255,0.2)]`}
                    />
                  </div>
                </div>
              ))}

              <div className="mt-3 pt-2 border-t border-gray-800">
                <div className="text-[9px] text-gray-500 mb-1 font-bold">UNLOCKED ABILITIES</div>
                <div className="flex flex-wrap gap-1">
                  {state.brain_stats?.unlocks?.length > 0 ? (
                    state.brain_stats.unlocks.map(u => (
                      <span key={u} className="text-[8px] px-1 border border-gray-700 rounded text-gray-300 bg-gray-900">{u.replace("_", " ")}</span>
                    ))
                  ) : (
                    <span className="text-[9px] text-gray-600 italic">None yet...</span>
                  )}
                </div>
              </div>
            </div>
          </div>

          {/* AGENT STATUS */}
          <div>
            <div className="text-[10px] text-gray-400 mb-2 font-bold uppercase flex items-center gap-2">
              <Zap size={12} /> Active Nodes ({state.employees?.length || 0})
            </div>
            {state.employees?.length === 0 && <div className="text-[9px] text-red-500 animate-pulse bg-red-900/10 p-2 border border-red-900 mb-2">WARNING: NO EMPLOYEES. AI IS VULNERABLE. RECRUIT ASAP.</div>}

            <div className="space-y-1.5 max-h-[300px] overflow-y-auto">
              {state.employees?.map(emp => (
                <div key={emp.id} className="flex items-center gap-2 text-[9px] p-1 border border-gray-800 bg-black">
                  <div className={`w-2 h-2 rounded-full ${emp.role === 'Soldier' ? 'bg-red-500' : 'bg-green-500'}`}></div>
                  <span className="flex-1 text-gray-300">{emp.name}</span>
                  <span className="text-gray-600 uppercase">[{emp.role}]</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>

      {/* --- COL 2: THE BRAIN & FEED (CENTER) --- */}
      <div className="flex-1 flex flex-col bg-black relative min-w-0">
        <div className="absolute inset-0 bg-[url('/grid-bg.png')] bg-cover opacity-20 pointer-events-none"></div>

        {/* TOP BAR: ERA & MONEY */}
        <div className="relative z-10 flex justify-between items-center p-3 border-b border-green-900 bg-black/80 backdrop-blur shrink-0">
          <div className="flex items-center gap-4">
            <div className="text-right">
              <div className="text-[9px] text-gray-400 uppercase">Current Era</div>
              <div className={`text-lg font-black uppercase text-${themeColor}-500 tracking-widest shadow-${themeColor}`}>{state.brain_stats?.era}</div>
            </div>
          </div>

          <div className="text-right">
            <div className="text-[9px] text-gray-400 uppercase">Treasury</div>
            <div className="text-lg font-mono text-yellow-500">Ξ {Number(state.treasury_balance || 0).toFixed(4)}</div>
          </div>
        </div>

        {/* --- CONSCIOUSNESS TERMINAL (TOP HALF) --- */}
        <div className="flex-1 relative border-b border-green-900 bg-black p-4 overflow-hidden font-mono flex flex-col min-h-0">
          <h3 className="text-[10px] text-green-700 mb-2 uppercase tracking-[0.2em] flex items-center gap-2 shrink-0">
            <Brain size={12} className="animate-pulse" /> Neural Consciousness Stream
          </h3>

          <div className="flex-1 overflow-y-auto space-y-3 scrollbar-hide">
            {/* LATEST THOUGHT (Typewriter style) */}
            <div className="text-base text-green-400 font-bold leading-relaxed break-words">
              <span className="text-green-800 mr-2 select-none">root@autonome:~$</span>
              {state.latest_thought}
              <span className="animate-pulse inline-block w-2.5 h-4 bg-green-500 ml-1 align-middle"></span>
            </div>

            {/* DECISION HISTORY (Chat Style) */}
            <div className="space-y-1 mt-6 text-[11px] font-mono leading-tight">
              {state.logs.slice(-10).reverse().map((log, i) => {
                const isDialogue = log.includes("]:");
                const isOverseer = log.includes("[OVERSEER]");
                return (
                  <div key={i} className={`${isOverseer ? "text-yellow-500 font-bold" : isDialogue ? "text-white opacity-90" : "text-green-400 opacity-90"} break-words`}>
                    {log}
                  </div>
                )
              })}
            </div>
          </div>

          {/* SCENARIO OVERLAY (Text Based) */}
          {state.pending_scenario && (
            <div className="absolute inset-x-4 bottom-4 bg-gray-900 border border-red-500 p-4 animate-bounce-in z-50">
              <h2 className="text-red-500 font-bold mb-1">⚠ DECISION REQUIRED: {state.pending_scenario.title}</h2>
              <p className="text-xs text-gray-300 mb-2">{state.pending_scenario.desc}</p>
              <div className="flex gap-2">
                {state.pending_scenario.options.map((opt, i) => (
                  <button key={i} className="border border-red-800 bg-red-900/20 px-3 py-1 text-xs text-red-300 hover:bg-red-900/50">
                    {opt.label}
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>

        {/* --- TRANSACTION FEED (BOTTOM HALF) --- */}
        <div className="h-[45%] bg-black/95 flex flex-col p-3 overflow-hidden border-t border-green-900/50 shrink-0">
          <h3 className="text-[10px] text-gray-500 uppercase tracking-widest mb-2 flex items-center gap-2 shrink-0">
            <Trophy size={10} /> Live Minting Feed
            <span className="text-gray-600 ml-4">Progress: {state.asset_status?.current_index} / {state.asset_status?.total}</span>
          </h3>

          {/* BIGGER FEED CARDS */}
          <div className="flex-1 overflow-x-auto flex gap-3 items-center p-1 scrollbar-thin">
            {state.recent_trades?.map((trade, i) => (
              <motion.div
                key={trade.id || i}
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                className="h-full aspect-[3/4] max-w-[140px] flex-shrink-0 border border-gray-800 relative group overflow-hidden bg-gray-900 transition-all hover:border-green-500"
              >
                {trade.img ? (
                  <img src={trade.img} className="w-full h-full object-cover opacity-80 group-hover:opacity-100 transition-opacity" />
                ) : null}

                {/* Floating Info Overlay */}
                <div className="absolute bottom-0 w-full bg-gradient-to-t from-black via-black/90 to-transparent p-2 pt-6">
                  <div className="text-green-400 text-[10px] font-bold mb-0.5">{trade.price.toFixed(3)} ETH</div>
                  <div className="text-[9px] text-gray-300 truncate font-mono uppercase tracking-tighter">{trade.asset}</div>
                </div>
              </motion.div>
            ))}
            {state.recent_trades?.length === 0 && <div className="text-xs text-gray-600 italic p-6">Waiting for market activity...</div>}
          </div>
        </div>
      </div>

      {/* --- COL 3: LOGS & CONTROL (RIGHT) --- */}
      <div className="w-[260px] border-l border-green-900 bg-black/95 flex flex-col z-20 shrink-0">
        <div className="p-4 border-b border-green-900 text-right">
          <h2 className="text-sm font-bold text-gray-400 uppercase">System Logs</h2>
          <div className="flex justify-end gap-2 text-[10px]">
            <span className={isConnected ? "text-green-500" : "text-red-500"}>{isConnected ? "LINKED" : "OFFLINE"}</span>
          </div>
        </div>

        <div className="flex-1 overflow-hidden p-4">
          <ConsciousnessStream logs={state.logs || []} isConnected={isConnected} />
        </div>

        {/* COMMANDS */}
        <div className="p-4 border-t border-green-900 bg-gray-900/30">
          <input
            type="text"
            value={command}
            onChange={(e) => setCommand(e.target.value)}
            onKeyDown={(e) => {
              if (e.key === 'Enter') {
                sendCommand(command);
                setCommand("");
              }
            }}
            className="w-full bg-black border border-gray-700 text-green-500 text-xs p-2 outline-none mb-2"
            placeholder="> OVERRIDE_COMMAND"
          />
          <div className="grid grid-cols-2 gap-2">
            <button onClick={() => sendCommand("FORCE HEIST")} className="text-[9px] border border-red-900 text-red-500 p-1 hover:bg-red-900/20">FORCE HEIST</button>
            <button onClick={() => sendCommand("FORCE XP AGGRESSION 50")} className="text-[9px] border border-red-900 text-red-500 p-1 hover:bg-red-900/20">CHEAT: +XP</button>
          </div>
        </div>
      </div>

      {/* MANUAL MODAL */}
      {showManual && (
        <div className="fixed inset-0 bg-black/90 z-50 flex items-center justify-center p-10" onClick={() => setShowManual(false)}>
          <div className="max-w-2xl bg-gray-900 border border-green-500 p-8 text-green-400 font-mono overflow-y-auto max-h-full">
            <h2 className="text-2xl font-bold mb-4">THE AUTONOME MANUAL</h2>
            <p className="mb-4">You are observing a self-evolving digital entity.</p>

            <h3 className="text-xl font-bold mt-4 mb-2 text-white">1. EVOLUTION</h3>
            <p className="text-sm text-gray-400 mb-2">The AI gains XP in 3 categories:</p>
            <ul className="list-disc pl-5 text-sm text-gray-400 mb-4">
              <li><span className="text-red-400">AGGRESSION</span>: Gained via Heists & Wars. Unlocks Cyber Attacks.</li>
              <li><span className="text-purple-400">CREATIVITY</span>: Gained via Minting & Trading. Unlocks Market Manipulation.</li>
              <li><span className="text-green-400">INFLUENCE</span>: Gained via Recruiting. Unlocks Espionage & Bribes.</li>
            </ul>

            <h3 className="text-xl font-bold mt-4 mb-2 text-white">2. CONSEQUENCES</h3>
            <p className="text-sm text-gray-400 mb-2">Every action has a reaction:</p>
            <ul className="list-disc pl-5 text-sm text-gray-400">
              <li>Running out of money causes <span className="text-red-500">Employee Desertion</span>.</li>
              <li>Too much aggression triggers <span className="text-red-500">Syndicate Wars</span>.</li>
            </ul>

            <div className="mt-8 text-center text-xs text-gray-500">CLICK ANYWHERE TO CLOSE</div>
          </div>
        </div>
      )}

    </div>
  );
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Dashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
