# 🎬 AI混剪工厂 SaaS 平台

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/)
[![Vue](https://img.shields.io/badge/Vue-3.4+-green.svg)](https://vuejs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-orange.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**基于 OpenClaw Agent + Skills 构建的云端内容生产系统**

</div>

## ✨ 特性

- 🔥 **多平台热点采集** - 抖音/快手/小红书/B站/微博
- 📊 **爆款分析** - 标题/钩子/结构/评论分析
- ✍️ **AI脚本生成** - 口播/带货/干货/剧情脚本
- 📁 **素材管理** - 视频/图片/BGM素材库
- 🎬 **智能混剪** - 自动配音/字幕/BGM/成片
- 👥 **多租户SaaS** - 套餐收费/白标/私有部署

## 🏗️ 技术架构

```
┌─────────────────────────────────────────────────────────────┐
│                        前端 (Vue3 + Element Plus)           │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                        API层 (FastAPI)                      │
├─────────────────────────────────────────────────────────────┤
│  认证  │  热点  │  脚本  │  视频  │  素材  │  套餐      │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    OpenClaw Agent 层                       │
├──────────┬──────────┬──────────┬──────────┬──────────────┤
│ Trend    │ Viral    │ Script   │ Media    │ Production   │
│ Agent    │ Agent    │ Agent    │ Agent    │ Agent       │
└──────────┴──────────┴──────────┴──────────┴──────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                      Skill 层 (14个)                       │
├─────────────────────────────────────────────────────────────┤
│ 热点采集 │ 爆款分析 │ 脚本生成 │ 素材处理 │ 视频生成    │
└─────────────────────────────────────────────────────────────┘
                              │
┌─────────────────────────────────────────────────────────────┐
│                    基础设施层                              │
│    PostgreSQL  │  Redis  │  MinIO  │  FFmpeg            │
└─────────────────────────────────────────────────────────────┘
```

## 🚀 快速开始

### Docker部署（推荐）

```bash
# 克隆项目
git clone https://github.com/your-repo/ai-video-factory.git
cd ai-video-factory

# 启动服务
docker-compose -f docker/docker-compose.yml up -d

# 访问
# 前端: http://localhost:3000
# API: http://localhost:8080/docs
```

### 本地开发

```bash
# 安装依赖
make install

# 启动开发服务
make dev
```

## 📁 项目结构

```
ai-video-factory/
├── .github/workflows/     # CI/CD
├── docker/               # Docker配置
│   ├── Dockerfile.api
│   ├── Dockerfile.frontend
│   ├── docker-compose.yml
│   └── nginx.conf
├── docs/                # 文档
│   ├── API.md
│   ├── DEPLOY.md
│   └── SKILLS.md
├── frontend/            # Vue3前端
│   ├── src/
│   │   ├── views/     # 7个页面
│   │   └── router/
│   └── package.json
├── src/
│   ├── agents/         # 5个Agent
│   │   ├── trend_agent.py
│   │   ├── viral_agent.py
│   │   ├── script_agent.py
│   │   ├── media_agent.py
│   │   └── production_agent.py
│   ├── api/           # FastAPI
│   │   ├── main.py
│   │   ├── v1/       # API v1
│   │   └── middleware.py
│   ├── skills/        # 14个Skill
│   │   ├── hot_trend/
│   │   ├── analysis/
│   │   ├── script/
│   │   ├── media/
│   │   ├── video/
│   │   └── publish/
│   ├── workflows/    # 工作流
│   ├── db/           # 数据库
│   │   ├── models/
│   │   └── database.py
│   ├── constants.py  # 常量
│   ├── exceptions.py # 异常
│   ├── utils.py      # 工具
│   └── logging_config.py
├── Makefile
└── README.md
```

## 📦 核心模块

### Agent (5个)

| Agent | 功能 |
|-------|------|
| Trend Agent | 热点发现 |
| Viral Agent | 爆款分析 |
| Script Agent | 脚本生成 |
| Media Agent | 素材匹配 |
| Production Agent | 成片生成 |

### Skill (14个)

| 分类 | Skills |
|------|--------|
| 热点采集 | douyin_hot, xhs_hot, bilibili_hot |
| 爆款分析 | viral_analysis, comment_analysis |
| 脚本生成 | script_generate, title_generate |
| 素材处理 | media_search |
| 视频生成 | tts, subtitle, video_mix, bgm_match |
| 发布 | publish, webhook |

## 💰 套餐

| 套餐 | 价格 | 热点 | 脚本 | 视频 |
|------|------|------|------|------|
| 基础版 | ¥199/月 | 200 | 300 | 50 |
| 专业版 | ¥499/月 | 1000 | 2000 | 300 |
| 企业版 | ¥999/月 | 不限 | 不限 | 不限 |

## 📖 文档

- [API文档](docs/API.md)
- [部署指南](docs/DEPLOY.md)
- [Skill使用指南](docs/SKILLS.md)

## 🤝 贡献

欢迎提交 Issue 和 PR！

## 📄 License

MIT License
