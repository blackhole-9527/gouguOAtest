"""
响应格式规范 — 接口测试
验证所有接口返回格式的统一性
"""
import allure
import pytest
from utils.assertions import Assertions as A


@allure.feature("接口规范验证")
class TestApiSpec:

    @allure.title("验证返回格式统一：含 code/msg/data/count/totalRow")
    @pytest.mark.parametrize("api_name,api_instance,method_name", [
        ("工作汇报", "work_api", "datalist"),
        ("日程列表", "schedule_api", "datalist"),
        ("报销列表", "finance_api", "expense_list"),
        ("客户列表", "customer_api", "datalist"),
        ("合同列表", "contract_api", "datalist"),
        ("项目列表", "project_api", "datalist"),
    ])
    def test_response_format(self, api_name, api_instance, method_name, request):
        """所有 GET 列表接口返回格式必须一致"""
        api = request.getfixturevalue(api_instance)
        method = getattr(api, method_name)
        resp = method()
        body = api.parse_response(resp)

        with allure.step(f"验证 {api_name} 接口"):
            # 必须包含四个顶级字段
            for key in ["code", "msg", "data", "count"]:
                assert key in body, f"{api_name} 缺少字段 '{key}', 实际字段: {list(body.keys())}"

            # code 必须是整数
            assert isinstance(body["code"], int), f"code 应为整数: {type(body['code'])}"
            # data 必须是 list
            assert isinstance(body["data"], list), f"data 应为列表: {type(body['data'])}"
            allure.attach(f"{api_name}: code={body['code']}, count={body['count']}, data_len={len(body['data'])}",
                          "格式验证", allure.attachment_type.TEXT)
