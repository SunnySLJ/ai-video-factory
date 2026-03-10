#!/usr/bin/env python3
"""
AI混剪工厂 - 简易API服务器
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from datetime import datetime
import uuid

PORT = 8888

# 模拟数据
trends = [
    {"id": "1", "platform": "抖音", "title": "ChatGPT使用技巧", "hot_value": 985000},
    {"id": "2", "platform": "小红书", "title": "AI绘画教程", "hot_value": 856000},
    {"id": "3", "platform": "B站", "title": "AI工具合集", "hot_value": 720000},
]

scripts = []

class APIHandler(BaseHTTPRequestHandler):
    
    def _send_json(self, data, status=200):
        self.send_response(status)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())
    
    def do_GET(self):
        if self.path == '/':
            self._send_json({"name": "AI混剪工厂 API", "version": "1.0.0"})
        elif self.path == '/api/health':
            self._send_json({"status": "healthy", "timestamp": datetime.now().isoformat()})
        elif self.path == '/api/trends':
            self._send_json({"success": True, "data": {"trends": trends, "total": len(trends)}})
        elif self.path == '/api/plans':
            self._send_json({
                "success": True,
                "data": {
                    "plans": [
                        {"id": "basic", "name": "基础版", "price": 199},
                        {"id": "pro", "name": "专业版", "price": 499},
                        {"id": "enterprise", "name": "企业版", "price": 999}
                    ]
                }
            })
        elif self.path == '/api/usage':
            self._send_json({
                "success": True,
                "data": {
                    "hot_trends": {"used": 50, "total": 200},
                    "scripts": {"used": 80, "total": 300},
                    "videos": {"used": 10, "total": 50}
                }
            })
        else:
            self._send_json({"error": "Not Found"}, 404)
    
    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode() if content_length > 0 else '{}'
        
        try:
            data = json.loads(body)
        except:
            data = {}
        
        if self.path == '/api/auth/login':
            self._send_json({
                "success": True,
                "data": {
                    "token": f"token_{uuid.uuid4().hex[:16]}",
                    "user": {"id": "user_001", "username": "admin"}
                }
            })
        elif self.path == '/api/trends/discover':
            self._send_json({
                "success": True,
                "data": {"trends": trends, "total": len(trends)}
            })
        elif self.path == '/api/scripts/generate':
            topic = data.get('topic', '未指定')
            script = {
                "script_id": str(uuid.uuid4()),
                "topic": topic,
                "oral_script": {
                    "hook": f"你知道{topic}吗？",
                    "content": f"今天来聊聊{topic}...",
                    "ending": "喜欢点个赞！"
                },
                "titles": [f"必看！{topic}技巧", f"{topic}攻略"]
            }
            self._send_json({"success": True, "data": script})
        elif self.path == '/api/videos/generate':
            self._send_json({
                "success": True,
                "data": {
                    "task_id": str(uuid.uuid4()),
                    "status": "processing",
                    "progress": 0
                }
            })
        else:
            self._send_json({"error": "Not Found"}, 404)
    
    def log_message(self, format, *args):
        print(f"[{datetime.now().strftime('%H:%M:%S')}] {args[0]}")

def run_server():
    server = HTTPServer(('0.0.0.0', PORT), APIHandler)
    print(f"🚀 AI混剪工厂 API 服务已启动: http://localhost:{PORT}")
    print(f"📚 API文档: http://localhost:{PORT}/docs (简化版)")
    print(f"\n可用接口:")
    print(f"  GET  /              - API信息")
    print(f"  GET  /api/health    - 健康检查")
    print(f"  GET  /api/trends    - 热点列表")
    print(f"  POST /api/auth/login - 登录")
    print(f"  POST /api/trends/discover - 发现热点")
    print(f"  POST /api/scripts/generate - 生成脚本")
    print(f"\n按 Ctrl+C 停止服务\n")
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n👋 服务已停止")
        server.shutdown()

if __name__ == '__main__':
    run_server()
