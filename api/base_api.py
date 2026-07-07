"""
封装 requests 基础请求方法
"""

import requests
import json
from config.config import BASE_URL, COOKIES, HEADERS


class BaseApi:
    """API 基类，封装统一的请求方法"""

    def __init__(self):
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.cookies.update(COOKIES)
        self.session.headers.update(HEADERS)

    def _request(self, method, path, params=None, data=None, json_data=None, files=None):
        """统一请求入口"""
        url = f"{self.base_url}{path}"
        resp = self.session.request(
            method=method.upper(),
            url=url,
            params=params,
            data=data,
            json=json_data,
            files=files,
            timeout=15,
        )
        # 记录请求日志（方便调试）
        print(f"\n[请求] {method.upper()} {url}")
        if params:
            print(f"[参数] {params}")
        if data:
            print(f"[数据] {data}")
        print(f"[响应] HTTP {resp.status_code} -> {resp.text[:200]}")
        return resp

    def get(self, path, params=None):
        """GET 请求"""
        return self._request("GET", path, params=params)

    def post(self, path, data=None, json_data=None, files=None):
        """POST 请求（application/x-www-form-urlencoded）"""
        return self._request("POST", path, data=data, json_data=json_data, files=files)

    def post_json(self, path, json_data):
        """POST 请求（application/json）"""
        return self._request("POST", path, json_data=json_data)

    def upload(self, path, file_path, data=None):
        """文件上传（multipart/form-data）"""
        with open(file_path, "rb") as f:
            files = {"file": f}
            return self._request("POST", path, data=data, files=files)

    @staticmethod
    def parse_response(resp):
        """统一解析响应"""
        try:
            return resp.json()
        except json.JSONDecodeError:
            return {
                "code": -1,
                "msg": f"响应不是合法 JSON: {resp.text[:200]}",
                "data": [],
                "raw": resp.text,
            }

    def assert_success(self, resp):
        """断言接口返回成功"""
        body = self.parse_response(resp)
        assert body.get("code") == 0, f"预期 code=0，实际 code={body.get('code')}，msg={body.get('msg')}"
        return body

    def assert_fail(self, resp, expected_code=1):
        """断言接口返回业务错误"""
        body = self.parse_response(resp)
        assert body.get("code") == expected_code, \
            f"预期 code={expected_code}，实际 code={body.get('code')}"
        return body

    def assert_no_permission(self, resp):
        """断言接口返回无权限"""
        body = self.parse_response(resp)
        assert body.get("code") == 405, f"预期 code=405，实际 code={body.get('code')}"
        assert "没有权限" in body.get("msg", ""), f"预期无权限提示，实际: {body.get('msg')}"
        return body
