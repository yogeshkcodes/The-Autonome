
import React, { useEffect, useRef, useState } from 'react';

const ReactiveBrain = ({ agents, rivals, active, eraColor = "purple", stats = {} }) => {
    const canvasRef = useRef(null);

    // Map eraColor to RGB for canvas
    const getColor = (alpha = 1) => {
        if (eraColor === "red") return `rgba(239, 68, 68, ${alpha})`;
        if (eraColor === "green") return `rgba(16, 185, 129, ${alpha})`;
        return `rgba(168, 85, 247, ${alpha})`; // purple default
    };

    // Generate Brain Points
    const generateBrainPoints = (count) => {
        const points = [];
        for (let i = 0; i < count; i++) {
            const theta = Math.random() * 2 * Math.PI;
            const phi = Math.acos(2 * Math.random() - 1);
            const r = 120 + Math.random() * 20;

            let x = r * Math.sin(phi) * Math.cos(theta);
            let y = r * Math.sin(phi) * Math.sin(theta) * 0.8;
            let z = r * Math.cos(phi);

            points.push({ x, y, z, baseX: x, baseY: y, baseZ: z, pulse: Math.random() });
        }
        return points;
    };

    const [points] = useState(() => generateBrainPoints(150));

    useEffect(() => {
        const canvas = canvasRef.current;
        if (!canvas) return;
        const ctx = canvas.getContext('2d');
        let animationFrameId;

        const render = () => {
            ctx.clearRect(0, 0, canvas.width, canvas.height);
            const centerX = canvas.width / 2;
            const centerY = canvas.height / 2;

            // Rotation speed depends on intelligence/activity
            const speed = stats.intelligence ? (0.001 + (stats.intelligence / 5000)) : 0.001;
            const angle = Date.now() * speed;
            const sin = Math.sin(angle);
            const cos = Math.cos(angle);

            // Draw Connections
            ctx.strokeStyle = getColor(0.1);
            ctx.lineWidth = 0.5;

            // Project Points
            const projected = points.map(p => {
                const rotX = p.baseX * cos - p.baseZ * sin;
                const rotZ = p.baseX * sin + p.baseZ * cos;

                const scale = 300 / (550 + rotZ); // Increased Z-depth to zoom out
                const x2d = rotX * scale + centerX;
                const y2d = p.baseY * scale + centerY;
                const alpha = (rotZ + 200) / 400;

                return { x: x2d, y: y2d, scale, alpha, z: rotZ };
            });

            // Draw Links
            for (let i = 0; i < projected.length; i += 3) {
                const p1 = projected[i];
                if (p1.alpha < 0.2) continue;
                const p2 = projected[(i + 1) % projected.length];
                const dist = Math.hypot(p1.x - p2.x, p1.y - p2.y);
                if (dist < 50) {
                    ctx.beginPath();
                    ctx.moveTo(p1.x, p1.y);
                    ctx.lineTo(p2.x, p2.y);
                    ctx.stroke();
                }
            }

            // Draw Nodes
            projected.forEach((p, i) => {
                if (p.alpha < 0.1) return;

                const isAgent = i < agents.length * 5;

                ctx.beginPath();
                ctx.arc(p.x, p.y, p.scale * (isAgent ? 3 : 1.5), 0, Math.PI * 2);

                if (isAgent) {
                    ctx.fillStyle = `rgba(255, 255, 255, ${p.alpha})`; // Agents always bright white/gold?
                    ctx.shadowColor = "#fff";
                } else {
                    ctx.fillStyle = getColor(p.alpha);
                    ctx.shadowColor = eraColor;
                }

                ctx.shadowBlur = p.scale * 10;
                ctx.fill();
                ctx.shadowBlur = 0;
            });

            animationFrameId = requestAnimationFrame(render);
        };

        render();
        return () => cancelAnimationFrame(animationFrameId);
    }, [agents, rivals, eraColor, stats]);

    return (
        <div className="w-full h-full relative bg-black/90 overflow-hidden border border-purple-900/30">
            <div className={`absolute top-2 left-2 text-[10px] font-mono z-10 animate-pulse text-${eraColor}-400`}>
                NEURAL_DENSITY: {points.length}% // MOOD: {eraColor.toUpperCase()}
            </div>
            <canvas ref={canvasRef} width={600} height={400} className="w-full h-full" />
        </div>
    );
};

export default ReactiveBrain;
