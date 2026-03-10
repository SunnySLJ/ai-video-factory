"""
素材路由
"""

from fastapi import APIRouter, UploadFile, File
from pydantic import BaseModel
from typing import Optional
import uuid

router = APIRouter()


@router.get("")
async def list_materials(
    type: Optional[str] = None,
    category: Optional[str] = None,
    limit: int = 20,
    offset: int = 0
):
    """素材列表"""
    return {
        "success": True,
        "data": {
            "materials": [],
            "total": 0
        }
    }


@router.post("/upload")
async def upload_material(
    file: UploadFile = File(...),
    category: Optional[str] = None,
    tags: Optional[str] = None
):
    """上传素材"""
    material_id = str(uuid.uuid4())
    
    return {
        "success": True,
        "data": {
            "material_id": material_id,
            "url": f"https://storage.example.com/materials/{material_id}"
        }
    }


@router.get("/{material_id}")
async def get_material(material_id: str):
    """获取素材详情"""
    return {
        "success": True,
        "data": {
            "id": material_id,
            "name": "素材.mp4",
            "url": "https://storage.example.com/materials/xxx.mp4"
        }
    }


@router.delete("/{material_id}")
async def delete_material(material_id: str):
    """删除素材"""
    return {"success": True}
