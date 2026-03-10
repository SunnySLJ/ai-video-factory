"""
发布打包 Skill
功能：生成发布素材包、导出文件、对接发布平台
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import uuid
import zipfile
import os


class PublishSkill:
    """发布打包Skill"""
    
    name = "publish_skill"
    version = "1.0.0"
    description = "生成发布素材包、导出文件、对接发布平台"
    
    metadata = {
        "skill_name": "publish_skill",
        "version": "1.0.0",
        "description": "生成发布素材包、导出文件、对接发布平台",
        "input_schema": {
            "type": "object",
            "properties": {
                "video": {"type": "object", "description": "视频信息"},
                "subtitle": {"type": "string", "description": "字幕文件路径"},
                "cover": {"type": "string", "description": "封面图路径"},
                "title": {"type": "string", "description": "标题"},
                "description": {"type": "string", "description": "描述"},
                "tags": {"type": "array", "description": "标签"},
                "platforms": {"type": "array", "description": "发布平台"},
                "publish_type": {
                    "type": "string",
                    "enum": ["package", "export", "publish"],
                    "description": "发布类型"
                }
            },
            "required": ["video"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "data": {"type": "object"}
            }
        },
        "timeout": 120
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
    
    async def execute(self, params: Dict) -> Dict:
        video = params.get("video", {})
        subtitle = params.get("subtitle")
        cover = params.get("cover")
        title = params.get("title", "视频标题")
        description = params.get("description", "")
        tags = params.get("tags", [])
        platforms = params.get("platforms", [])
        publish_type = params.get("publish_type", "package")
        
        task_id = str(uuid.uuid4())
        
        if publish_type == "package":
            return await self.create_package(task_id, video, subtitle, cover, title, description, tags)
        elif publish_type == "export":
            return await self.export_files(task_id, video, subtitle, cover)
        elif publish_type == "publish":
            return await self.publish_to_platforms(task_id, video, title, description, tags, platforms)
        
        return {"success": False, "message": f"Unknown publish type: {publish_type}"}
    
    async def create_package(
        self, 
        task_id: str, 
        video: Dict, 
        subtitle: str, 
        cover: str,
        title: str,
        description: str,
        tags: List[str]
    ) -> Dict:
        """创建发布素材包"""
        
        # 素材包内容
        package_content = {
            "package_id": task_id,
            "created_at": datetime.now().isoformat(),
            "video": {
                "file": video.get("file_name", "video.mp4"),
                "url": video.get("url"),
                "duration": video.get("duration"),
                "resolution": video.get("resolution"),
                "size": video.get("size")
            },
            "subtitle": {
                "file": "subtitle.srt" if subtitle else None,
                "url": subtitle
            },
            "cover": {
                "file": "cover.jpg" if cover else None,
                "url": cover
            },
            "publish_info": {
                "title": title,
                "description": description,
                "tags": tags,
                "platforms": []
            }
        }
        
        # 生成发布文案
        platform_captions = self._generate_captions(title, description, tags, ["抖音", "快手", "小红书", "B站"])
        
        package_content["publish_info"]["platforms"] = platform_captions
        
        # 模拟打包
        package_url = f"https://storage.example.com/packages/{task_id}.zip"
        
        return {
            "success": True,
            "data": {
                "task_id": task_id,
                "type": "package",
                "package_url": package_url,
                "package_size": "25MB",
                "files": [
                    {"name": "video.mp4", "type": "video", "size": "15MB"},
                    {"name": "subtitle.srt", "type": "subtitle", "size": "2KB"},
                    {"name": "cover.jpg", "type": "image", "size": "500KB"},
                    {"name": "publish_info.json", "type": "config", "size": "1KB"}
                ],
                "captions": platform_captions,
                "created_at": datetime.now().isoformat()
            }
        }
    
    async def export_files(
        self, 
        task_id: str, 
        video: Dict, 
        subtitle: str, 
        cover: str
    ) -> Dict:
        """导出文件"""
        
        files = []
        
        # 视频
        files.append({
            "name": "video.mp4",
            "url": video.get("url"),
            "type": "video",
            "size": video.get("size", "15MB")
        })
        
        # 字幕
        if subtitle:
            files.append({
                "name": "subtitle.srt",
                "url": subtitle,
                "type": "subtitle"
            })
        
        # 封面
        if cover:
            files.append({
                "name": "cover.jpg",
                "url": cover,
                "type": "image"
            })
        
        return {
            "success": True,
            "data": {
                "task_id": task_id,
                "type": "export",
                "files": files,
                "exported_at": datetime.now().isoformat()
            }
        }
    
    async def publish_to_platforms(
        self, 
        task_id: str, 
        video: Dict,
        title: str,
        description: str,
        tags: List[str],
        platforms: List[str]
    ) -> Dict:
        """发布到平台"""
        
        if not platforms:
            platforms = ["抖音", "快手", "小红书", "B站"]
        
        # 模拟发布结果
        publish_results = []
        
        for platform in platforms:
            result = {
                "platform": platform,
                "status": "success" if len(platform) % 2 == 0 else "pending",
                "message": f"已发布到{platform}",
                "publish_url": f"https://{platform}.com/video/{task_id}" if len(platform) % 2 == 0 else None,
                "published_at": datetime.now().isoformat() if len(platform) % 2 == 0 else None
            }
            publish_results.append(result)
        
        success_count = sum(1 for r in publish_results if r["status"] == "success")
        
        return {
            "success": success_count > 0,
            "data": {
                "task_id": task_id,
                "type": "publish",
                "total_platforms": len(platforms),
                "success_count": success_count,
                "failed_count": len(platforms) - success_count,
                "results": publish_results,
                "created_at": datetime.now().isoformat()
            }
        }
    
    def _generate_captions(self, title: str, description: str, tags: List[str], platforms: List[str]) -> Dict:
        """生成各平台发布文案"""
        
        captions = {}
        
        for platform in platforms:
            if platform == "抖音":
                captions[platform] = {
                    "title": title[:30],
                    "description": f"{description[:200]} #{' #'.join(tags[:5])}",
                    "tips": "建议添加热门话题"
                }
            elif platform == "快手":
                captions[platform] = {
                    "title": title[:25],
                    "description": f"{description[:150]}",
                    "tips": "建议添加地理位置"
                }
            elif platform == "小红书":
                captions[platform] = {
                    "title": title[:20],
                    "description": f"{description[:500]}\n\n{' '.join(['#' + tag for tag in tags[:10]])}",
                    "tips": "建议添加话题标签"
                }
            elif platform == "B站":
                captions[platform] = {
                    "title": title,
                    "description": f"{description}\n\n标签: {', '.join(tags)}",
                    "tips": "建议添加分区信息"
                }
        
        return captions


def create_skill(config: Optional[Dict] = None):
    return PublishSkill(config)
