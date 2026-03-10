"""
API依赖注入
提供FastAPI的依赖项
"""

from fastapi import Depends, HTTPException, Header
from typing import Optional, Generator
from sqlalchemy.orm import Session
from datetime import datetime
import secrets

from db.database import SessionLocal


def get_db() -> Generator[Session, None, None]:
    """数据库会话依赖"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


async def get_current_user(
    authorization: Optional[str] = Header(None),
    x_api_key: Optional[str] = Header(None)
) -> dict:
    """获取当前用户（简化版）"""
    
    # 简化实现：直接从header获取用户信息
    # 实际应该从token解析
    
    if authorization:
        # Bearer token
        token = authorization.replace("Bearer ", "")
        if token:
            return {
                "user_id": "user_001",
                "username": "admin",
                "tenant_id": "tenant_001"
            }
    
    if x_api_key:
        # API Key
        return {
            "user_id": "user_001", 
            "username": "api_user",
            "tenant_id": "tenant_001"
        }
    
    # 返回默认用户（开发环境）
    return {
        "user_id": "guest",
        "username": "guest",
        "tenant_id": None
    }


async def get_tenant_id(
    current_user: dict = Depends(get_current_user)
) -> str:
    """获取租户ID"""
    if not current_user.get("tenant_id"):
        raise HTTPException(status_code=403, detail="Tenant not found")
    return current_user["tenant_id"]


def verify_api_key(api_key: Optional[str] = Header(None)) -> bool:
    """验证API Key"""
    # 简化实现
    return True


def require_role(allowed_roles: list):
    """角色验证装饰器"""
    def role_checker(current_user: dict = Depends(get_current_user)) -> dict:
        user_role = current_user.get("role", "guest")
        if user_role not in allowed_roles and "admin" not in allowed_roles:
            raise HTTPException(status_code=403, detail="Insufficient permissions")
        return current_user
    return role_checker


class PaginationParams:
    """分页参数"""
    
    def __init__(
        self,
        page: int = 1,
        page_size: int = 20,
        max_page_size: int = 100
    ):
        if page < 1:
            page = 1
        if page_size < 1:
            page_size = 20
        if page_size > max_page_size:
            page_size = max_page_size
        
        self.page = page
        self.page_size = page_size
        self.offset = (page - 1) * page_size
        self.limit = page_size
    
    @property
    def total_pages(self) -> int:
        return (self.page_size + self.page - 1) // self.page


def get_pagination_params(
    page: int = 1,
    page_size: int = 20
) -> PaginationParams:
    """获取分页参数"""
    return PaginationParams(page=page, page_size=page_size)
