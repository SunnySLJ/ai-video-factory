"""
常量定义
"""

from enum import Enum


# ====================
# 任务相关常量
# ====================

class TaskType(str, Enum):
    """任务类型"""
    TREND = "trend"           # 热点采集
    VIRAL = "viral"           # 爆款分析
    SCRIPT = "script"         # 脚本生成
    VIDEO = "video"           # 视频生成
    PUBLISH = "publish"       # 发布打包
    MEDIA = "media"           # 素材处理


class TaskStatus(str, Enum):
    """任务状态"""
    PENDING = "pending"        # 等待中
    RUNNING = "running"        # 执行中
    COMPLETED = "completed"    # 已完成
    FAILED = "failed"          # 失败
    CANCELLED = "cancelled"   # 已取消


class TaskPriority(str, Enum):
    """任务优先级"""
    LOW = "low"               # 低
    NORMAL = "normal"         # 普通
    HIGH = "high"             # 高
    URGENT = "urgent"         # 紧急


# ====================
# 平台相关常量
# ====================

class Platform(str, Enum):
    """支持的内容平台"""
    DOUYIN = "douyin"          # 抖音
    KUAISHOU = "kuaishou"      # 快手
    XIAOHONGSHU = "xhs"       # 小红书
    BILIBILI = "bilibili"      # B站
    WEIBO = "weibo"            # 微博
    TODOUT = "toutiao"         # 今日头条


class VideoPlatform(str, Enum):
    """视频发布平台"""
    DOUYIN = "douyin"
    KUAISHOU = "kuaishou"
    XIAOHONGSHU = "xhs"
    BILIBILI = "bilibili"
    WEIBO = "weibo"
    YOUTUBE = "youtube"
    TWITTER = "twitter"


# ====================
# 套餐相关常量
# ====================

class PlanType(str, Enum):
    """套餐类型"""
    BASIC = "basic"           # 基础版
    PRO = "pro"               # 专业版
    ENTERPRISE = "enterprise"  # 企业版


class BillingPeriod(str, Enum):
    """计费周期"""
    MONTHLY = "monthly"       # 月付
    YEARLY = "yearly"         # 年付


# ====================
# 素材相关常量
# ====================

class MediaType(str, Enum):
    """素材类型"""
    VIDEO = "video"           # 视频
    IMAGE = "image"           # 图片
    AUDIO = "audio"           # 音频


class MediaStatus(str, Enum):
    """素材状态"""
    UPLOADING = "uploading"   # 上传中
    PROCESSING = "processing" # 处理中
    READY = "ready"           # 就绪
    FAILED = "failed"         # 失败
    DELETED = "deleted"       # 已删除


# ====================
# 脚本相关常量
# ====================

class ScriptStyle(str, Enum):
    """脚本风格"""
    ORAL = "口播"              # 口播
    DRY = "干货"               # 干货教程
    PLOT = "剧情"             # 剧情反转
    PRODUCT = "种草"           # 好物种草
    NEWS = "资讯"             # 资讯类


class ScriptStatus(str, Enum):
    """脚本状态"""
    DRAFT = "draft"           # 草稿
    GENERATED = "generated"   # 已生成
    EDITED = "edited"         # 已编辑
    APPROVED = "approved"     # 已审核
    USED = "used"             # 已使用


# ====================
# 用户相关常量
# ====================

class UserRole(str, Enum):
    """用户角色"""
    ADMIN = "admin"           # 超级管理员
    OWNER = "owner"           # 租户管理员
    MANAGER = "manager"       # 经理
    OPERATOR = "operator"      # 运营
    MEMBER = "member"          # 成员
    VIEWER = "viewer"         # 查看者


class UserStatus(str, Enum):
    """用户状态"""
    ACTIVE = "active"         # 活跃
    INACTIVE = "inactive"     # 未激活
    BANNED = "banned"         # 禁用


# ====================
# 订单相关常量
# ====================

class OrderStatus(str, Enum):
    """订单状态"""
    PENDING = "pending"       # 待支付
    PAID = "paid"             # 已支付
    PROCESSING = "processing"  # 处理中
    COMPLETED = "completed"   # 已完成
    CANCELLED = "cancelled"   # 已取消
    REFUNDED = "refunded"     # 已退款


class PaymentMethod(str, Enum):
    """支付方式"""
    WECHAT = "wechat"         # 微信
    ALIPAY = "alipay"         # 支付宝
    CARD = "card"             # 银行卡
    STRIPE = "stripe"          # Stripe


# ====================
# 通知相关常量
# ====================

class NotificationType(str, Enum):
    """通知类型"""
    TASK_COMPLETE = "task_complete"     # 任务完成
    QUOTA_ALERT = "quota_alert"         # 额度提醒
    PAYMENT_SUCCESS = "payment_success" # 支付成功
    SYSTEM = "system"                    # 系统通知


# ====================
# 配置相关常量
# ====================

DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

DEFAULT_TASK_TIMEOUT = 600     # 10分钟
MAX_TASK_TIMEOUT = 3600        # 1小时

MAX_FILE_SIZE = 500 * 1024 * 1024  # 500MB

SUPPORTED_VIDEO_FORMATS = ["mp4", "mov", "avi", "mkv", "webm"]
SUPPORTED_IMAGE_FORMATS = ["jpg", "jpeg", "png", "gif", "webp"]
SUPPORTED_AUDIO_FORMATS = ["mp3", "wav", "aac", "m4a", "flac"]
