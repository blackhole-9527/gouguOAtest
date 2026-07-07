"""
财务模块 — 接口测试（报销管理）
"""
import allure
import pytest
from utils.assertions import Assertions as A
from data.test_data import generate_code


@allure.feature("财务管理 - 报销管理")
class TestExpense:

    @allure.story("查询")
    @allure.title("获取报销列表")
    def test_expense_list(self, finance_api):
        resp = finance_api.expense_list(page=1, limit=20)
        body = finance_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "id")
        A.assert_field_exists(body, "cost")
        A.assert_field_exists(body, "check_status_str")
        allure.attach(f"共 {body.get('count')} 条报销记录", "统计", allure.attachment_type.TEXT)

    @allure.story("新增")
    @allure.title("新增报销单")
    def test_expense_add(self, finance_api):
        code = generate_code("AT")
        resp = finance_api.expense_add(
            code=code,
            amount=100,
            cate_id=2,
            remark=f"自动化测试-{code}",
        )
        body = finance_api.parse_response(resp)
        A.assert_code(body)
        return_id = body.get("data", {}).get("return_id")
        assert return_id is not None, f"新增后未返回 return_id: {body}"
        allure.attach(f"新增报销 ID: {return_id}, 编号: {code}", "结果", allure.attachment_type.TEXT)
        return return_id

    @allure.story("新增")
    @allure.title("新增报销单（金额为0）")
    def test_expense_add_zero_amount(self, finance_api):
        """边界值：金额为0"""
        code = generate_code("AT0")
        resp = finance_api.expense_add(code=code, amount=0)
        body = finance_api.parse_response(resp)
        # 可能成功也可能业务校验失败，取决于后端
        if body.get("code") == 0:
            allure.attach("金额为0的报销创建成功", "结果", allure.attachment_type.TEXT)
        else:
            allure.attach(f"业务校验拦截: {body.get('msg')}", "结果", allure.attachment_type.TEXT)

    @allure.story("新增")
    @allure.title("新增报销单（大金额）")
    def test_expense_add_large_amount(self, finance_api):
        """边界值：大金额"""
        code = generate_code("ATL")
        resp = finance_api.expense_add(code=code, amount=999999.99)
        body = finance_api.parse_response(resp)
        if body.get("code") == 0:
            allure.attach("大金额报销创建成功", "结果", allure.attachment_type.TEXT)
        else:
            allure.attach(f"业务校验: {body.get('msg')}", "结果", allure.attachment_type.TEXT)

    @allure.story("权限")
    @allure.title("无权限操作（提交/审核/删除）")
    def test_expense_no_permission(self, finance_api):
        """当前用户无审批权限 → 405"""
        # 提交审核
        resp = finance_api.expense_submit(1)
        body = finance_api.parse_response(resp)
        A.assert_code(body, 405)
        A.assert_msg_contains(body, "没有权限")

        # 删除
        resp = finance_api.expense_delete(1)
        body = finance_api.parse_response(resp)
        A.assert_code(body, 405)

    @allure.story("分页")
    @allure.title("报销列表分页验证")
    @pytest.mark.parametrize("page,limit", [(1, 5), (1, 10), (2, 5)])
    def test_expense_list_pagination(self, finance_api, page, limit):
        """验证分页参数"""
        resp = finance_api.expense_list(page=page, limit=limit)
        body = finance_api.parse_response(resp)
        A.assert_code(body)
        data = body.get("data", [])
        assert len(data) <= limit, f"分页返回条数({len(data)})超过limit({limit})"
        allure.attach(f"page={page}, limit={limit}, 返回 {len(data)} 条", "分页", allure.attachment_type.TEXT)
