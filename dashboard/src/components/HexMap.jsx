
import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';

const Hexagon = ({ x, y, size, color, opacity, label, onClick }) => {
    const points = [];
    for (let i = 0; i < 6; i++) {
        const angle_deg = 60 * i - 30;
        const angle_rad = Math.PI / 180 * angle_deg;
        points.push(`${x + size * Math.cos(angle_rad)},${y + size * Math.sin(angle_rad)}`);
    }

    return (
        <motion.g
            initial={{ opacity: 0, scale: 0 }}
            animate={{ opacity: 1, scale: 1 }}
            whileHover={{ scale: 1.1, opacity: 1 }}
            onClick={onClick}
            className="cursor-pointer"
        >
            <polygon points={points.join(" ")} fill={color} stroke="#111" strokeWidth="2" fillOpacity={opacity} />
            {label && (
                <text x={x} y={y} textAnchor="middle" alignmentBaseline="middle" fill="white" fontSize="8" className="pointer-events-none font-mono">
                    {label}
                </text>
            )}
        </motion.g>
    );
};

export default function HexMap({ rivals, territory }) {
    // Generate a grid
    const cols = 8;
    const rows = 6;
    const size = 25;
    const xOffset = size * 1.55;
    const yOffset = size * 1.8;

    // Generate Hex Data
    const hexes = [];
    for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
            const x = c * xOffset + (r % 2) * (xOffset / 2) + 40;
            const y = r * yOffset + 40;

            // Determine owner
            let color = "#1f2937"; // Gray (Neutral)
            let opacity = 0.3;
            let label = "";

            if (c === 3 && r === 3) {
                color = "#10b981"; // Green (You)
                opacity = 0.8;
                label = "HQ";
            } else if (c < 2 && r < 2) {
                color = "#ef4444"; // Red (Arasaka)
                opacity = 0.6;
            } else if (c > 5 && r > 4) {
                color = "#eab308"; // Yellow (Yakuza)
                opacity = 0.6;
            } else if (Math.random() > 0.8) {
                color = "#a855f7"; // Purple (Cult)
                opacity = 0.5;
            }

            hexes.push({ r, c, x, y, color, opacity, label });
        }
    }

    return (
        <div className="w-full h-full relative overflow-hidden bg-black/50 p-4">
            <div className="absolute top-2 right-2 text-[10px] text-green-500 font-mono z-10 bg-black/70 px-2 rounded">SECTOR_MAP // OMEGA_DISTRICT</div>
            <svg width="100%" height="100%" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid meet">
                {hexes.map((h, i) => (
                    <Hexagon key={i} {...h} size={size} />
                ))}
            </svg>

            {/* Rival Intel Overlay */}
            <div className="absolute bottom-2 left-2 flex gap-2">
                {rivals.map((r, i) => (
                    <div key={i} className="bg-black/80 border border-gray-700 p-2 rounded text-[9px] w-32">
                        <div style={{ color: r.color }} className="font-bold truncate">{r.name}</div>
                        <div className="text-gray-400">PWR: {Math.round(r.power)} | $$: {r.treasury.toFixed(1)}</div>
                    </div>
                ))}
            </div>
        </div>
    );
}
