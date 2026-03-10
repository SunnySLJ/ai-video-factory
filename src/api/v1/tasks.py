"""
任务路由
"""

from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional, List
import uuid

router = APIRouter()


@router.get("")
async def list_tasks(
    type: Optional[str] = None,
    status: Optional[str] = None,
    limit: int = 20,
    offset: int = 0
):
    """任务列表"""
    return {
        "success": True,
        "data": {
            "tasks": [],
            "total": 0
        }
    }


@router.get("/{task_id}")
async def get_task(task_id: str):
    """获取任务详情"""
    return {
        "success": True,
        "data": {
            "id": task_id,
            "type": "video",
            "status": "completed",
            "progress": 100
        }
    }


@router.delete("/{task_id}")
async def cancel_task(task_id: str):
    """取消任务"""
    return {"success": True}
