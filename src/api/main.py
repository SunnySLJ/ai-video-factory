"""
AI混剪工厂 - API服务入口
"""

from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid

app = FastAPI(
    title="AI混剪工厂 API",
    description="AI视频内容生产系统API",
    version="1.0.0"
)

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ====================
# 请求模型
# ====================

class TrendRequest(BaseModel):
    platforms: List[str] = ["douyin", "xhs", "bilibili"]
    limit: int = 20
    category: Optional[str] = None

class ScriptRequest(BaseModel):
    topic: str
    style: str = "口播"
    duration: int = 60
    platform: str = "抖音"

class VideoRequest(BaseModel):
    script: Dict[str, Any]
    materials: List[Dict[str, Any]] = []
    settings: Dict[str, Any] = {}

class LoginRequest(BaseModel):
    email: str
    password: str

class RegisterRequest(BaseModel):
    email: str
    password: str
    username: str

# ====================
# 响应模型
# ====================

class ApiResponse(BaseModel):
    success: bool
    message: str = ""
    data: Optional[Dict[str, Any]] = None

# ====================
# 认证相关API
# ====================

@app.post("/api/auth/login", response_model=ApiResponse)
async def login(request: LoginRequest):
    """用户登录"""
    # 模拟登录
    return {
        "success": True,
        "message": "登录成功",
        "data": {
            "token": f"token_{uuid.uuid4().hex[:16]}",
            "user": {
                "id": str(uuid.uuid4()),
                "email": request.email,
                "username": request.email.split("@")[0],
                "role": "admin"
            }
        }
    }

@app.post("/api/auth/register", response_model=ApiResponse)
async def register(request: RegisterRequest):
    """用户注册"""
    return {
        "success": True,
        "message": "注册成功",
        "data": {
            "user_id": str(uuid.uuid4())
        }
    }

# ====================
# 热点相关API
# ====================

@app.post("/api/trends/discover", response_model=ApiResponse)
async def discover_trends(request: TrendRequest):
    """发现热点"""
    trends = []
    
    for platform in request.platforms:
        for i in range(request.limit):
            trends.append({
                "id": str(uuid.uuid4()),
                "platform": platform,
                "title": f"{platform}热点{i+1}",
                "hot_value": 1000000 - i * 50000,
                "category": request.category or "综合",
                "tags": ["热门"],
                "url": f"https://{platform}.com/hot/{i}"
            })
    
    trends.sort(key=lambda x: x["hot_value"], reverse=True)
    
    return {
        "success": True,
        "data": {
            "trends": trends[:request.limit],
            "total": len(trends),
            "timestamp": datetime.now().isoformat()
        }
    }

@app.get("/api/trends/{trend_id}", response_model=ApiResponse)
async def get_trend_detail(trend_id: str):
    """获取热点详情"""
    return {
        "success": True,
        "data": {
            "id": trend_id,
            "title": "热点详情",
            "content": "热点详细内容...",
            "videos": [
                {"id": str(uuid.uuid4()), "title": "相关视频1"},
                {"id": str(uuid.uuid4()), "title": "相关视频2"}
            ]
        }
    }

# ====================
# 脚本相关API
# ====================

@app.post("/api/scripts/generate", response_model=ApiResponse)
async def generate_script(request: ScriptRequest):
    """生成脚本"""
    if not request.topic:
        raise HTTPException(status_code=400, detail="Topic is required")
    
    script_id = str(uuid.uuid4())
    
    return {
        "success": True,
        "data": {
            "script_id": script_id,
            "topic": request.topic,
            "style": request.style,
            "duration": request.duration,
            "oral_script": {
                "hook": f"你知道{request.topic}吗？",
                "content": f"今天来聊聊{request.topic}，首先{request.topic}的第一点，其次{request.topic}的核心技巧，最后{request.topic}的注意事项。",
                "ending": "喜欢的话点个赞再走！"
            },
            "titles": [
                f"必看！{request.topic}的5个技巧",
                f"关于{request.topic}，你必须知道的事"
            ],
            "tags": [request.topic, "干货"],
            "created_at": datetime.now().isoformat()
        }
    }

