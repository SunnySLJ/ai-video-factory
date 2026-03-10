"""
任务调度器
负责协调各个Agent和Skill的执行
"""

from typing import Dict, List, Optional, Any, Callable
from datetime import datetime
from enum import Enum
import asyncio
import uuid
import json


class TaskStatus(Enum):
    """任务状态"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class TaskScheduler:
    """任务调度器"""
    
    def __init__(self):
        self.tasks: Dict[str, Dict] = {}
        self.handlers: Dict[str, Callable] = {}
    
    def register_handler(self, task_type: str, handler: Callable):
        """注册任务处理器"""
        self.handlers[task_type] = handler
    
    async def create_task(self, task_type: str, params: Dict) -> str:
        """创建任务"""
        task_id = str(uuid.uuid4())
        
        task = {
            "id": task_id,
            "type": task_type,
            "params": params,
            "status": TaskStatus.PENDING,
            "result": None,
            "error": None,
            "progress": 0,
            "steps": [],
            "created_at": datetime.now().isoformat(),
            "started_at": None,
            "completed_at": None
        }
        
        self.tasks[task_id] = task
        return task_id
    
    async def run_task(self, task_id: str) -> Dict:
        """运行任务"""
        task = self.tasks.get(task_id)
        if not task:
            return {"ok": False, "error": f"Task not found: {task_id}"}
        
        task["status"] = TaskStatus.RUNNING
        task["started_at"] = datetime.now().isoformat()
        
        handler = self.handlers.get(task["type"])
        if not handler:
            task["status"] = TaskStatus.FAILED
            task["error"] = f"No handler for task type: {task['type']}"
            return {"ok": False, "error": task["error"]}
        
        try:
            # 执行任务
            result = await handler(task["params"])
            
            task["status"] = TaskStatus.COMPLETED
            task["result"] = result
            task["completed_at"] = datetime.now().isoformat()
            task["progress"] = 100
            
            return {"ok": True, "task_id": task_id, "result": result}
            
        except Exception as e:
            task["status"] = TaskStatus.FAILED
            task["error"] = str(e)
            task["completed_at"] = datetime.now().isoformat()
            
            return {"ok": False, "task_id": task_id, "error": str(e)}
    
    def get_task(self, task_id: str) -> Optional[Dict]:
        """获取任务"""
        return self.tasks.get(task_id)
    
    def list_tasks(self, status: Optional[TaskStatus] = None) -> List[Dict]:
        """列出任务"""
        if status:
            return [t for t in self.tasks.values() if t["status"] == status]
        return list(self.tasks.values())
    
    def cancel_task(self, task_id: str) -> bool:
        """取消任务"""
        task = self.tasks.get(task_id)
        if not task:
            return False
        
        if task["status"] in [TaskStatus.PENDING, TaskStatus.RUNNING]:
            task["status"] = TaskStatus.CANCELLED
            return True
        return False


class WorkflowScheduler:
    """工作流调度器"""
    
    def __init__(self):
        self.workflows: Dict[str, Dict] = {}
        self.scheduler = TaskScheduler()
        self._register_default_workflows()
    
    def _register_default_workflows(self):
        """注册默认工作流"""
        
        # 一键生成视频工作流
        self.register_workflow("one_click_video", {
            "name": "一键生成视频",
            "steps": [
                {"name": "热点发现", "agent": "trend_agent", "action": "discover"},
                {"name": "爆款分析", "agent": "viral_agent", "action": "analyze"},
                {"name": "脚本生成", "agent": "script_agent", "action": "generate"},
                {"name": "素材匹配", "agent": "media_agent", "action": "match"},
                {"name": "成片生成", "agent": "production_agent", "action": "produce"},
                {"name": "发布打包", "agent": "publish_agent", "action": "package"}
            ]
        })
        
        # 仅生成脚本工作流
        self.register_workflow("script_only", {
            "name": "仅生成脚本",
            "steps": [
                {"name": "热点发现", "agent": "trend_agent", "action": "discover"},
                {"name": "爆款分析", "agent": "viral_agent", "action": "analyze"},
                {"name": "脚本生成", "agent": "script_agent", "action": "generate"}
            ]
        })
        
        # 仅热点采集工作流
        self.register_workflow("trend_only", {
            "name": "仅采集热点",
            "steps": [
                {"name": "热点发现", "agent": "trend_agent", "action": "discover"}
            ]
        })
    
    def register_workflow(self, workflow_id: str, config: Dict):
        """注册工作流"""
        self.workflows[workflow_id] = config
    
    async def run_workflow(self, workflow_id: str, params: Dict) -> str:
        """运行工作流"""
        workflow = self.workflows.get(workflow_id)
        if not workflow:
            raise ValueError(f"Workflow not found: {workflow_id}")
        
        workflow_instance_id = str(uuid.uuid4())
        
        # 创建工作流实例
        workflow_instance = {
            "id": workflow_instance_id,
            "workflow_id": workflow_id,
            "name": workflow["name"],
            "params": params,
            "status": TaskStatus.PENDING,
            "current_step": 0,
            "steps": [],
            "result": {},
            "created_at": datetime.now().isoformat()
        }
        
        # 模拟执行步骤
        for i, step in enumerate(workflow["steps"]):
            workflow_instance["current_step"] = i + 1
            workflow_instance["status"] = TaskStatus.RUNNING
            
            # 模拟步骤执行
            await asyncio.sleep(0.1)
            
            workflow_instance["steps"].append({
                "name": step["name"],
                "agent": step["agent"],
                "status": TaskStatus.COMPLETED,
                "completed_at": datetime.now().isoformat()
            })
        
        workflow_instance["status"] = TaskStatus.COMPLETED
        workflow_instance["completed_at"] = datetime.now().isoformat()
        
        return workflow_instance
    
    def get_workflow(self, workflow_id: str) -> Optional[Dict]:
        """获取工作流"""
        return self.workflows.get(workflow_id)
    
    def list_workflows(self) -> List[Dict]:
        """列出工作流"""
        return [
            {"id": k, **v}
            for k, v in self.workflows.items()
        ]


# 全局调度器
_scheduler: Optional[WorkflowScheduler] = None


def get_scheduler() -> WorkflowScheduler:
    """获取调度器"""
    global _scheduler
    if _scheduler is None:
        _scheduler = WorkflowScheduler()
    return _scheduler
