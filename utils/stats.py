import json
import os
import asyncio
from datetime import datetime
from typing import Dict

from config import STATS_FILE

# Lock for thread-safe file operations
stats_lock = asyncio.Lock()


async def load_stats() -> Dict:
    """Load statistics from file"""
    async with stats_lock:
        if not os.path.exists(STATS_FILE):
            return {
                'date': datetime.now().strftime('%Y-%m-%d'),
                'video': 0,
                'audio': 0,
                'total': 0
            }
        
        try:
            with open(STATS_FILE, 'r') as f:
                stats = json.load(f)
                
            # Check if stats are from today
            today = datetime.now().strftime('%Y-%m-%d')
            if stats.get('date') != today:
                # Reset stats for new day
                stats = {
                    'date': today,
                    'video': 0,
                    'audio': 0,
                    'total': 0
                }
                await save_stats(stats)
            
            return stats
        except Exception:
            return {
                'date': datetime.now().strftime('%Y-%m-%d'),
                'video': 0,
                'audio': 0,
                'total': 0
            }


async def save_stats(stats: Dict):
    """Save statistics to file"""
    async with stats_lock:
        try:
            with open(STATS_FILE, 'w') as f:
                json.dump(stats, f, indent=2)
        except Exception as e:
            print(f"Error saving stats: {e}")


async def increment_stats(download_type: str):
    """Increment download statistics"""
    stats = await load_stats()
    
    if download_type == 'video':
        stats['video'] += 1
    elif download_type == 'audio':
        stats['audio'] += 1
    
    stats['total'] = stats['video'] + stats['audio']
    
    await save_stats(stats)


async def get_stats() -> Dict:
    """Get current statistics"""
    return await load_stats()