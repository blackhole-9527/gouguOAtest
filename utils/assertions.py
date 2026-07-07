"""
自定义断言工具
"""
import json


class Assertions:
    """统一的断言工具类"""

    @staticmethod
    def assert_code(body, expected_code=0):
        """断言响应 code"""
        actual = body.get("code")
        assert actual == expected_code, \
            f"code 断言失败: 预期={expected_code}, 实际={actual}, msg={body.get('msg')}"

    @staticmethod
    def assert_msg_contains(body, keyword):
        """断言 msg 包含关键词"""
        msg = body.get("msg", "")
        assert keyword in msg, \
            f"msg 不包含关键词 '{keyword}': 实际 msg='{msg}'"

    @staticmethod
    def assert_has_data(body):
        """断言 data 非空"""
        data = body.get("data", [])
        assert data is not None, "data 为 None"
        assert len(data) > 0, f"data 为空列表, count={body.get('count')}"

    @staticmethod
    def assert_count_positive(body):
        """断言 count > 0"""
        count = body.get("count", 0)
        assert count > 0, f"count 不为正数: count={count}"

    @staticmethod
    def assert_field_exists(body, field_path):
        """
        断言 data[0] 包含指定字段
        field_path: 点分路径，如 "id" 或 "admin_name"
        """
        data = body.get("data", [])
        if not data:
            raise AssertionError("data 为空，无法检查字段")
        item = data[0]
        fields = field_path.split(".")
        current = item
        for f in fields:
            assert f in current, \
                f"字段 '{field_path}' 不存在, 可用字段: {list(item.keys())[:20]}..."
            current = current[f]

    @staticmethod
    def assert_total_row_type(body, expected_type=list):
        """断言 totalRow 的类型"""
        tr = body.get("totalRow")
        assert isinstance(tr, expected_type), \
            f"totalRow 类型错误: 预期 {expected_type.__name__}, 实际 {type(tr).__name__}"
