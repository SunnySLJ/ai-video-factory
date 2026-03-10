"""
日志配置
"""

import logging
import sys
from datetime import datetime
from pathlib import Path


def setup_logging(
    level: str = "INFO",
    log_file: str = None,
    format_string: str = None
):
    """配置日志"""
    
    if format_string is None:
        format_string = (
            "%(asctime)s - %(name)s - %(levelname)s - "
            "%(filename)s:%(lineno)d - %(message)s"
        )
    
    # 创建formatter
    formatter = logging.Formatter(format_string)
    
    # 配置根logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, level.upper()))
    
    # 清除现有handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # File handler
    if log_file:
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file, encoding="utf-8")
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)
    
    return root_logger


def get_logger(name: str) -> logging.Logger:
    """获取logger"""
    return logging.getLogger(name)


# 默认日志配置
LOG_LEVEL = "INFO"
LOG_FILE = "/var/log/ai-video-factory/app.log"

# 初始化日志
logger = setup_logging(level=LOG_LEVEL, log_file=LOG_FILE)

# 常用logger
app_logger = get_logger("ai_video_factory")
api_logger = get_logger("api")
skill_logger = get_logger("skill")
agent_logger = get_logger("agent")
task_logger = get_logger("task")
