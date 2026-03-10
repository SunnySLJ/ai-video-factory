# AI混剪工厂 - Skill 使用指南

## 概述

Skill是AI混剪工厂的核心能力模块，每个Skill负责完成特定的业务功能。

## Skill列表

### 热点采集类 (hot_trend)

| Skill ID | 名称 | 功能 | 超时 |
|-----------|------|------|------|
| douyin_hot_skill | 抖音热点 | 获取抖音热点榜、热门视频 | 30s |
| xhs_hot_skill | 小红书热点 | 获取小红书热门笔记、话题 | 30s |
| bilibili_hot_skill | B站热点 | 获取B站热门视频、UP主 | 30s |

### 爆款分析类 (analysis)

| Skill ID | 名称 | 功能 | 超时 |
|-----------|------|------|------|
| viral_analysis_skill | 爆款分析 | 分析视频结构、提取标题和钩子模板 | 60s |

### 脚本生成类 (script)

| Skill ID | 名称 | 功能 | 超时 |
|-----------|------|------|------|
| script_generate_skill | 脚本生成 | 生成口播/分镜脚本 | 120s |
| title_generate_skill | 标题生成 | 生成吸引眼球的标题 | 30s |

### 素材处理类 (media)

| Skill ID | 名称 | 功能 | 超时 |
|-----------|------|------|------|
| media_search_skill | 素材搜索 | 在素材库中搜索素材 | 30s |

### 视频生成类 (video)

| Skill ID | 名称 | 功能 | 超时 |
|-----------|------|------|------|
| tts_skill | TTS配音 | 文本转语音 | 60s |
| subtitle_skill | 字幕生成 | 生成SRT/ASS字幕 | 30s |
| video_mix_skill | 视频混剪 | 自动混剪生成成片 | 300s |
| bgm_match_skill | BGM匹配 | 匹配背景音乐 | 30s |

### 发布类 (publish)

| Skill ID | 名称 | 功能 | 超时 |
|-----------|------|------|------|
| publish_skill | 发布打包 | 生成发布包、导出、多平台发布 | 120s |

## 使用方式

### 1. 直接调用

```python
from skills import create_skill_instance

# 创建Skill实例
skill = create_skill_instance("douyin_hot_skill")

# 执行Skill
result = await skill.execute({
    "action": "hot_list",
    "limit": 10
})
```

### 2. 通过注册表

```python
from skills import get_skill, list_skills

# 获取Skill信息
skill_info = get_skill("viral_analysis_skill")

# 按分类列出Skills
hot_trend_skills = list_skills("hot_trend")
```

### 3. 通过Agent调用

```python
# 通过Trend Agent调用热点Skill
agent = TrendAgent()
result = await agent.execute({
    "type": "discover",
    "params": {"platforms": ["douyin", "xhs"]}
})
```

## Skill开发规范

### 基本结构

```python
class MySkill:
    name = "my_skill"
    version = "1.0.0"
    description = "Skill描述"
    
    metadata = {
        "skill_name": "my_skill",
        "version": "1.0.0",
        "description": "Skill描述",
        "input_schema": {...},
        "output_schema": {...},
        "timeout": 30
    }
    
    def __init__(self, config=None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        # Skill逻辑
        return {
            "success": True,
            "data": {...}
        }

def create_skill(config=None):
    return MySkill(config)
```

### 输出格式

所有Skill必须返回以下格式：

```python
{
    "success": True/False,
    "data": {...},      # 业务数据
    "message": "..."    # 错误信息（可选）
}
```

## Skill组合使用

### 示例：完整视频生成流程

```python
# 1. 获取热点
douyin_skill = create_skill_instance("douyin_hot_skill")
trends = await douyin_skill.execute({"action": "hot_list"})

# 2. 爆款分析
viral_skill = create_skill_instance("viral_analysis_skill")
analysis = await viral_skill.execute({"video_info": trends[0]})

# 3. 生成脚本
script_skill = create_skill_instance("script_generate_skill")
script = await script_skill.execute({
    "topic": "AI人工智能",
    "style": "口播",
    "duration": 60
})

# 4. 素材匹配
media_skill = create_skill_instance("media_search_skill")
materials = await media_skill.execute({"keyword": "AI"})

# 5. 生成配音
tts = create_skill_instance("tts_skill")
audio = await tts.execute({"text": script["oral_script"]})

# 6. 生成字幕
subtitle = create_skill_instance("subtitle_skill")
sub = await subtitle.execute({
    "text": script["oral_script"],
    "duration": 60
})

# 7. 视频混剪
mix = create_skill_instance("video_mix_skill")
video = await mix.execute({
    "script": script,
    "materials": materials,
    "tts_audio": audio
})

# 8. 发布打包
publish = create_skill_instance("publish_skill")
package = await publish.execute({
    "video": video,
    "title": "AI教程"
})
```
