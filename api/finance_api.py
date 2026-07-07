"""
财务模块 API（报销管理）
"""

from api.base_api import BaseApi


class FinanceApi(BaseApi):
    """报销管理"""

    def expense_list(self, page=1, limit=20):
        """报销列表 GET"""
        return self.get("/finance/expense/datalist", params={"page": page, "limit": limit})

    def expense_add(self, subject_id=1, code=None, amount=100, cate_id=2,
                    remark="测试报销", expense_time=None, flow_id=7, check_uids=10):
        """
        新增报销 POST
        """
        from datetime import date
        if code is None:
            code = f"AT{date.today().strftime('%Y%m%d')}-{int(__import__('time').time()*1000)%10000}"
        if expense_time is None:
            expense_time = date.today().isoformat()

        data = {
            "subject_id": subject_id,
            "code": code,
            "expense_time": expense_time,
            "income_month": expense_time[:7],
            "amount[0]": str(amount),
            "cate_id[0]": str(cate_id),
            "remarks[0]": remark,
            "expense_id[0]": "0",
            "flow_id": str(flow_id),
            "check_uids": str(check_uids),
            "check_uames": "小黑",
            "check_copy_uids": "",
            "check_copy_unames": "",
            "file": "",
            "file_ids": "",
            "ptname": "",
            "project_id": "0",
        }
        return self.post("/finance/expense/add", data=data)

    def expense_submit(self, expense_id):
        """提交审核"""
        return self.post("/finance/expense/submit", data={"id": expense_id})

    def expense_check(self, expense_id, status=2, content="审批通过"):
        """审批通过/拒绝"""
        return self.post("/finance/expense/check", data={
            "id": expense_id,
            "check_status": status,
            "content": content,
        })

    def expense_delete(self, expense_id):
        """删除报销"""
        return self.post("/finance/expense/delete", data={"id": expense_id})
