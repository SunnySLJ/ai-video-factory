"""
Webhook通知 Skill
功能：发送Webhook通知到指定URL
"""

from typing import Dict, List, Optional
from datetime import datetime
import json
import asyncio
import aiohttp


class WebhookSkill:
    """Webhook通知Skill"""
    
    name = "webhook_skill"
    version = "1.0.0"
    description = "发送Webhook通知到指定URL"
    
    metadata = {
        "skill_name": "webhook_skill",
        "version": "1.0.0",
        "description": "发送Webhook通知到指定URL",
        "input_schema": {
            "type": "object",
            "properties": {
                "url": {"type": "string", "description": "Webhook URL"},
                "method": {
                    "type": "string",
                    "enum": ["POST", "GET", "PUT"],
                    "default": "POST"
                },
                "headers": {"type": "object", "description": "请求头"},
                "body": {"type": "object", "description": "请求体"},
                "retry": {
                    "type": "object",
                    "properties": {
                        "max_attempts": {"type": "integer", "default": 3},
                        "backoff": {"type": "integer", "default": 2}
                    }
                }
            },
            "required": ["url"]
        },
        "output_schema": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "data": {"type": "object"}
            }
        },
        "timeout": 30
    }
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {}
        self.default_headers = {
            "Content-Type": "application/json"
        }
    
    async def execute(self, params: Dict) -> Dict:
        url = params.get("url")
        method = params.get("method", "POST").upper()
        headers = params.get("headers", {})
        body = params.get("body", {})
        retry_config = params.get("retry", {})
        
        if not url:
            return {"success": False, "message": "URL is required"}
        
        # 合并请求头
        request_headers = {**self.default_headers, **headers}
        
        # 重试配置
        max_attempts = retry_config.get("max_attempts", 3)
        backoff = retry_config.get("backoff", 2)
        
        # 发送请求（带重试）
        last_error = None
        
        for attempt in range(max_attempts):
            try:
                async with aiohttp.ClientSession() as session:
                    if method == "POST":
                        async with session.post(
                            url, 
                            json=body, 
                            headers=request_headers,
                            timeout=aiohttp.ClientTimeout(total=30)
                        ) as response:
                            result = {
                                "status": response.status,
                                "body": await response.text()
                            }
                            
                            if response.status < 400:
                                return {
                                    "success": True,
                                    "data": {
                                        "url": url,
                                        "method": method,
                                        "status": response.status,
                                        "attempt": attempt + 1,
                                        "response": result,
                                        "timestamp": datetime.now().isoformat()
                                    }
                                }
                    elif method == "GET":
                        async with session.get(
                            url,
                            headers=request_headers,
                            timeout=aiohttp.ClientTimeout(total=30)
                        ) as response:
                            result = {
                                "status": response.status,
                                "body": await response.text()
                            }
                            
                            if response.status < 400:
                                return {
                                    "success": True,
                                    "data": {
                                        "url": url,
                                        "method": method,
                                        "status": response.status,
                                        "attempt": attempt + 1,
                                        "response": result,
                                        "timestamp": datetime.now().isoformat()
                                    }
                                }
                                
            except Exception as e:
                last_error = str(e)
                
                # 如果不是最后一次尝试，等待后重试
                if attempt < max_attempts - 1:
                    await asyncio.sleep(backoff * (attempt + 1))
        
        return {
            "success": False,
            "message": f"Failed after {max_attempts} attempts: {last_error}",
            "data": {
                "url": url,
                "method": method,
                "attempts": max_attempts,
                "last_error": last_error,
                "timestamp": datetime.now().isoformat()
            }
        }


def create_skill(config: Optional[Dict] = None):
    return WebhookSkill(config)
