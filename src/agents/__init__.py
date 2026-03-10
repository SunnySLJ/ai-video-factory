"""
AI混剪工厂 - Agents模块
"""

from .trend_agent import TrendAgent
from .viral_agent import ViralAgent
from .script_agent import ScriptAgent
from .media_agent import MediaAgent
from .production_agent import ProductionAgent


AGENT_REGISTRY = {
    "trend_agent": TrendAgent,
    "viral_agent": ViralAgent,
    "script_agent": ScriptAgent,
    "media_agent": MediaAgent,
    "production_agent": ProductionAgent,
}


def get_agent(agent_id: str):
    """获取Agent类"""
    return AGENT_REGISTRY.get(agent_id)


def create_agent(agent_id: str, config: dict = None):
    """创建Agent实例"""
    agent_class = get_agent(agent_id)
    if agent_class:
        return agent_class(config)
    return None


def list_agents():
    """列出所有Agent"""
    return list(AGENT_REGISTRY.keys())


__all__ = [
    "TrendAgent",
    "ViralAgent", 
    "ScriptAgent",
    "MediaAgent",
    "ProductionAgent",
    "AGENT_REGISTRY",
    "get_agent",
    "create_agent",
    "list_agents"
]
