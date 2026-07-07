"""
OA 主模块 API（工作台、日程、笔记、会议等）
"""

from api.base_api import BaseApi


class WorkApi(BaseApi):
    """工作汇报"""
    def datalist(self, page=1, limit=20, send=1):
        return self.get("/oa/work/datalist", params={"page": page, "limit": limit, "send": send})


class ScheduleApi(BaseApi):
    """日程管理"""
    def datalist(self, page=1, limit=20):
        return self.get("/oa/schedule/datalist", params={"page": page, "limit": limit})


class NoteApi(BaseApi):
    """笔记管理"""
    def datalist(self, page=1, limit=20):
        return self.get("/oa/note/datalist", params={"page": page, "limit": limit})


class MeetingApi(BaseApi):
    """会议管理"""
    def datalist(self, page=1, limit=20):
        return self.get("/oa/meeting/datalist", params={"page": page, "limit": limit})


class NewsApi(BaseApi):
    """新闻公告"""
    def datalist(self, page=1, limit=20):
        return self.get("/oa/news/datalist", params={"page": page, "limit": limit})
