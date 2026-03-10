"""
Skill测试
"""

import pytest
from skills.hot_trend.douyin_hot_skill import DouyinHotSkill
from skills.script.script_generate_skill import ScriptGenerateSkill
from skills.video.tts_skill import TTSSkill


class TestDouyinHotSkill:
    """抖音热点Skill测试"""
    
    @pytest.mark.asyncio
    async def test_get_hot_list(self, mock_config):
        """测试获取热点列表"""
        skill = DouyinHotSkill(mock_config)
        
        result = await skill.execute({
            "action": "hot_list",
            "limit": 10
        })
        
        assert result["success"] is True
        assert "data" in result
        assert result["data"]["platform"] == "douyin"
        assert len(result["data"]["hot_list"]) == 10
    
    @pytest.mark.asyncio
    async def test_get_keyword_trend(self, mock_config):
        """测试关键词趋势"""
        skill = DouyinHotSkill(mock_config)
        
        result = await skill.execute({
            "action": "keyword_trend",
            "keyword": "AI"
        })
        
        assert result["success"] is True
        assert result["data"]["keyword"] == "AI"


class TestScriptGenerateSkill:
    """脚本生成Skill测试"""
    
    @pytest.mark.asyncio
    async def test_generate_oral_script(self, mock_config):
        """测试生成口播脚本"""
        skill = ScriptGenerateSkill(mock_config)
        
        result = await skill.execute({
            "topic": "人工智能",
            "style": "口播",
            "duration": 60,
            "script_type": "oral"
        })
        
        assert result["success"] is True
        assert "script" in result["data"]
        assert "hook" in result["data"]["script"]
        assert "content" in result["data"]["script"]
        assert "ending" in result["data"]["script"]
    
    @pytest.mark.asyncio
    async def test_generate_full_script(self, mock_config):
        """测试生成完整脚本"""
        skill = ScriptGenerateSkill(mock_config)
        
        result = await skill.execute({
            "topic": "AI教程",
            "style": "干货",
            "duration": 90,
            "script_type": "full"
        })
        
        assert result["success"] is True
        assert "oral_script" in result["data"]
        assert "storyboard" in result["data"]
        assert "titles" in result["data"]


class TestTTSSkill:
    """TTS Skill测试"""
    
    @pytest.mark.asyncio
    async def test_generate_tts(self, mock_config):
        """测试生成配音"""
        skill = TTSSkill(mock_config)
        
        result = await skill.execute({
            "text": "你好，这是一个测试",
            "voice": "xiaoxiao",
            "speed": 1.0
        })
        
        assert result["success"] is True
        assert "audio_url" in result["data"]
        assert result["data"]["voice"] == "xiaoxiao"
    
    @pytest.mark.asyncio
    async def test_empty_text(self, mock_config):
        """测试空文本"""
        skill = TTSSkill(mock_config)
        
        result = await skill.execute({
            "text": ""
        })
        
        assert result["success"] is False
