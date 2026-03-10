"""
用户路由
"""

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


@router.get("/me")
async def get_current_user():
    """获取当前用户"""
    return {
        "success": True,
        "data": {
            "id": "user_001",
            "username": "admin",
            "email": "admin@example.com",
            "role": "admin"
        }
    }


@router.put("/me")
async def update_current_user(user: dict):
    """更新当前用户"""
    return {"success": True, "data": user}


@router.get("")
async def list_users():
    """用户列表"""
    return {
        "success": True,
        "data": {
            "users": []
        }
    }
