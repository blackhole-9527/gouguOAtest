"""
测试数据
"""
import time


def generate_code(prefix="AT"):
    """生成唯一编号"""
    return f"{prefix}{time.strftime('%Y%m%d')}-{int(time.time()*1000)%10000}"


# 报销分类
EXPENSE_CATEGORIES = {
    "办公用品": 2,
    "交通费": 3,
    "餐饮费": 4,
}

# 审批状态映射
CHECK_STATUS = {
    "待提交": 0,
    "审批中": 1,
    "已通过": 2,
    "已拒绝": 3,
    "已撤回": 4,
}
