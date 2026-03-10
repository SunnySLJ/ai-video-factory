"""
工具函数
"""

from typing import Any, Dict, List, Optional
from datetime import datetime, timedelta
import hashlib
import secrets
import re


def generate_id(prefix: str = "") -> str:
    """生成唯一ID"""
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    random_part = secrets.token_hex(4)
    return f"{prefix}{timestamp}{random_part}" if prefix else f"{timestamp}{random_part}"


def hash_password(password: str) -> str:
    """密码哈希"""
    return hashlib.sha256(password.encode()).hexdigest()


def verify_password(password: str, hashed: str) -> bool:
    """验证密码"""
    return hash_password(password) == hashed


def sanitize_filename(filename: str) -> str:
    """清理文件名"""
    # 移除非法字符
    filename = re.sub(r'[<>:"/\\|?*]', '', filename)
    # 限制长度
    return filename[:255]


def format_file_size(size_bytes: int) -> str:
    """格式化文件大小"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} PB"


def format_duration(seconds: int) -> str:
    """格式化时长"""
    if seconds < 60:
        return f"{seconds}秒"
    elif seconds < 3600:
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes}分{secs}秒"
    else:
        hours = seconds // 3600
        minutes = (seconds % 3600) // 60
        return f"{hours}小时{minutes}分"


def parse_duration(duration_str: str) -> int:
    """解析时长字符串"""
    # 支持格式: 60, 1:30, 2:00:00
    parts = duration_str.split(":")
    
    if len(parts) == 1:
        return int(parts[0])
    elif len(parts) == 2:
        return int(parts[0]) * 60 + int(parts[1])
    elif len(parts) == 3:
        return int(parts[0]) * 3600 + int(parts[1]) * 60 + int(parts[2])
    
    return 0


def truncate_text(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """截断文本"""
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def parse_tags(tags_str: str) -> List[str]:
    """解析标签字符串"""
    # 支持格式: tag1,tag2,tag3 或 tag1 tag2 tag3
    tags = re.split(r'[,，\s]+', tags_str)
    return [t.strip() for t in tags if t.strip()]


def merge_dicts(*dicts: Dict) -> Dict:
    """合并字典"""
    result = {}
    for d in dicts:
        if d:
            result.update(d)
    return result


def safe_get(data: Dict, key: str, default: Any = None) -> Any:
    """安全获取字典值"""
    return data.get(key, default)


def is_valid_email(email: str) -> bool:
    """验证邮箱格式"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None


def is_valid_url(url: str) -> bool:
    """验证URL格式"""
    pattern = r'^https?://[^\s/$.?#].[^\s]*$'
    return re.match(pattern, url) is not None


class DateTimeUtils:
    """日期时间工具类"""
    
    @staticmethod
    def now() -> datetime:
        return datetime.now()
    
    @staticmethod
    def today() -> datetime:
        return datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    
    @staticmethod
    def yesterday() -> datetime:
        return DateTimeUtils.today() - timedelta(days=1)
    
    @staticmethod
    def tomorrow() -> datetime:
        return DateTimeUtils.today() + timedelta(days=1)
    
    @staticmethod
    def format(dt: datetime, fmt: str = "%Y-%m-%d %H:%M:%S") -> str:
        return dt.strftime(fmt)
    
    @staticmethod
    def parse(date_str: str, fmt: str = "%Y-%m-%d %H:%M:%S") -> datetime:
        return datetime.strptime(date_str, fmt)
    
    @staticmethod
    def timestamp() -> int:
        return int(DateTimeUtils.now().timestamp())
    
    @staticmethod
    def from_timestamp(ts: int) -> datetime:
        return datetime.fromtimestamp(ts)


class ListUtils:
    """列表工具类"""
    
    @staticmethod
    def chunk(lst: List, chunk_size: int) -> List[List]:
        return [lst[i:i+chunk_size] for i in range(0, len(lst), chunk_size)]
    
    @staticmethod
    def flatten(lst: List[List]) -> List:
        return [item for sublist in lst for item in sublist]
    
    @staticmethod
    def unique(lst: List) -> List:
        seen = set()
        result = []
        for item in lst:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
