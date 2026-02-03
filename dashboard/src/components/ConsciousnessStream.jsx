import React, { useState, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import { Brain, MessageSquare, TrendingUp, AlertTriangle, Zap } from 'lucide-react';

const ConsciousnessStream = ({ logs = [], isConnected = false }) => {
    const [filter, setFilter] = useState('ALL'); // ALL, DECISION, DIALOGUE, TRANSACTION

    const categorizeLog = (log) => {
        if (log.includes('DECISION') || log.includes('CEO') || log.includes('MISTRAL')) return 'DECISION';
        if (log.includes('RECRUIT') || log.includes('JOINED') || log.includes('says')) return 'DIALOGUE';
        if (log.includes('HEIST') || log.includes('TRADE') || log.includes('TRANSACTION')) return 'TRANSACTION';
        if (log.includes('CONFLICT') || log.includes('VETO') || log.includes('CRITICAL')) return 'ALERT';
        return 'SYSTEM';
    };

    const getLogStyle = (category) => {
        switch (category) {
            case 'DECISION':
                return { color: 'text-purple-400', icon: Brain, bg: 'bg-purple-900/10', border: 'border-purple-700' };
            case 'DIALOGUE':
                return { color: 'text-blue-400', icon: MessageSquare, bg: 'bg-blue-900/10', border: 'border-blue-700' };
            case 'TRANSACTION':
                return { color: 'text-green-400', icon: TrendingUp, bg: 'bg-green-900/10', border: 'border-green-700' };
            case 'ALERT':
                return { color: 'text-red-400', icon: AlertTriangle, bg: 'bg-red-900/20', border: 'border-red-600' };
            default:
                return { color: 'text-gray-400', icon: Zap, bg: 'bg-gray-900/10', border: 'border-gray-700' };
        }
    };

    const filteredLogs = logs.filter(log => {
        if (filter === 'ALL') return true;
        return categorizeLog(log) === filter;
    });

    return (
        <div className="flex flex-col h-full">
            {/* Filter Bar */}
            <div className="flex items-center gap-2 mb-3 pb-2 border-b border-green-900/30">
                <div className="text-[10px] text-gray-500 uppercase tracking-wider">Filter:</div>
                {['ALL', 'DECISION', 'DIALOGUE', 'TRANSACTION', 'ALERT'].map(f => (
                    <button
                        key={f}
                        onClick={() => setFilter(f)}
                        className={`text-[9px] px-2 py-1 rounded transition-colors ${filter === f
                                ? 'bg-green-700 text-black font-bold'
                                : 'bg-gray-900 text-gray-500 hover:text-green-400'
                            }`}
                    >
                        {f}
                    </button>
                ))}
            </div>

            {/* Stream */}
            <div className="flex-1 overflow-y-auto space-y-2 scrollbar-hide">
                <AnimatePresence>
                    {filteredLogs.map((log, i) => {
                        const category = categorizeLog(log);
                        const style = getLogStyle(category);
                        const Icon = style.icon;

                        return (
                            <motion.div
                                key={i}
                                initial={{ opacity: 0, x: -20 }}
                                animate={{ opacity: 1, x: 0 }}
                                exit={{ opacity: 0, x: 20 }}
                                transition={{ duration: 0.3 }}
                                className={`flex items-start gap-2 p-2 rounded border-l-2 ${style.border} ${style.bg}`}
                            >
                                <Icon size={12} className={`${style.color} mt-0.5 flex-shrink-0`} />
                                <div className={`text-[11px] ${style.color} leading-tight font-mono`}>
                                    {log}
                                </div>
                            </motion.div>
                        );
                    })}
                </AnimatePresence>

                {filteredLogs.length === 0 && (
                    <div className="text-center text-gray-600 text-[10px] mt-8">
                        NO {filter} ACTIVITY DETECTED
                    </div>
                )}
            </div>

            {/* Status Indicator */}
            <div className="flex items-center justify-between mt-2 pt-2 border-t border-green-900/30">
                <div className="flex items-center gap-2">
                    <div className={`w-1.5 h-1.5 rounded-full ${isConnected ? 'bg-green-500 animate-pulse' : 'bg-red-500'}`}></div>
                    <div className="text-[9px] text-gray-500">
                        {isConnected ? 'STREAM ACTIVE' : 'STREAM OFFLINE'}
                    </div>
                </div>
                <div className="text-[9px] text-gray-600">
                    {filteredLogs.length} / {logs.length} EVENTS
                </div>
            </div>
        </div>
    );
};

export default ConsciousnessStream;
