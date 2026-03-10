"""
测试配置
"""

import pytest
import asyncio


@pytest.fixture(scope="session")
def event_loop():
    """创建事件循环"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture
def mock_config():
    """模拟配置"""
    return {
        "timeout": 30,
        "retry": 3
    }


@pytest.fixture
def sample_trend_data():
    """模拟热点数据"""
    return {
        "platform": "douyin",
        "title": "测试热点",
        "hot_value": 1000000,
        "category": "科技"
    }


@pytest.fixture
def sample_script_params():
    """模拟脚本参数"""
    return {
        "topic": "人工智能",
        "style": "口播",
        "duration": 60
    }
