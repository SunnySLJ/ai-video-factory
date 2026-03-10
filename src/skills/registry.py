"""
AI混剪工厂 - Skill注册表
统一管理所有Skill的元信息和加载
"""

from typing import Dict, Any, Optional, Type
import importlib
import os


class SkillRegistry:
    """Skill注册表"""
    
    def __init__(self):
        self.skills: Dict[str, Dict[str, Any]] = {}
        self._register_all_skills()
    
    def _register_all_skills(self):
        """注册所有Skill"""
        
        # 热点采集类
        self.register("douyin_hot_skill", {
            "category": "hot_trend",
            "name": "抖音热点采集",
            "version": "1.0.0",
            "description": "获取抖音热点榜、热门视频和关键词热点",
            "enabled": True,
            "timeout": 30
        })
        
        self.register("xhs_hot_skill", {
            "category": "hot_trend",
            "name": "小红书热点采集",
            "version": "1.0.0",
            "description": "获取小红书热门笔记、关键词和话题",
            "enabled": True,
            "timeout": 30
        })
        
        self.register("bilibili_hot_skill", {
            "category": "hot_trend",
            "name": "B站热点采集",
            "version": "1.0.0",
            "description": "获取B站热门视频、话题和UP主",
            "enabled": True,
            "timeout": 30
        })
        
        # 爆款分析类
        self.register("viral_analysis_skill", {
            "category": "analysis",
            "name": "爆款分析",
            "version": "1.0.0",
            "description": "分析热视频结构、提取标题模板、开头钩子",
            "enabled": True,
            "timeout": 60
        })
        
        self.register("title_generate_skill", {
            "category": "script",
            "name": "标题生成",
            "version": "1.0.0",
            "description": "生成吸引眼球的标题",
            "enabled": True,
            "timeout": 30
        })
        
        # 脚本生成类
        self.register("script_generate_skill", {
            "category": "script",
            "name": "脚本生成",
            "version": "1.0.0",
            "description": "根据热点和爆款模板生成口播脚本、分镜脚本",
            "enabled": True,
            "timeout": 120
        })
        
        # 素材处理类
        self.register("media_search_skill", {
            "category": "media",
            "name": "素材搜索",
            "version": "1.0.0",
            "description": "在素材库中搜索素材",
            "enabled": True,
            "timeout": 30
        })
        
        # 视频生成类
        self.register("tts_skill", {
            "category": "video",
            "name": "TTS配音",
            "version": "1.0.0",
            "description": "将文本转换为语音",
            "enabled": True,
            "timeout": 60
        })
        
        self.register("subtitle_skill", {
            "category": "video",
            "name": "字幕生成",
            "version": "1.0.0",
            "description": "生成SRT/ASS字幕文件",
            "enabled": True,
            "timeout": 30
        })
        
        self.register("video_mix_skill", {
            "category": "video",
            "name": "视频混剪",
            "version": "1.0.0",
            "description": "根据脚本和素材自动混剪生成视频成片",
            "enabled": True,
            "timeout": 300
        })
        
        self.register("bgm_match_skill", {
            "category": "video",
            "name": "BGM匹配",
            "version": "1.0.0",
            "description": "根据视频内容/情绪自动匹配背景音乐",
            "enabled": True,
            "timeout": 30
        })
        
        # 发布类
        self.register("publish_skill", {
            "category": "publish",
            "name": "发布打包",
            "version": "1.0.0",
            "description": "生成发布素材包、导出文件、对接发布平台",
            "enabled": True,
            "timeout": 120
        })
    
    def register(self, skill_id: str, config: Dict[str, Any]):
        """注册Skill"""
        self.skills[skill_id] = {
            "id": skill_id,
            **config
        }
    
    def get(self, skill_id: str) -> Optional[Dict[str, Any]]:
        """获取Skill信息"""
        return self.skills.get(skill_id)
    
    def get_by_category(self, category: str) -> list:
        """按分类获取Skills"""
        return [
            s for s in self.skills.values()
            if s.get("category") == category
        ]
    
    def list_all(self) -> list:
        """列出所有Skills"""
        return list(self.skills.values())
    
    def list_enabled(self) -> list:
        """列出所有启用的Skills"""
        return [
            s for s in self.skills.values()
            if s.get("enabled", True)
        ]
    
    def enable(self, skill_id: str) -> bool:
        """启用Skill"""
        if skill_id in self.skills:
            self.skills[skill_id]["enabled"] = True
            return True
        return False
    
    def disable(self, skill_id: str) -> bool:
        """禁用Skill"""
        if skill_id in self.skills:
            self.skills[skill_id]["enabled"] = False
            return True
        return False


# 全局注册表实例
_registry = SkillRegistry()


def get_registry() -> SkillRegistry:
    """获取Skill注册表"""
    return _registry


def get_skill(skill_id: str) -> Optional[Dict[str, Any]]:
    """获取Skill信息"""
    return _registry.get(skill_id)


def list_skills(category: Optional[str] = None) -> list:
    """列出Skills"""
    if category:
        return _registry.get_by_category(category)
    return _registry.list_all()


def list_enabled_skills() -> list:
    """列出启用的Skills"""
    return _registry.list_enabled()


# Skill工厂函数映射
SKILL_FACTORIES = {
    "douyin_hot_skill": "skills.hot_trend.douyin_hot_skill:create_skill",
    "xhs_hot_skill": "skills.hot_trend.xhs_hot_skill:create_skill",
    "bilibili_hot_skill": "skills.hot_trend.bilibili_hot_skill:create_skill",
    "viral_analysis_skill": "skills.analysis.viral_analysis_skill:create_skill",
    "script_generate_skill": "skills.script.script_generate_skill:create_skill",
    "title_generate_skill": "skills.script.title_generate_skill:create_skill",
    "media_search_skill": "skills.media.media_search_skill:create_skill",
    "tts_skill": "skills.video.tts_skill:create_skill",
    "subtitle_skill": "skills.video.subtitle_skill:create_skill",
    "video_mix_skill": "skills.video.video_mix_skill:create_skill",
    "bgm_match_skill": "skills.video.bgm_match_skill:create_skill",
    "publish_skill": "skills.publish.publish_skill:create_skill",
}


def create_skill_instance(skill_id: str, config: Optional[Dict] = None):
    """创建Skill实例"""
    factory_path = SKILL_FACTORIES.get(skill_id)
    
    if not factory_path:
        raise ValueError(f"Unknown skill: {skill_id}")
    
    module_path, function_name = factory_path.rsplit(":", 1)
    
    try:
        module = importlib.import_module(f"skills.{module_path}")
        factory = getattr(module, function_name)
        return factory(config)
    except Exception as e:
        raise RuntimeError(f"Failed to create skill {skill_id}: {e}")
