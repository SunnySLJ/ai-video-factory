"""
Script Agent - 脚本生成代理
职责：调用脚本Skill生成脚本
"""

from typing import Dict, List, Optional
from datetime import datetime
import json


class ScriptAgent:
    """Script Agent - 脚本生成代理"""
    
    name = "script_agent"
    version = "1.0.0"
    description = "脚本生成代理，基于热点和爆款模板生成脚本"
    
    metadata = {
        "agent_name": "script_agent",
        "version": "1.0.0",
        "description": "脚本生成代理，生成口播脚本、分镜脚本、标题等",
        "role": "script_generation",
        "capabilities": [
            "script_generation",
            "title_generation",
            "storyboard_creation",
            "caption_generation"
        ],
        "skills_used": [
            "script_generate_skill",
            "title_generate_skill",
            "caption_generate_skill",
            "storyboard_skill"
        ]
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, task: Dict) -> Dict:
        task_type = task.get("type", "generate")
        params = task.get("params", {})
        
        if task_type == "generate":
            return await self.generate_script(params)
        elif task_type == "generate_titles":
            return await self.generate_titles(params)
        elif task_type == "create_storyboard":
            return await self.create_storyboard(params)
        
        return {"success": False, "message": f"Unknown task type: {task_type}"}
    
    async def generate_script(self, params: Dict) -> Dict:
        """生成脚本"""
        topic = params.get("topic", "")
        style = params.get("style", "口播")
        duration = params.get("duration", 60)
        platform = params.get("platform", "抖音")
        viral_template = params.get("viral_template", {})
        
        if not topic:
            return {"success": False, "message": "Topic is required"}
        
        # 调用脚本生成Skill
        script_result = {
            "success": True,
            "data": {
                "topic": topic,
                "style": style,
                "target_duration": duration,
                "target_platform": platform,
                "oral_script": {
                    "hook": f"你知道{topic}吗？",
                    "content": f"今天来聊聊{topic}，首先{topic}的第一点，其次{topic}的核心技巧，最后{topic}的注意事项。",
                    "ending": "喜欢的话点个赞再走！"
                },
                "titles": [
                    f"必看！{topic}的5个技巧",
                    f"关于{topic}，你必须知道的事",
                    f"{topic}全攻略，看完就会"
                ],
                "tags": [topic, "干货", "分享"],
                "created_at": datetime.now().isoformat()
            }
        }
        
        return {
            "success": True,
            "data": {
                "agent": "script_agent",
                "task_type": "generate",
                "script": script_result["data"],
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def generate_titles(self, params: Dict) -> Dict:
        """生成标题"""
        topic = params.get("topic", "")
        count = params.get("count", 5)
        style = params.get("style", "抖音")
        
        # 模拟生成标题
        title_templates = [
            f"必看！{topic}的X个技巧",
            f"关于{topic}，你必须知道的事",
            f"{topic}全攻略，看完就会",
            f"原来{topic}这么简单",
            f"X个方法让你{topic}",
            f"为什么你{topic}还不会？",
            f"{topic}必看的X个点",
            f"看完这篇{topic}，你就懂了"
        ]
        
        titles = []
        for i, template in enumerate(title_templates[:count]):
            titles.append({
                "id": i + 1,
                "title": template.replace("X", str(i + 1)).replace("topic", topic),
                "type": ["数字型", "疑问型", "干货型"][i % 3]
            })
        
        return {
            "success": True,
            "data": {
                "agent": "script_agent",
                "task_type": "generate_titles",
                "topic": topic,
                "titles": titles,
                "recommended": titles[0]["title"],
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def create_storyboard(self, params: Dict) -> Dict:
        """创建分镜"""
        script = params.get("script", {})
        duration = params.get("duration", 60)
        
        shots = [
            {
                "shot": 1,
                "duration": 3,
                "scene": "开场",
                "action": "镜头对准主角",
                "dialogue": script.get("hook", "开场白"),
                "camera": "特写",
                "bgm": "轻快"
            },
            {
                "shot": 2,
                "duration": 15,
                "scene": "介绍",
                "action": "展示内容",
                "dialogue": "今天来说说...",
                "camera": "中景",
                "bgm": "舒缓"
            },
            {
                "shot": 3,
                "duration": 20,
                "scene": "讲解",
                "action": "演示要点",
                "dialogue": "第一点...",
                "camera": "近景",
                "bgm": "无"
            },
            {
                "shot": 4,
                "duration": 15,
                "scene": "总结",
                "action": "回顾要点",
                "dialogue": "总结一下...",
                "camera": "中景",
                "bgm": "舒缓"
            },
            {
                "shot": 5,
                "duration": 5,
                "scene": "结尾",
                "action": "引导互动",
                "dialogue": "喜欢点赞！",
                "camera": "特写",
                "bgm": "轻快"
            }
        ]
        
        return {
            "success": True,
            "data": {
                "agent": "script_agent",
                "task_type": "create_storyboard",
                "shots": shots,
                "total_duration": sum(s["duration"] for s in shots),
                "timestamp": datetime.now().isoformat()
            }
        }


def create_agent(config: Optional[Dict] = None):
    return ScriptAgent(config)
