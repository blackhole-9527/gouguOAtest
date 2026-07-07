"""
OA 主模块 — 接口测试（工作汇报、日程、笔记、会议、新闻公告）
"""
import allure
import pytest
from utils.assertions import Assertions as A


@allure.feature("OA 主模块 - 工作汇报")
class TestWork:

    @allure.title("获取工作汇报列表")
    def test_work_datalist(self, work_api):
        resp = work_api.datalist(page=1, limit=20, send=1)
        body = work_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "id")
        A.assert_field_exists(body, "works")
        A.assert_field_exists(body, "to_names")
        allure.attach(f"共 {body.get('count')} 条记录", "统计", allure.attachment_type.TEXT)


@allure.feature("OA 主模块 - 日程管理")
class TestSchedule:

    @allure.title("获取日程列表")
    def test_schedule_datalist(self, schedule_api):
        resp = schedule_api.datalist(page=1, limit=20)
        body = schedule_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "title")
        A.assert_field_exists(body, "start_time")
        allure.attach(f"共 {body.get('count')} 条日程", "统计", allure.attachment_type.TEXT)


@allure.feature("OA 主模块 - 笔记管理")
class TestNote:

    @allure.title("获取笔记列表")
    def test_note_datalist(self, note_api):
        resp = note_api.datalist(page=1, limit=20)
        body = note_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "title")
        allure.attach(f"共 {body.get('count')} 条笔记", "统计", allure.attachment_type.TEXT)


@allure.feature("OA 主模块 - 会议管理")
class TestMeeting:

    @allure.title("获取会议列表")
    def test_meeting_datalist(self, meeting_api):
        resp = meeting_api.datalist(page=1, limit=20)
        body = meeting_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "title")
        allure.attach(f"共 {body.get('count')} 条会议", "统计", allure.attachment_type.TEXT)


@allure.feature("OA 主模块 - 新闻公告")
class TestNews:

    @allure.title("获取新闻公告列表")
    def test_news_datalist(self, news_api):
        resp = news_api.datalist(page=1, limit=20)
        body = news_api.parse_response(resp)
        A.assert_code(body)
        A.assert_field_exists(body, "title")
        allure.attach(f"共 {body.get('count')} 条公告", "统计", allure.attachment_type.TEXT)
