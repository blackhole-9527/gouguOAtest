"""
登录模块 API
"""

from api.base_api import BaseApi


class LoginApi(BaseApi):
    """登录相关接口"""

    def login(self, username, password, captcha="0000"):
        """
        登录接口
        POST /home/login/login_submit
        """
        data = {
            "username": username,
            "password": password,
            "captcha": captcha,
        }
        return self.post("/home/login/login_submit", data=data)

    def get_captcha(self):
        """
        获取验证码（返回图片流）
        GET /captcha.html
        """
        return self.get("/captcha.html")

    def access_without_login(self, path="/oa/work/datalist"):
        """
        未登录访问受保护接口（用于验证鉴权）
        """
        # 清空 session Cookie 模拟未登录
        self.session.cookies.clear()
        return self.get(path)
