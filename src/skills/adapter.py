"""
OpenClaw Skill适配器
将AI混剪工厂的Skill适配为OpenClaw可调用的格式
"""

from typing import Dict, Any, Optional, Callable
import json
import asyncio
from datetime import datetime


class OpenClawSkillAdapter:
    """OpenClaw Skill适配器"""
    
    def __init__(self, skill_instance: Any):
        self.skill = skill_instance
        self.name = getattr(skill_instance, 'name', 'unknown')
        self.version = getattr(skill_instance, 'version', '1.0.0')
        self.metadata = getattr(skill_instance, 'metadata', {})
    
    def get_schema(self) -> Dict:
        """获取Skill schema"""
        return {
            "name": self.name,
            "version": self.version,
            "description": self.metadata.get("description", ""),
            "input_schema": self.metadata.get("input_schema", {}),
            "output_schema": self.metadata.get("output_schema", {}),
            "timeout": self.metadata.get("timeout", 30),
            "retry_policy": self.metadata.get("retry_policy", {})
        }
    
    async def execute(self, params: Dict) -> Dict:
        """执行Skill"""
        try:
            result = await self.skill.execute(params)
            
            # 标准化输出格式
            return {
                "ok": True,
                "skill": self.name,
                "version": self.version,
                "result": result,
                "timestamp": datetime.now().isoformat()
            }
        except Exception as e:
            return {
                "ok": False,
                "skill": self.name,
                "error": str(e),
                "timestamp": datetime.now().isoformat()
            }


class SkillLoader:
    """Skill加载器"""
    
    def __init__(self):
        self.adapters: Dict[str, OpenClawSkillAdapter] = {}
        self._load_all_skills()
    
    def _load_all_skills(self):
        """加载所有Skills"""
        # 动态导入并注册所有Skill
        skill_modules = [
            ("douyin_hot_skill", "skills.hot_trend.douyin_hot_skill"),
            ("xhs_hot_skill", "skills.hot_trend.xhs_hot_skill"),
            ("bilibili_hot_skill", "skills.hot_trend.bilibili_hot_skill"),
            ("viral_analysis_skill", "skills.analysis.viral_analysis_skill"),
            ("comment_analysis_skill", "skills.analysis.comment_analysis_skill"),
            ("script_generate_skill", "skills.script.script_generate_skill"),
            ("title_generate_skill", "skills.script.title_generate_skill"),
            ("media_search_skill", "skills.media.media_search_skill"),
            ("tts_skill", "skills.video.tts_skill"),
            ("subtitle_skill", "skills.video.subtitle_skill"),
            ("video_mix_skill", "skills.video.video_mix_skill"),
            ("bgm_match_skill", "skills.video.bgm_match_skill"),
            ("publish_skill", "skills.publish.publish_skill"),
            ("webhook_skill", "skills.publish.webhook_skill"),
        ]
        
        for skill_name, module_path in skill_modules:
            try:
                # 延迟导入，避免循环依赖
                import importlib
                module = importlib.import_module(f"src.{module_path}")
                if hasattr(module, 'create_skill'):
                    skill_instance = module.create_skill()
                    self.adapters[skill_name] = OpenClawSkillAdapter(skill_instance)
            except Exception as e:
                print(f"Failed to load skill {skill_name}: {e}")
    
    def get_skill(self, name: str) -> Optional[OpenClawSkillAdapter]:
        """获取Skill适配器"""
        return self.adapters.get(name)
    
    def list_skills(self) -> list:
        """列出所有Skills"""
        return [
            {
                "name": adapter.name,
                "version": adapter.version,
                "schema": adapter.get_schema()
            }
            for adapter in self.adapters.values()
        ]
    
    async def execute_skill(self, name: str, params: Dict) -> Dict:
        """执行Skill"""
        adapter = self.get_skill(name)
        if not adapter:
            return {
                "ok": False,
                "error": f"Skill not found: {name}"
            }
        
        return await adapter.execute(params)


# 全局Skill加载器
_skill_loader: Optional[SkillLoader] = None


def get_skill_loader() -> SkillLoader:
    """获取Skill加载器"""
    global _skill_loader
    if _skill_loader is None:
        _skill_loader = SkillLoader()
    return _skill_loader


async def execute_skill(name: str, params: Dict) -> Dict:
    """执行Skill的便捷函数"""
    loader = get_skill_loader()
    return await loader.execute_skill(name, params)


def list_all_skills() -> list:
    """列出所有Skills的便捷函数"""
    loader = get_skill_loader()
    return loader.list_skills()
