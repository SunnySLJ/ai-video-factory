"""
标题生成 Skill
功能：生成吸引眼球的标题
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import random


class TitleGenerateSkill:
    """标题生成Skill"""
    
    name = "title_generate_skill"
    version = "1.0.0"
    description = "生成吸引眼球的标题"
    
    metadata = {
        "skill_name": "title_generate_skill",
        "version": "1.0.0",
        "description": "生成吸引眼球的标题",
        "input_schema": {
            "type": "object",
            "properties": {
                "topic": {"type": "string", "description": "主题"},
                "style": {
                    "type": "string",
                    "enum": ["抖音", "快手", "小红书", "B站", "微博", "auto"],
                    "description": "目标平台"
                },
                "count": {"type": "integer", "default": 5, "description": "生成数量"},
                "type": {"type": "string", "description": "标题类型偏好"}
            },
            "required": ["topic"]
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
    
    # 标题模板库
    TITLE_TEMPLATES = {
        "数字型": [
            "X个{topic}，第X个最实用",
            "X个关于{topic}的秘密，一般人我不说",
            "学会这X招{topic}，让你受益终身",
            "X个{topic}技巧，看完就会",
            "{topic}必知的X件事，早知道早受益"
        ],
        "疑问型": [
            "为什么你的{topic}总是做不好？",
            "{topic}到底怎么玩？90%的人都错了",
            "你真的了解{topic}吗？",
            "关于{topic}，你最想知道的是什么？",
            "{topic}的正确方式，你掌握了吗？"
        ],
        "痛点型": [
            "千万别{topic}，否则你会后悔！",
            "{topic}的X个坑，踩过一个就够受",
            "不会{topic}？看完这篇就够了",
            "{topic}必看！否则亏大了",
            "别再这样{topic}了，危害很大"
        ],
        "悬念型": [
            "原来{topic}这么简单，后悔没早知道",
            "{topic}的真相，竟然是这样",
            "竟然有人这样{topic}，太意外了",
            "{topic}的背后，隐藏着这些秘密",
            "看完这个{topic}，我彻底震惊了"
        ],
        "干货型": [
            "最全{topic}攻略，看这一篇就够了",
            "{topic}从入门到精通，看这篇",
            "一篇讲透{topic}，建议收藏",
            "{topic}最强指南，干货满满",
            "关于{topic}，这是最专业的一次解读"
        ]
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        topic = params.get("topic", "")
        style = params.get("style", "auto")
        count = params.get("count", 5)
        title_type = params.get("type")
        
        if not topic:
            return {"success": False, "message": "Topic is required"}
        
        # 选择标题类型
        if style == "抖音":
            types = ["数字型", "悬念型", "干货型"]
        elif style == "快手":
            types = ["痛点型", "悬念型"]
        elif style == "小红书":
            types = ["干货型", "数字型"]
        elif style == "B站":
            types = ["干货型", "数字型"]
        elif style == "微博":
            types = ["疑问型", "悬念型"]
        else:
            types = list(self.TITLE_TEMPLATES.keys())
        
        if title_type:
            types = [title_type]
        
        # 生成标题
        titles = []
        
        while len(titles) < count:
            title_type = random.choice(types)
            templates = self.TITLE_TEMPLATES[title_type]
            template = random.choice(templates)
            
            # 填充标题
            title = template.replace("{topic}", topic)
            
            # 替换X为数字
            if "X" in title:
                x_value = random.randint(3, 10)
                title = title.replace("X", str(x_value))
            
            # 去重
            if title not in [t["title"] for t in titles]:
                titles.append({
                    "title": title,
                    "type": title_type,
                    "style": style if style != "auto" else "通用",
                    "score": self._calculate_score(title, title_type)
                })
        
        # 按分数排序
        titles.sort(key=lambda x: x["score"], reverse=True)
        
        # 推荐
        recommended = titles[0]["title"] if titles else ""
        
        return {
            "success": True,
            "data": {
                "topic": topic,
                "target_platform": style,
                "titles": titles,
                "recommended": recommended,
                "timestamp": datetime.now().isoformat()
            }
        }
    
    def _calculate_score(self, title: str, title_type: str) -> float:
        """计算标题吸引力分数"""
        score = 0.8
        
        # 数字加分
        if any(c.isdigit() for c in title):
            score += 0.1
        
        # 疑问词加分
        if any(w in title for w in ["？", "吗", "怎么", "为什么", "如何"]):
            score += 0.05
        
        # 强烈词汇加分
        if any(w in title for w in ["竟然", "原来", "千万别", "必看", "最全"]):
            score += 0.05
        
        # 长度适中加分
        if 10 <= len(title) <= 25:
            score += 0.05
        
        return round(score, 2)


def create_skill(config: Optional[Dict] = None):
    return TitleGenerateSkill(config)