@app.get("/api/scripts/{script_id}", response_model=ApiResponse)
async def get_script(script_id: str):
    """获取脚本"""
    return {
        "success": True,
        "data": {
            "script_id": script_id,
            "topic": "示例主题",
            "oral_script": {
                "hook": "开场",
                "content": "内容",
                "ending": "结尾"
            }
        }
    }

# ====================
# 视频相关API
# ====================

@app.post("/api/videos/generate", response_model=ApiResponse)
async def generate_video(request: VideoRequest):
    """生成视频"""
    task_id = str(uuid.uuid4())
    
    return {
        "success": True,
        "data": {
            "task_id": task_id,
            "status": "processing",
            "progress": 0,
            "message": "视频生成任务已创建",
            "created_at": datetime.now().isoformat()
        }
    }

@app.get("/api/videos/tasks/{task_id}", response_model=ApiResponse)
async def get_video_task(task_id: str):
    """获取视频任务状态"""
    return {
        "success": True,
        "data": {
            "task_id": task_id,
            "status": "completed",
            "progress": 100,
            "output": {
                "video_url": f"https://storage.example.com/videos/{task_id}.mp4",
                "duration": 60,
                "size": "15.2MB"
            }
        }
    }

@app.get("/api/videos", response_model=ApiResponse)
async def list_videos(limit: int = 20, offset: int = 0):
    """视频列表"""
    videos = [
        {
            "id": str(uuid.uuid4()),
            "title": f"视频{i+1}",
            "thumbnail": "https://example.com/thumb.jpg",
            "duration": 60,
            "created_at": datetime.now().isoformat()
        }
        for i in range(limit)
    ]
    
    return {
        "success": True,
        "data": {
            "videos": videos,
            "total": 100,
            "limit": limit,
            "offset": offset
        }
    }

# ====================
# 素材相关API
# ====================

@app.get("/api/materials", response_model=ApiResponse)
async def list_materials(
    type: Optional[str] = None,
    category: Optional[str] = None,
    limit: int = 20,
    offset: int = 0
):
    """素材列表"""
    materials = [
        {
            "id": str(uuid.uuid4()),
            "type": type or "video",
            "name": f"素材{i+1}",
            "url": f"https://storage.example.com/materials/{i}.mp4",
            "thumbnail": "https://example.com/thumb.jpg",
            "duration": 30,
            "size": "10MB",
            "created_at": datetime.now().isoformat()
        }
        for i in range(limit)
    ]
    
    return {
        "success": True,
        "data": {
            "materials": materials,
            "total": 100,
            "limit": limit,
            "offset": offset
        }
    }

@app.post("/api/materials/upload", response_model=ApiResponse)
async def upload_material():
    """上传素材"""
    return {
        "success": True,
        "data": {
            "material_id": str(uuid.uuid4()),
            "url": "https://storage.example.com/materials/xxx.mp4"
        }
    }

# ====================
# 租户/套餐相关API
# ====================

@app.get("/api/plans", response_model=ApiResponse)
async def list_plans():
    """套餐列表"""
    return {
        "success": True,
        "data": {
            "plans": [
                {
                    "id": "basic",
                    "name": "基础版",
                    "price": 199,
                    "features": {
                        "hot_trends": 200,
                        "scripts": 300,
                        "videos": 50
                    }
                },
                {
                    "id": "pro",
                    "name": "专业版",
                    "price": 499,
                    "features": {
                        "hot_trends": 1000,
                        "scripts": 2000,
                        "videos": 300
                    }
                },
                {
                    "id": "enterprise",
                    "name": "企业版",
                    "price": 999,
                    "features": {
                        "hot_trends": -1,
                        "scripts": -1,
                        "videos": -1
                    }
                }
            ]
        }
    }

@app.get("/api/usage", response_model=ApiResponse)
async def get_usage():
    """获取使用量"""
    return {
        "success": True,
        "data": {
            "hot_trends": {"used": 50, "total": 200},
            "scripts": {"used": 80, "total": 300},
            "videos": {"used": 10, "total": 50},
            "storage": {"used": 2.5, "total": 10}
        }
    }

# ====================
# 系统相关API
# ====================

@app.get("/api/health")
async def health_check():
    """健康检查"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }

@app.get("/")
async def root():
    """API根路径"""
    return {
        "name": "AI混剪工厂 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
