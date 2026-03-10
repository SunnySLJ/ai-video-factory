"""
AI脚本生成 Skill
功能：根据热点+爆款模板生成口播脚本、分镜脚本
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import random


class ScriptGenerateSkill:
    """AI脚本生成Skill"""
    
    name = "script_generate_skill"
    version = "1.0.0"
    description = "根据热点和爆款模板生成口播脚本、分镜脚本"
    
    metadata = {
        "skill_name": "script_generate_skill",
        "version": "1.0.0",
        "description": "根据热点和爆款模板生成口播脚本、分镜脚本",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string", "description": "主题"},
                "style": {
                    "type": "string", 
                    "enum": ["口播", "解说", "带货", "干货", "剧情"],
                    "description": "风格"
                },
                "duration": {"type": "integer", "description": "时长(秒)"},
                "platform": {"type": "string", "description": "目标平台"},
                "viral_template": {"type": "object", "description": "爆款模板"},
                "script_type": {
                    "type": "string",
                    "enum": ["oral", "storyboard", "full"],
                    "description": "脚本类型"
                }
            },
            "required": ["topic", "style"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "data": {"type": "object"}
            }
        },
        "timeout": 120
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        topic = params.get("topic", "")
        style = params.get("style", "口播")
        duration = params.get("duration", 60)
        script_type = params.get("script_type", "full")
        
        if script_type == "oral":
            return await self.generate_oral_script(topic, style, duration)
        elif script_type == "storyboard":
            return await self.generate_storyboard(topic, style, duration)
        elif script_type == "full":
            return await self.generate_full_script(topic, style, duration)
        
        return {"success": False, "message": "Unknown script type"}
    
    async def generate_oral_script(self, topic: str, style: str, duration: int) -> Dict:
        """生成口播脚本"""
        
        hook_templates = [
            "你知道{topic}吗？",
            "今天来聊聊{topic}，",
            "关于{topic}，我发现了",
        ]
        
        content_templates = [
            "首先，{point1}。其次，{point2}。最后，{point3}。",
            "第一点，{point1}。第二点，{point2}。第三点，{point3}。",
        ]
        
        ending_templates = [
            "你学会了吗？有问题评论区见！",
            "喜欢的话点个赞再走！",
            "关注我，下期教你更多！",
        ]
        
        hook = random.choice(hook_templates).format(topic=topic)
        content = random.choice(content_templates).format(
            point1=f"{topic}的第一个要点",
            point2=f"{topic}的核心技巧",
            point3=f"{topic}的注意事项"
        )
        ending = random.choice(ending_templates)
        
        words_count = len(hook + content + ending)
        estimated_duration = words_count // 3  # 约每秒3个字
        
        return {
            "success": True,
            "data": {
                "script_type": "oral",
                "topic": topic,
                "style": style,
                "duration": estimated_duration,
                "script": {
                    "hook": hook,
                    "content": content,
                    "ending": ending,
                    "full_text": f"{hook}\n\n{content}\n\n{ending}"
                },
                "words_count": words_count,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def generate_storyboard(self, topic: str, style: str, duration: int) -> Dict:
        """生成分镜脚本"""
        
        shots = [
            {
                "shot": 1,
                "duration": 3,
                "scene": "开场",
                "action": "镜头对准主角",
                "dialogue": hook_templates[0].format(topic=topic),
                "camera": "特写"
            },
            {
                "shot": 2,
                "duration": 15,
                "scene": "介绍",
                "action": "展示{topic}相关内容",
                "dialogue": "今天来详细说说{topic}".format(topic=topic),
                "camera": "中景"
            },
            {
                "shot": 3,
                "duration": 20,
                "scene": "讲解",
                "action": "演示要点",
                "dialogue": content_templates[0].format(
                    point1=f"{topic}第一个技巧",
                    point2=f"{topic}关键点",
                    point3=f"{topic}要注意的"
                ),
                "camera": "近景"
            },
            {
                "shot": 4,
                "duration": 5,
                "scene": "总结",
                "action": "回顾要点",
                "dialogue": "总结一下刚才说的内容",
                "camera": "中景"
            },
            {
                "shot": 5,
                "duration": 3,
                "scene": "结尾",
                "action": "引导互动",
                "dialogue": ending_templates[0],
                "camera": "特写"
            }
        ]
        
        hook_templates = ["你知道{topic}吗？", "今天来聊聊{topic}，"]
        content_templates = ["首先，{point1}。其次，{point2}。最后，{point3}。"]
        ending_templates = ["你学会了吗？有问题评论区见！"]
        
        return {
            "success": True,
            "data": {
                "script_type": "storyboard",
                "topic": topic,
                "style": style,
                "shots": shots,
                "total_duration": sum(s["duration"] for s in shots),
                "timestamp": datetime.now().isoformat()
            }
        }
    
    async def generate_full_script(self, topic: str, style: str, duration: int) -> Dict:
        """生成完整脚本（包含口播+分镜）"""
        
        oral = await self.generate_oral_script(topic, style, duration)
        storyboard = await self.generate_storyboard(topic, style, duration)
        
        return {
            "success": True,
            "data": {
                "script_type": "full",
                "topic": topic,
                "style": style,
                "target_duration": duration,
                "oral_script": oral["data"]["script"],
                "storyboard": storyboard["data"]["shots"],
                "titles": [
                    f"必看！{topic}的5个技巧",
                    f"关于{topic}，你必须知道的事",
                    f"{topic}全攻略，看完就会"
                ],
                "cover_suggestions": [
                    f"{topic}技巧",
                    f"{topic}必看"
                ],
                "tags": [topic, "干货", "分享"],
                "timestamp": datetime.now().isoformat()
            }
        }


hook_templates = ["你知道{topic}吗？", "今天来聊聊{topic}，"]
content_templates = ["首先，{point1}。其次，{point2}。最后，{point3}。"]
ending_templates = ["你学会了吗？有问题评论区见！"]


def create_skill(config: Optional[Dict] = None):
    return ScriptGenerateSkill(config)
