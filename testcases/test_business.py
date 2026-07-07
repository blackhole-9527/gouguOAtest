"""
业务模块 — 接口测试（客户、合同、项目、任务）
"""
import allure
import pytest
from utils.assertions import Assertions as A


@allure.feature("客户管理")
class TestCustomer:

    @allure.title("获取客户列表")
    def test_customer_list(self, customer_api):
        resp = customer_api.datalist(page=1, limit=20)
        body = customer_api.parse_response(resp)
        A.assert_code(body)
        A.assert_count_positive(body)
        A.assert_field_exists(body, "name")
        A.assert_field_exists(body, "contact_name")
        A.assert_field_exists(body, "grade")
        allure.attach(f"共 {body.get('count')} 个客户", "统计", allure.attachment_type.TEXT)

    @allure.title("客户列表分页验证")
    @pytest.mark.parametrize("page,limit", [(1, 10), (1, 20)])
    def test_customer_pagination(self, customer_api, page, limit):
        resp = customer_api.datalist(page=page, limit=limit)
        body = customer_api.parse_response(resp)
        A.assert_code(body)
        assert len(body.get("data", [])) <= limit


@allure.feature("合同管理")
class TestContract:

    @allure.title("获取合同列表")
    def test_contract_list(self, contract_api):
        resp = contract_api.datalist(page=1, limit=20)
        body = contract_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "name")
        A.assert_field_exists(body, "cost")
        A.assert_field_exists(body, "status_name")
        allure.attach(f"共 {body.get('count')} 个合同", "统计", allure.attachment_type.TEXT)

    @allure.title("合同数据完整性")
    def test_contract_fields(self, contract_api):
        """验证合同关键字段"""
        resp = contract_api.datalist(page=1, limit=5)
        body = contract_api.parse_response(resp)
        A.assert_code(body)
        for field in ["code", "customer", "sign_name", "check_status", "types_name"]:
            A.assert_field_exists(body, field)


@allure.feature("项目管理")
class TestProject:

    @allure.title("获取项目列表")
    def test_project_list(self, project_api):
        resp = project_api.datalist(page=1, limit=20)
        body = project_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "name")
        A.assert_field_exists(body, "status_name")
        allure.attach(f"共 {body.get('count')} 个项目", "统计", allure.attachment_type.TEXT)

    @allure.title("项目包含任务统计信息")
    def test_project_has_task_stats(self, project_api):
        """验证项目返回中有任务统计字段"""
        resp = project_api.datalist(page=1, limit=20)
        body = project_api.parse_response(resp)
        A.assert_code(body)
        # 只要有数据就检查
        if body.get("count", 0) > 0:
            A.assert_field_exists(body, "tasks_total")
            A.assert_field_exists(body, "tasks_finish")


@allure.feature("任务管理")
class TestTask:

    @allure.title("获取任务列表")
    def test_task_list(self, task_api):
        resp = task_api.datalist(page=1, limit=20)
        body = task_api.parse_response(resp)
        A.assert_code(body)
        allure.attach(f"共 {body.get('count')} 个任务", "统计", allure.attachment_type.TEXT)
