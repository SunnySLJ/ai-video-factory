"""
API版本和路由
"""

from fastapi import APIRouter
from api.v1 import routes

# 创建v1路由
api_router = APIRouter(prefix="/api/v1")

# 注册各个模块的路由
api_router.include_router(routes.auth.router, tags=["认证"])
api_router.include_router(routes.trends.router, prefix="/trends", tags=["热点"])
api_router.include_router(routes.scripts.router, prefix="/scripts", tags=["脚本"])
api_router.include_router(routes.videos.router, prefix="/videos", tags=["视频"])
api_router.include_router(routes.materials.router, prefix="/materials", tags=["素材"])
api_router.include_router(routes.tasks.router, prefix="/tasks", tags=["任务"])
api_router.include_router(routes.users.router, prefix="/users", tags=["用户"])
api_router.include_router(routes.plans.router, prefix="/plans", tags=["套餐"])
api_router.include_router(routes.usage.router, prefix="/usage", tags=["使用量"])
