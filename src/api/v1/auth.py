"""
认证路由
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from datetime import datetime, timedelta

router = APIRouter()


class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    email: str
    password: str
    username: str


class AuthResponse(BaseModel):
    token: str
    user: dict


@router.post("/login", response_model=AuthResponse)
async def login(request: LoginRequest):
    """用户登录"""
    # 简化实现
    return AuthResponse(
        token=f"token_{int(datetime.now().timestamp())}",
        user={
            "id": "user_001",
            "email": request.email,
            "username": request.email.split("@")[0],
            "role": "admin"
        }
    )


@router.post("/register", response_model=AuthResponse)
async def register(request: RegisterRequest):
    """用户注册"""
    # 简化实现
    return AuthResponse(
        token=f"token_{int(datetime.now().timestamp())}",
        user={
            "id": "user_new",
            "email": request.email,
            "username": request.username,
            "role": "member"
        }
    )


@router.post("/logout")
async def logout():
    """退出登录"""
    return {"success": True, "message": "已退出登录"}


@router.get("/me")
async def get_current_user():
    """获取当前用户"""
    return {
        "id": "user_001",
        "email": "admin@example.com",
        "username": "admin",
        "role": "admin"
    }
