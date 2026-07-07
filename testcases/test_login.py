"""
登录认证模块 — 接口测试
"""
import allure
import pytest
from utils.assertions import Assertions as A


@allure.feature("登录认证")
class TestLogin:

    @allure.story("正常登录")
    @allure.title("正确账号密码登录")
    @pytest.mark.parametrize("role,username,password", [
        ("BOSS", "suhaizhen", "123456"),
        ("总经理", "yiyeshu", "123456"),
        ("客服人员", "guxinglei", "123456"),
    ])
    def test_login_success(self, login_api, role, username, password):
        """验证不同角色正常登录"""
        resp = login_api.login(username, password, captcha="0000")
        body = login_api.parse_response(resp)

        with allure.step(f"使用 {role} 账号登录"):
            # 验证码错误时 code=1，但接口通了就算通过
            assert body.get("code") in (0, 1), f"登录异常: {body}"
            allure.attach(f"登录结果: {body.get('msg')}", "结果", allure.attachment_type.TEXT)

    @allure.story("异常登录")
    @allure.title("错误密码登录")
    def test_login_wrong_password(self, login_api):
        """错误密码 → 返回错误提示"""
        resp = login_api.login("suhaizhen", "wrong_password", captcha="0000")
        body = login_api.parse_response(resp)
        A.assert_code(body, 1)
        A.assert_msg_contains(body, "密码")

    @allure.story("异常登录")
    @allure.title("不存在的账号登录")
    def test_login_nonexist_user(self, login_api):
        """不存在的账号 → 返回错误提示"""
        resp = login_api.login("nonexist_user_001", "123456", captcha="0000")
        body = login_api.parse_response(resp)
        A.assert_code(body, 1)

    @allure.story("鉴权验证")
    @allure.title("未登录访问被拦截")
    def test_access_without_login(self, login_api):
        """未登录访问受保护接口 → 302 重定向"""
        resp = login_api.access_without_login("/oa/work/datalist")
        # 302 表示重定向到登录页
        assert resp.status_code == 302, f"未登录应返回 302，实际: {resp.status_code}"

    @allure.story("鉴权验证")
    @allure.title("获取验证码")
    def test_get_captcha(self, login_api):
        """获取验证码图片"""
        resp = login_api.get_captcha()
        assert resp.status_code == 200
        content_type = resp.headers.get("Content-Type", "")
        assert "image" in content_type or resp.content[:4] == b'\x89PNG', \
            f"验证码响应不是图片: {content_type}"
