"""
AI混剪工厂 - 数据库模型
使用SQLAlchemy定义数据模型
"""

from sqlalchemy import Column, String, Integer, Boolean, DateTime, Text, JSON, ForeignKey, BigInteger
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()


def generate_uuid():
    return str(uuid.uuid4())


class Tenant(Base):
    """租户表"""
    __tablename__ = "tenants"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(255), nullable=False)
    slug = Column(String(100), unique=True, nullable=False)
    plan = Column(String(50), default="basic")
    status = Column(String(20), default="active")
    domain = Column(String(255))
    logo_url = Column(String(500))
    settings = Column(JSON, default={})
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    expires_at = Column(DateTime)
    
    # 关系
    users = relationship("User", back_populates="tenant")
    orders = relationship("Order", back_populates="tenant")
    tasks = relationship("Task", back_populates="tenant")
    media_assets = relationship("MediaAsset", back_populates="tenant")


class User(Base):
    """用户表"""
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    username = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(20), default="member")
    name = Column(String(100))
    avatar_url = Column(String(500))
    status = Column(String(20), default="active")
    last_login_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    tenant = relationship("Tenant", back_populates="users")
    tasks = relationship("Task", back_populates="user")


class Order(Base):
    """订单表"""
    __tablename__ = "orders"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    order_no = Column(String(100), unique=True, nullable=False)
    amount = Column(Integer, nullable=False)
    status = Column(String(20), default="pending")
    payment_method = Column(String(50))
    paid_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关系
    tenant = relationship("Tenant", back_populates="orders")


class Plan(Base):
    """套餐表"""
    __tablename__ = "plans"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(100), nullable=False)
    plan_type = Column(String(50), nullable=False)  # basic/pro/enterprise
    price = Column(Integer, nullable=False)
    hot_trends_limit = Column(Integer, default=0)  # -1表示不限
    scripts_limit = Column(Integer, default=0)
    videos_limit = Column(Integer, default=0)
    storage_gb = Column(Integer, default=10)
    features = Column(JSON, default={})
    status = Column(String(20), default="active")
    created_at = Column(DateTime, default=datetime.utcnow)


class Task(Base):
    """任务表"""
    __tablename__ = "tasks"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    user_id = Column(String(36), ForeignKey("users.id"))
    task_no = Column(String(100), unique=True, nullable=False)
    task_type = Column(String(50), nullable=False)  # trend/script/video/publish
    status = Column(String(20), default="pending")  # pending/running/completed/failed
    progress = Column(Integer, default=0)
    input_params = Column(JSON, default={})
    result = Column(JSON, default={})
    error_message = Column(Text)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 关系
    tenant = relationship("Tenant", back_populates="tasks")
    user = relationship("User", back_populates="tasks")
    steps = relationship("TaskStep", back_populates="task")


class TaskStep(Base):
    """任务步骤表"""
    __tablename__ = "task_steps"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    task_id = Column(String(36), ForeignKey("tasks.id"))
    step_name = Column(String(100), nullable=False)
    agent = Column(String(100))
    skill = Column(String(100))
    status = Column(String(20), default="pending")
    input_data = Column(JSON, default={})
    output_data = Column(JSON, default={})
    error_message = Column(Text)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关系
    task = relationship("Task", back_populates="steps")


class TrendItem(Base):
    """热点数据表"""
    __tablename__ = "trend_items"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    platform = Column(String(50), nullable=False)  # douyin/xhs/bilibili/weibo
    title = Column(String(500))
    hot_value = Column(BigInteger, default=0)
    category = Column(String(100))
    tags = Column(JSON, default=[])
    url = Column(String(500))
    raw_data = Column(JSON, default={})
    created_at = Column(DateTime, default=datetime.utcnow)


class Script(Base):
    """脚本表"""
    __tablename__ = "scripts"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    user_id = Column(String(36), ForeignKey("users.id"))
    topic = Column(String(500))
    style = Column(String(50))
    duration = Column(Integer)
    oral_script = Column(JSON, default={})  # 口播脚本
    titles = Column(JSON, default=[])  # 标题列表
    tags = Column(JSON, default=[])
    status = Column(String(20), default="draft")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class MediaAsset(Base):
    """素材表"""
    __tablename__ = "media_assets"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    user_id = Column(String(36), ForeignKey("users.id"))
    file_name = Column(String(255), nullable=False)
    file_type = Column(String(50), nullable=False)  # video/image/audio
    file_size = Column(BigInteger)
    file_url = Column(String(500), nullable=False)
    thumbnail_url = Column(String(500))
    duration = Column(Integer)  # 视频/音频时长(秒)
    width = Column(Integer)
    height = Column(Integer)
    tags = Column(JSON, default=[])
    category = Column(String(100))
    ai_tags = Column(JSON, default={})  # AI识别的标签
    metadata = Column(JSON, default={})
    status = Column(String(20), default="active")
    usage_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # 关系
    tenant = relationship("Tenant", back_populates="media_assets")


class Video(Base):
    """视频表"""
    __tablename__ = "videos"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    user_id = Column(String(36), ForeignKey("users.id"))
    script_id = Column(String(36), ForeignKey("scripts.id"))
    task_id = Column(String(36), ForeignKey("tasks.id"))
    title = Column(String(255))
    description = Column(Text)
    file_url = Column(String(500))
    thumbnail_url = Column(String(500))
    file_size = Column(BigInteger)
    duration = Column(Integer)
    resolution = Column(String(20))
    format = Column(String(20))
    subtitle_url = Column(String(500))
    status = Column(String(20), default="processing")
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)


class UsageRecord(Base):
    """使用量记录表"""
    __tablename__ = "usage_records"
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    tenant_id = Column(String(36), ForeignKey("tenants.id"))
    user_id = Column(String(36), ForeignKey("users.id"))
    usage_type = Column(String(50), nullable=False)  # hot_trend/script/video/storage
    quantity = Column(Integer, default=1)
    task_id = Column(String(36))
    description = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
