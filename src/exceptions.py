"""
异常定义
"""


class AIVideoFactoryError(Exception):
    """基础异常"""
    def __init__(self, message: str, code: str = "ERROR"):
        self.message = message
        self.code = code
        super().__init__(self.message)


# 认证相关异常
class AuthenticationError(AIVideoFactoryError):
    """认证错误"""
    def __init__(self, message: str = "认证失败"):
        super().__init__(message, "AUTH_ERROR")


class TokenExpiredError(AIVideoFactoryError):
    """Token过期"""
    def __init__(self, message: str = "Token已过期"):
        super().__init__(message, "TOKEN_EXPIRED")


class PermissionDeniedError(AIVideoFactoryError):
    """权限不足"""
    def __init__(self, message: str = "权限不足"):
        super().__init__(message, "PERMISSION_DENIED")


# 资源相关异常
class ResourceNotFoundError(AIVideoFactoryError):
    """资源不存在"""
    def __init__(self, resource: str, resource_id: str):
        message = f"{resource}不存在: {resource_id}"
        super().__init__(message, "NOT_FOUND")


class ResourceAlreadyExistsError(AIVideoFactoryError):
    """资源已存在"""
    def __init__(self, resource: str, identifier: str):
        message = f"{resource}已存在: {identifier}"
        super().__init__(message, "ALREADY_EXISTS")


# 业务相关异常
class QuotaExceededError(AIVideoFactoryError):
    """额度不足"""
    def __init__(self, quota_type: str):
        message = f"{quota_type}额度不足，请升级套餐"
        super().__init__(message, "QUOTA_EXCEEDED")


class TaskFailedError(AIVideoFactoryError):
    """任务失败"""
    def __init__(self, task_id: str, reason: str):
        message = f"任务执行失败: {reason}"
        super().__init__(message, "TASK_FAILED")


class WorkflowError(AIVideoFactoryError):
    """工作流错误"""
    def __init__(self, workflow_id: str, step: str, reason: str):
        message = f"工作流{workflow_id}步骤{step}失败: {reason}"
        super().__init__(message, "WORKFLOW_ERROR")


# 第三方服务异常
class ExternalServiceError(AIVideoFactoryError):
    """外部服务错误"""
    def __init__(self, service: str, reason: str):
        message = f"外部服务{service}错误: {reason}"
        super().__init__(message, "EXTERNAL_SERVICE_ERROR")


class APITimeoutError(ExternalServiceError):
    """API超时"""
    def __init__(self, service: str):
        super().__init__(service, "请求超时")


# 输入验证异常
class ValidationError(AIVideoFactoryError):
    """验证错误"""
    def __init__(self, field: str, message: str):
        super().__init__(f"{field}: {message}", "VALIDATION_ERROR")


# 数据库异常
class DatabaseError(AIVideoFactoryError):
    """数据库错误"""
    def __init__(self, operation: str, reason: str):
        message = f"数据库{operation}失败: {reason}"
        super().__init__(message, "DATABASE_ERROR")
