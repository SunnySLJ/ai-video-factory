"""
BGM匹配 Skill
功能：根据视频内容/情绪自动匹配背景音乐
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import uuid
import random


class BGMMatchSkill:
    """BGM匹配Skill"""
    
    name = "bgm_match_skill"
    version = "1.0.0"
    description = "根据视频内容/情绪自动匹配背景音乐"
    
    metadata = {
        "skill_name": "bgm_match_skill",
        "version": "1.0.0",
        "description": "根据视频内容/情绪自动匹配背景音乐",
        "input_schema": {
            "type": "object",
            "properties": {
                "emotion": {
                    "type": "string",
                    "enum": ["happy", "sad", "exciting", "calm", "tense", "relaxed", "auto"],
                    "description": "目标情绪"
                },
                "video_type": {"type": "string", "description": "视频类型"},
                "duration": {"type": "integer", "description": "需要的时长(秒)"},
                "style": {"type": "string", "description": "风格"},
                "bpm_min": {"type": "integer", "description": "最低BPM"},
                "bpm_max": {"type": "integer", "description": "最高BPM"}
            },
            "required": ["emotion"]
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
    
    # BGM素材库
    BGM_LIBRARY = {
        "happy": [
            {"name": "阳光明媚", "bpm": 120, "duration": 60, "style": "流行", "mood": "欢快"},
            {"name": "快乐时光", "bpm": 130, "duration": 90, "style": "电子", "mood": "活力"},
            {"name": "童年的回忆", "bpm": 100, "duration": 120, "style": "抒情", "mood": "温馨"},
        ],
        "sad": [
            {"name": "雨夜", "bpm": 70, "duration": 60, "style": "钢琴", "mood": "忧郁"},
            {"name": "思念", "bpm": 65, "duration": 90, "style": "弦乐", "mood": "悲伤"},
        ],
        "exciting": [
            {"name": "战斗时刻", "bpm": 150, "duration": 60, "style": "摇滚", "mood": "激烈"},
            {"name": "极限运动", "bpm": 140, "duration": 90, "style": "电子", "mood": "刺激"},
        ],
        "calm": [
            {"name": "清晨", "bpm": 80, "duration": 60, "style": "自然", "mood": "平静"},
            {"name": "冥想", "bpm": 60, "duration": 120, "style": "氛围", "mood": "放松"},
        ],
        "tense": [
            {"name": "悬疑", "bpm": 90, "duration": 60, "style": "古典", "mood": "紧张"},
            {"name": "追逐", "bpm": 160, "duration": 30, "style": "电子", "mood": "激烈"},
        ],
        "relaxed": [
            {"name": "下午茶", "bpm": 85, "duration": 60, "style": "爵士", "mood": "悠闲"},
            {"name": "漫步", "bpm": 75, "duration": 90, "style": "流行", "mood": "轻松"},
        ]
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        emotion = params.get("emotion", "auto")
        video_type = params.get("video_type")
        duration = params.get("duration", 60)
        style = params.get("style")
        
        # 自动识别情绪
        if emotion == "auto":
            emotion = self._detect_emotion(video_type)
        
        # 获取匹配的BGM
        candidates = self.BGM_LIBRARY.get(emotion, self.BGM_LIBRARY["calm"])
        
        # 按风格过滤
        if style:
            candidates = [c for c in candidates if c["style"] == style]
        
        # 模拟生成BGM（实际需要调用音频处理）
        matched_bgm = []
        
        for i, bgm in enumerate(candidates[:5]):
            bgm_item = {
                "id": str(uuid.uuid4()),
                "name": bgm["name"],
                "bpm": bgm["bpm"],
                "duration": bgm["duration"],
                "style": bgm["style"],
                "mood": bgm["mood"],
                "url": f"https://storage.example.com/bgm/{uuid.uuid4().hex[:8]}.mp3",
                "loop_count": (duration // bgm["duration"]) + 1,
                "match_score": 0.95 - i * 0.05,
                "usage_count": random.randint(100, 10000)
            }
            matched_bgm.append(bgm_item)
        
        # 推荐最佳匹配
        recommended = matched_bgm[0] if matched_bgm else None
        
        return {
            "success": True,
            "data": {
                "emotion": emotion,
                "video_type": video_type,
                "requested_duration": duration,
                "matched_bgm": matched_bgm,
                "recommended": recommended,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _detect_emotion(self, video_type: str) -> str:
        """根据视频类型自动识别情绪"""
        emotion_map = {
            "教程": "calm",
            "种草": "happy",
            "剧情": "tense",
            "搞笑": "happy",
            "知识": "calm",
            "美食": "happy",
            "旅行": "exciting",
            "情感": "sad"
        }
        return emotion_map.get(video_type, "calm")


def create_skill(config: Optional[Dict] = None):
    return BGMMatchSkill(config)
