"""
套餐路由
"""

from fastapi import APIRouter

router = APIRouter()


@router.get("")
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


@router.get("/{plan_id}")
async def get_plan(plan_id: str):
    """获取套餐详情"""
    return {
        "success": True,
        "data": {
            "id": plan_id,
            "name": "专业版",
            "price": 499
        }
    }


@router.post("/subscribe")
async def subscribe_plan(plan_id: str):
    """订阅套餐"""
    return {
        "success": True,
        "message": "订阅成功"
    }
