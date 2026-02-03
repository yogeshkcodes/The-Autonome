
import React, { useEffect, useState } from 'react';
import { motion } from 'framer-motion';

// Helper to generate random positions
const getRandomPos = () => ({
    x: Math.random() * 80 + 10,
    y: Math.random() * 80 + 10,
});

export default function NeuralMap({ agents, rivals, logs }) {
    const [nodes, setNodes] = useState([]);

    // Initialize Nodes on Mount or Agent Change
    useEffect(() => {
        // 1. Central Core (The Syndicate)
        const newNodes = [{ id: 'core', x: 50, y: 50, type: 'CORE', name: 'MISTRAL-7B' }];

        // 2. Agents
        agents.forEach((agent, i) => {
            newNodes.push({
                id: agent.id,
                x: 50 + Math.cos(i) * 30, // Circular arrangement initially
                y: 50 + Math.sin(i) * 30,
                type: 'AGENT',
                role: agent.role,
                name: agent.name
            });
        });

        // 3. Rivals (Intruders)
        rivals.forEach((rival, i) => {
            newNodes.push({
                id: `rival-${i}`,
                x: Math.random() * 90,
                y: Math.random() * 90,
                type: 'RIVAL',
                name: rival.name,
                power: rival.power
            });
        });

        setNodes(newNodes);
    }, [agents.length, rivals.length]);

    return (
        <div className="w-full h-full relative overflow-hidden bg-black/90 p-4 border border-green-900/20">
            <div className="absolute top-2 right-2 text-[10px] text-green-500 font-mono z-10 opacity-50">NEURAL_TOPOLOGY_V2</div>

            <svg width="100%" height="100%" viewBox="0 0 100 100" preserveAspectRatio="none">
                {/* CONNECTIONS */}
                {nodes.map((node, i) => {
                    if (node.type === 'CORE') return null;
                    // Connect everyone to Core
                    const isRival = node.type === 'RIVAL';
                    return (
                        <motion.line
                            key={`link-${i}`}
                            initial={{ pathLength: 0, opacity: 0 }}
                            animate={{ pathLength: 1, opacity: isRival ? 0.2 : 0.6 }}
                            x1="50" y1="50"
                            x2={node.x} y2={node.y}
                            stroke={isRival ? "red" : "#00ff00"}
                            strokeWidth="0.2"
                            strokeDasharray={isRival ? "1 1" : "none"}
                        />
                    );
                })}

                {/* NODES */}
                {nodes.map((node, i) => (
                    <motion.g
                        key={node.id}
                        initial={{ scale: 0 }}
                        animate={{ scale: 1, x: node.type === 'RIVAL' ? [0, 1, -1, 0] : 0 }} // Jitter rivals
                        transition={{ duration: 2 }}
                    >
                        <circle
                            cx={node.x}
                            cy={node.y}
                            r={node.type === 'CORE' ? 5 : 2}
                            fill={node.type === 'CORE' ? '#a855f7' : node.type === 'RIVAL' ? '#ef4444' : '#10b981'}
                            opacity="0.8"
                        />
                        <circle
                            cx={node.x} cy={node.y} r={node.type === 'CORE' ? 8 : 3}
                            fill="none"
                            stroke={node.type === 'CORE' ? '#a855f7' : node.type === 'RIVAL' ? '#ef4444' : '#10b981'}
                            strokeWidth="0.2"
                            opacity="0.5"
                        >
                            <animate attributeName="r" from={node.type === 'CORE' ? 8 : 3} to={node.type === 'CORE' ? 12 : 5} dur="2s" repeatCount="indefinite" />
                            <animate attributeName="opacity" from="0.5" to="0" dur="2s" repeatCount="indefinite" />
                        </circle>

                        <text x={node.x} y={node.y + 4} textAnchor="middle" fill="white" fontSize="2" fontFamily="monospace" className="pointer-events-none">
                            {node.name}
                        </text>
                    </motion.g>
                ))}
            </svg>
        </div>
    );
}
