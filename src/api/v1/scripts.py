"""
脚本路由
"""

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

router = APIRouter()


class ScriptRequest(BaseModel):
    topic: str
    style: str = "口播"
    duration: int = 60
    platform: str = "抖音"
    viral_template: Optional[dict] = None


class ScriptResponse(BaseModel):
    id: str
    topic: str
    style: str
    oral_script: dict
    titles: List[str]
    tags: List[str]


@router.post("/generate")
async def generate_script(request: ScriptRequest):
    """生成脚本"""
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
                "content": f"今天来聊聊{request.topic}...",
                "ending": "喜欢的话点个赞再走！"
            },
            "titles": [
                f"必看！{request.topic}的5个技巧",
                f"关于{request.topic}，你必须知道的事"
            ],
            "tags": [request.topic, "干货"]
        }
    }


@router.get("/{script_id}")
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


@router.put("/{script_id}")
async def update_script(script_id: str, script: dict):
    """更新脚本"""
    return {"success": True, "data": script}


@router.delete("/{script_id}")
async def delete_script(script_id: str):
    """删除脚本"""
    return {"success": True, "message": f"脚本 {script_id} 已删除"}
