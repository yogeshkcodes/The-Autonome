import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { ArrowLeft, Shield, Loader, Lock, Unlock, User, DollarSign, Zap } from 'lucide-react';
import { Link } from 'react-router-dom';

const AssetsPage = () => {
    const [assets, setAssets] = useState([]);
    const [loading, setLoading] = useState(true);
    const [actionFeedback, setActionFeedback] = useState(null);

    const loadAssets = () => {
        fetch('http://localhost:8000/api/assets')
            .then(res => res.json())
            .then(data => {
                if (data.assets) {
                    setAssets(data.assets);
                }
                setLoading(false);
            })
            .catch(err => {
                console.error("Failed to load assets", err);
                setLoading(false);
            });
    };

    useEffect(() => {
        loadAssets();
    }, []);

    const attemptHeist = async (assetId) => {
        try {
            const response = await fetch('http://localhost:8000/api/heist', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ asset_id: assetId, agent_name: 'USER' })
            });
            const result = await response.json();

            setActionFeedback({
                type: result.success ? 'success' : 'error',
                message: result.msg
            });

            if (result.success) {
                loadAssets(); // Refresh
            }

            setTimeout(() => setActionFeedback(null), 3000);
        } catch (err) {
            console.error('Heist failed:', err);
            setActionFeedback({ type: 'error', message: 'Network error during heist.' });
            setTimeout(() => setActionFeedback(null), 3000);
        }
    };

    const tradeAsset = async (assetId, price) => {
        try {
            const response = await fetch('http://localhost:8000/api/trade', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ asset_id: assetId, buyer_name: 'USER', amount: price })
            });
            const result = await response.json();

            setActionFeedback({
                type: result.success ? 'success' : 'error',
                message: result.msg
            });

            if (result.success) {
                loadAssets();
            }

            setTimeout(() => setActionFeedback(null), 3000);
        } catch (err) {
            console.error('Trade failed:', err);
            setActionFeedback({ type: 'error', message: 'Network error during trade.' });
            setTimeout(() => setActionFeedback(null), 3000);
        }
    };

    return (
        <div className="min-h-screen bg-black text-green-500 font-mono p-6">
            {/* Header */}
            <div className="flex items-center justify-between mb-8 border-b border-green-900 pb-4">
                <div className="flex items-center gap-4">
                    <Link to="/" className="p-2 border border-green-800 rounded hover:bg-green-900/30 transition-colors">
                        <ArrowLeft size={20} />
                    </Link>
                    <div>
                        <h1 className="text-2xl font-black tracking-widest text-pink-500 flex items-center gap-2">
                            <Lock size={24} /> SECURE_VAULT // NFT_MARKET
                        </h1>
                        <div className="text-xs text-green-700">CYBERVERSE_DATASET_V1.0 • STEAL OR TRADE</div>
                    </div>
                </div>
                <div className="text-right">
                    <div className="text-3xl font-bold text-green-400">{assets.length}</div>
                    <div className="text-[10px] uppercase text-gray-500">Total Artifacts</div>
                </div>
            </div>

            {/* Action Feedback */}
            {actionFeedback && (
                <motion.div
                    initial={{ opacity: 0, y: -20 }}
                    animate={{ opacity: 1, y: 0 }}
                    exit={{ opacity: 0 }}
                    className={`mb-4 p-3 border rounded text-center font-bold ${actionFeedback.type === 'success'
                            ? 'bg-green-900/30 border-green-500 text-green-400'
                            : 'bg-red-900/30 border-red-500 text-red-400'
                        }`}
                >
                    {actionFeedback.message}
                </motion.div>
            )}

            {/* Gallery Grid */}
            {loading ? (
                <div className="flex justify-center items-center h-[60vh]">
                    <Loader className="animate-spin text-green-500" size={48} />
                </div>
            ) : (
                <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-4">
                    {assets.map((asset, index) => {
                        const isLocked = asset.status === 'LOCKED';
                        const isSystemOwned = asset.owner === 'SYSTEM';

                        return (
                            <motion.div
                                key={asset.id}
                                initial={{ opacity: 0, y: 20 }}
                                animate={{ opacity: 1, y: 0 }}
                                transition={{ delay: index * 0.02 }}
                                className={`group relative aspect-square border rounded overflow-hidden transition-all ${isLocked
                                        ? 'border-yellow-700 bg-yellow-900/10'
                                        : 'border-gray-800 bg-gray-900/30 hover:border-pink-500'
                                    }`}
                            >
                                {/* Image */}
                                <img
                                    src={asset.path}
                                    alt={asset.id}
                                    loading="lazy"
                                    className="w-full h-full object-cover opacity-70 group-hover:opacity-100 transition-opacity"
                                />

                                {/* Status Badge */}
                                <div className="absolute top-2 right-2">
                                    {isLocked ? (
                                        <Lock size={16} className="text-yellow-500" />
                                    ) : (
                                        <Unlock size={16} className="text-green-500" />
                                    )}
                                </div>

                                {/* Owner Badge */}
                                {!isSystemOwned && (
                                    <div className="absolute top-2 left-2 flex items-center gap-1 bg-black/80 px-2 py-1 rounded text-[9px]">
                                        <User size={10} className="text-blue-400" />
                                        <span className="text-blue-300">{asset.owner}</span>
                                    </div>
                                )}

                                {/* Hover Info */}
                                <div className="absolute inset-0 bg-black/90 opacity-0 group-hover:opacity-100 transition-opacity flex flex-col items-center justify-center gap-2 p-3">
                                    <div className="text-[11px] text-pink-400 font-bold truncate w-full text-center">
                                        {asset.id}
                                    </div>
                                    <div className="flex items-center gap-1 text-yellow-400 text-sm font-bold">
                                        <DollarSign size={12} />
                                        {asset.price} ETH
                                    </div>
                                    <div className="text-[9px] text-gray-500">
                                        Security: {asset.security_level}/100
                                    </div>

                                    {/* Action Buttons */}
                                    <div className="flex gap-2 mt-2">
                                        <button
                                            onClick={() => attemptHeist(asset.id)}
                                            className="flex items-center gap-1 px-3 py-1 bg-red-900/50 border border-red-600 text-red-400 text-[10px] rounded hover:bg-red-800/70 transition-colors"
                                        >
                                            <Zap size={10} />
                                            HEIST
                                        </button>
                                        <button
                                            onClick={() => tradeAsset(asset.id, asset.price)}
                                            className="flex items-center gap-1 px-3 py-1 bg-green-900/50 border border-green-600 text-green-400 text-[10px] rounded hover:bg-green-800/70 transition-colors"
                                        >
                                            <DollarSign size={10} />
                                            BUY
                                        </button>
                                    </div>
                                </div>
                            </motion.div>
                        );
                    })}
                </div>
            )}

            {assets.length === 0 && !loading && (
                <div className="text-center text-gray-500 mt-20">
                    NO ASSETS FOUND IN SECURE STORAGE.
                </div>
            )}
        </div>
    );
};

export default AssetsPage;
