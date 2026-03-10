"""
使用量路由
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("")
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


@router.get("/history")
async def get_usage_history():
    """获取使用量历史"""
    return {
        "success": True,
        "data": {
            "records": []
        }
    }
