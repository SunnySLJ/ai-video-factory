"""
视频路由
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

router = APIRouter()


class VideoRequest(BaseModel):
    script_id: str
    materials: List[dict] = []
    settings: dict = {}


class VideoTaskResponse(BaseModel):
    task_id: str
    status: str
    progress: int


@router.post("/generate")
async def generate_video(request: VideoRequest):
    """生成视频"""
    task_id = str(uuid.uuid4())
    
    return {
        "success": True,
        "data": {
            "task_id": task_id,
            "status": "processing",
            "progress": 0,
            "message": "视频生成任务已创建"
        }
    }


@router.get("/tasks/{task_id}")
async def get_video_task(task_id: str):
    """获取视频任务"""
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


@router.get("")
async def list_videos(limit: int = 20, offset: int = 0):
    """视频列表"""
    videos = [
        {
            "id": str(uuid.uuid4()),
            "title": f"视频{i+1}",
            "thumbnail": "https://example.com/thumb.jpg",
            "duration": 60,
            "created_at": "2026-03-10T10:00:00Z"
        }
        for i in range(limit)
    ]
    
    return {
        "success": True,
        "data": {
            "videos": videos,
            "total": 100
        }
    }


@router.get("/{video_id}")
async def get_video(video_id: str):
    """获取视频详情"""
    return {
        "success": True,
        "data": {
            "id": video_id,
            "title": "视频标题",
            "url": "https://storage.example.com/videos/xxx.mp4",
            "duration": 60
        }
    }
