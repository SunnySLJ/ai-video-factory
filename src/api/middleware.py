"""
API中间件
"""

from fastapi import Request, Response
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from datetime import datetime
import time
import uuid


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    """请求日志中间件"""
    
    async def dispatch(self, request: Request, call_next):
        request_id = str(uuid.uuid4())
        start_time = time.time()
        
        # 添加request_id到state
        request.state.request_id = request_id
        
        # 记录请求
        print(f"[{request_id}] {request.method} {request.url.path}")
        
        # 处理请求
        try:
            response = await call_next(request)
            
            # 记录响应
            process_time = time.time() - start_time
            print(
                f"[{request_id}] "
                f"status={response.status_code} "
                f"time={process_time:.3f}s"
            )
            
            # 添加响应头
            response.headers["X-Request-ID"] = request_id
            response.headers["X-Process-Time"] = str(process_time)
            
            return response
            
        except Exception as e:
            process_time = time.time() - start_time
            print(f"[{request_id}] error={str(e)} time={process_time:.3f}s")
            raise


class ErrorHandlingMiddleware(BaseHTTPMiddleware):
    """错误处理中间件"""
    
    async def dispatch(self, request: Request, call_next):
        try:
            return await call_next(request)
        except Exception as e:
            return JSONResponse(
                status_code=500,
                content={
                    "success": False,
                    "message": str(e),
                    "code": "INTERNAL_ERROR",
                    "timestamp": datetime.now().isoformat()
                }
            )


class RateLimitMiddleware(BaseHTTPMiddleware):
    """速率限制中间件（简化版）"""
    
    def __init__(self, app, max_requests: int = 100, window: int = 60):
        super().__init__(app)
        self.max_requests = max_requests
        self.window = window
        self.requests = {}
    
    async def dispatch(self, request: Request, call_next):
        # 简化实现：不做实际限流
        return await call_next(request)


class CORSMiddleware:
    """CORS中间件（使用FastAPI内置）"""
    pass
