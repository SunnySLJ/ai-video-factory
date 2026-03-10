.PHONY: help install dev test build docker-up docker-down docker-logs

help:
	@echo "AI混剪工厂 - Makefile"
	@echo ""
	@echo "可用命令:"
	@echo "  make install      - 安装依赖"
	@echo "  make dev          - 启动开发服务器"
	@echo "  make test         - 运行测试"
	@echo "  make build        - 构建项目"
	@echo "  make docker-up    - 启动Docker服务"
	@echo "  make docker-down  - 停止Docker服务"
	@echo "  make docker-logs  - 查看Docker日志"
	@echo "  make clean        - 清理缓存"

install:
	@echo "安装Python依赖..."
	cd src && pip install -r requirements.txt
	@echo "安装Node依赖..."
	cd frontend && npm install

dev:
	@echo "启动开发服务器..."
	@echo "启动API服务 (8000)..."
	cd src && python -m uvicorn api.main:app --host 0.0.0.0 --port 8080 --reload &
	@echo "启动前端 (3000)..."
	cd frontend && npm run dev

test:
	@echo "运行测试..."
	cd src && pytest tests/ -v --cov=. --cov-report=html

test-skill:
	@echo "运行Skill测试..."
	cd src && pytest tests/test_skills.py -v

test-agent:
	@echo "运行Agent测试..."
	cd src && pytest tests/test_agents.py -v

lint:
	@echo "代码检查..."
	cd src && ruff check .
	cd frontend && npm run lint

format:
	@echo "代码格式化..."
	cd src && black .
	cd frontend && npm run format

build:
	@echo "构建项目..."
	cd frontend && npm run build

docker-up:
	@echo "启动Docker服务..."
	docker-compose -f docker/docker-compose.yml up -d

docker-down:
	@echo "停止Docker服务..."
	docker-compose -f docker/docker-compose.yml down

docker-logs:
	@echo "查看Docker日志..."
	docker-compose -f docker/docker-compose.yml logs -f

docker-build:
	@echo "构建Docker镜像..."
	docker build -f docker/Dockerfile.api -t ai-video-factory/api:latest .
	docker build -f docker/Dockerfile.frontend -t ai-video-factory/frontend:latest .

db-init:
	@echo "初始化数据库..."
	cd src && python -m db.database init_db

db-migrate:
	@echo "数据库迁移..."
	cd src && alembic upgrade head

clean:
	@echo "清理缓存..."
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	cd frontend && npm run clean

# 默认目标
.DEFAULT_GOAL := help
