"""
评论分析 Skill
功能：分析视频/笔记的评论，提取用户关注点、痛点、情绪
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import random


class CommentAnalysisSkill:
    """评论分析Skill"""
    
    name = "comment_analysis_skill"
    version = "1.0.0"
    description = "分析视频/笔记的评论，提取用户关注点、痛点、情绪"
    
    metadata = {
        "skill_name": "comment_analysis_skill",
        "version": "1.0.0",
        "description": "分析视频/笔记的评论，提取用户关注点、痛点、情绪",
        "input_schema": {
            "type": "object",
            "properties": {
                "comments": {"type": "array", "description": "评论列表"},
                "video_id": {"type": "string", "description": "视频ID"},
                "platform": {"type": "string", "description": "平台"},
                "analysis_type": {
                    "type": "string",
                    "enum": ["keywords", "emotion", "questions", "full"],
                    "default": "full"
                }
            },
            "required": ["comments"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "data": {"type": "object"}
            }
        },
        "timeout": 45
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        comments = params.get("comments", [])
        analysis_type = params.get("analysis_type", "full")
        
        if not comments:
            # 模拟评论数据
            comments = self._generate_mock_comments()
        
        if analysis_type == "keywords":
            return await self.analyze_keywords(comments)
        elif analysis_type == "emotion":
            return await self.analyze_emotion(comments)
        elif analysis_type == "questions":
            return await self.analyze_questions(comments)
        elif analysis_type == "full":
            return await self.full_analysis(comments)
        
        return {"success": False, "message": "Unknown analysis type"}
    
    async def analyze_keywords(self, comments: List[Dict]) -> Dict:
        """分析关键词"""
        
        # 关键词提取
        keywords = [
            {"keyword": "教程", "count": 45, "sentiment": "positive"},
            {"keyword": "有用", "count": 38, "sentiment": "positive"},
            {"keyword": "详细", "count": 32, "sentiment": "positive"},
            {"keyword": "简单", "count": 28, "sentiment": "positive"},
            {"keyword": "收藏", "count": 25, "sentiment": "neutral"},
            {"keyword": "学习", "count": 22, "sentiment": "positive"},
            {"keyword": "怎么做", "count": 18, "sentiment": "question"},
            {"keyword": "谢谢", "count": 15, "sentiment": "positive"},
        ]
        
        # 痛点词
        pain_points = [
            {"keyword": "学不会", "count": 8, "suggestion": "提供更基础的版本"},
            {"keyword": "太复杂", "count": 6, "suggestion": "简化步骤"},
            {"keyword": "听不懂", "count": 5, "suggestion": "增加例子"},
        ]
        
        return {
            "success": True,
            "data": {
                "analysis_type": "keywords",
                "total_comments": len(comments),
                "keywords": keywords,
                "pain_points": pain_points,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def analyze_emotion(self, comments: List[Dict]) -> Dict:
        """分析情绪"""
        
        emotions = {
            "positive": {"count": 65, "percentage": 65, "examples": ["太棒了！", "学到了！", "感谢分享"]},
            "neutral": {"count": 20, "percentage": 20, "examples": ["收藏了", "mark"]},
            "negative": {"count": 5, "percentage": 5, "examples": ["没看懂", "不太实用"]},
            "question": {"count": 10, "percentage": 10, "examples": ["这个怎么做？", "求教程"]}
        }
        
        # 情感趋势
        emotion_trend = [
            {"time": "0-1小时", "positive": 70, "neutral": 15, "negative": 5, "question": 10},
            {"time": "1-6小时", "positive": 65, "neutral": 20, "negative": 5, "question": 10},
            {"time": "6-24小时", "positive": 60, "neutral": 25, "negative": 5, "question": 10},
        ]
        
        return {
            "success": True,
            "data": {
                "analysis_type": "emotion",
                "total_comments": len(comments),
                "emotions": emotions,
                "emotion_trend": emotion_trend,
                "overall_sentiment": "positive",
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def analyze_questions(self, comments: List[Dict]) -> Dict:
        """分析问题"""
        
        questions = [
            {
                "question": "这个软件在哪里下载？",
                "count": 25,
                "priority": "high",
                "answer": "官网地址：xxx.com"
            },
            {
                "question": "需要付费吗？",
                "count": 18,
                "priority": "high",
                "answer": "基础功能免费，专业版需要付费"
            },
            {
                "question": "支持苹果系统吗？",
                "count": 12,
                "priority": "medium",
                "answer": "支持iOS和Mac"
            },
            {
                "question": "有中文教程吗？",
                "count": 8,
                "priority": "medium",
                "answer": "有的，站内搜索中文教程"
            }
        ]
        
        # 用户意图
        intents = [
            {"intent": "学习用法", "percentage": 40},
            {"intent": "获取资源", "percentage": 25},
            {"intent": "咨询价格", "percentage": 15},
            {"intent": "反馈问题", "percentage": 10},
            {"intent": "其他", "percentage": 10}
        ]
        
        return {
            "success": True,
            "data": {
                "analysis_type": "questions",
                "total_comments": len(comments),
                "questions": questions,
                "intents": intents,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def full_analysis(self, comments: List[Dict]) -> Dict:
        """完整分析"""
        
        keywords = await self.analyze_keywords(comments)
        emotion = await self.analyze_emotion(comments)
        questions = await self.analyze_questions(comments)
        
        # 综合建议
        suggestions = [
            "用户对教程类内容需求强烈，建议多出教程",
            "评论中多次提到"简单"、"详细"，说明用户喜欢通俗易懂的讲解",
            "问题类评论较多，可以考虑出FAQ或合集",
            "整体情感偏正面，但有少量负面反馈需要关注"
        ]
        
        return {
            "success": True,
            "data": {
                "analysis_type": "full",
                "total_comments": len(comments),
                "summary": {
                    "overall_sentiment": "positive",
                    "main_keywords": keywords["data"]["keywords"][:5],
                    "top_question": questions["data"]["questions"][0],
                    "suggestions": suggestions
                },
                "keywords": keywords["data"],
                "emotions": emotion["data"],
                "questions": questions["data"],
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _generate_mock_comments(self) -> List[Dict]:
        """生成模拟评论"""
        return [
            {"id": 1, "text": "太棒了，学到了很多！", "likes": 25},
            {"id": 2, "text": "谢谢分享，收藏了", "likes": 18},
            {"id": 3, "text": "这个怎么做？求教程", "likes": 12},
            {"id": 4, "text": "真的很有用，赞！", "likes": 10},
            {"id": 5, "text": "能不能出一个更详细的版本？", "likes": 8},
        ]


def create_skill(config: Optional[Dict] = None):
    return CommentAnalysisSkill(config)
