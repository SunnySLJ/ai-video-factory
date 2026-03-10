"""
B站热点采集 Skill
"""

from typing import Dict, Optional
from datetime import datetime
import json


class BilibiliHotSkill:
    """B站热点采集Skill"""
    
    name = "bilibili_hot_skill"
    version = "1.0.0"
    description = "获取B站热门视频、热门话题、热门UP主"
    
    metadata = {
        "skill_name": "bilibili_hot_skill",
        "version": "1.0.0",
        "description": "获取B站热门视频、热门话题、热门UP主",
        "input_schema": {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["hot_videos", "hot_topics", "popular_creators"],
                    "description": "执行动作"
                },
                "category": {"type": "string", "description": "分区"},
                "limit": {"type": "integer", "default": 20}
            },
            "required": ["action"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "data": {"type": "object"}
            }
        },
        "timeout": 30
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        action = params.get("action", "hot_videos")
        
        if action == "hot_videos":
            return await self.get_hot_videos(params)
        elif action == "hot_topics":
            return await self.get_hot_topics(params)
        elif action == "popular_creators":
            return await self.get_popular_creators(params)
        
        return {"success": False, "message": f"Unknown action: {action}"}
    
    async def get_hot_videos(self, params: Dict) -> Dict:
        limit = params.get("limit", 20)
        
        videos = [
            {
                "rank": i + 1,
                "title": f"B站热门视频{i+1}",
                "author": f"UP主{i+1}",
                "author_mid": f"mid_{i}",
                "play": 1000000 - i * 50000,
                "like": 50000 - i * 2000,
                "coin": 20000 - i * 1000,
                "favorite": 30000 - i * 1500,
                "share": 10000 - i * 500,
                "reply": 5000 - i * 200,
                "duration": "10:30",
                "category": "科技",
                "tags": ["热门", "推荐"],
                "bvid": f"BV1xxx{i:04d}"
            }
            for i in range(limit)
        ]
        
        return {
            "success": True,
            "data": {
                "platform": "bilibili",
                "timestamp": datetime.now().isoformat(),
                "videos": videos,
                "total": len(videos)
            }
        }
    
    async def get_hot_topics(self, params: Dict) -> Dict:
        topics = [
            {"topic": "#B站跨年晚会#", "heat": 9500, "posts": 50000},
            {"topic": "#2026拜年纪#", "heat": 8800, "posts": 42000},
            {"topic": "#B站课堂#", "heat": 6500, "posts": 28000},
        ]
        
        return {
            "success": True,
            "data": {
                "platform": "bilibili",
                "topics": topics
            }
        }
    
    async def get_popular_creators(self, params: Dict) -> Dict:
        creators = [
            {"rank": i + 1, "name": f"UP主{i+1}", "fans": 1000000 - i * 50000, "category": "科技"}
            for i in range(10)
        ]
        
        return {
            "success": True,
            "data": {
                "platform": "bilibili",
                "creators": creators
            }
        }


def create_skill(config: Optional[Dict] = None):
    return BilibiliHotSkill(config)
