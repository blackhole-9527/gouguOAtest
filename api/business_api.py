"""
业务模块 API（客户、合同、项目）
"""

from api.base_api import BaseApi


class CustomerApi(BaseApi):
    """客户管理"""
    def datalist(self, page=1, limit=20):
        return self.get("/customer/Customer/datalist", params={"page": page, "limit": limit})


class ContractApi(BaseApi):
    """合同管理"""
    def datalist(self, page=1, limit=20):
        return self.get("/contract/Contract/datalist", params={"page": page, "limit": limit})


class ProjectApi(BaseApi):
    """项目管理"""
    def datalist(self, page=1, limit=20):
        return self.get("/project/index/datalist", params={"page": page, "limit": limit})


class TaskApi(BaseApi):
    """任务管理"""
    def datalist(self, page=1, limit=20, project_id=None):
        params = {"page": page, "limit": limit}
        if project_id:
            params["project_id"] = project_id
        return self.get("/project/Task/datalist", params=params)
