"""
pytest 全局 conftest — 提供 fixtures 给所有测试用例
"""
import pytest
from api.login_api import LoginApi
from api.oa_api import WorkApi, ScheduleApi, NoteApi, MeetingApi, NewsApi
from api.finance_api import FinanceApi
from api.business_api import CustomerApi, ContractApi, ProjectApi, TaskApi


@pytest.fixture(scope="session")
def base_url():
    """基础 URL"""
    from config.config import BASE_URL
    return BASE_URL


# ========== API 实例 fixtures ==========

@pytest.fixture(scope="session")
def login_api():
    return LoginApi()


@pytest.fixture(scope="session")
def work_api():
    return WorkApi()


@pytest.fixture(scope="session")
def schedule_api():
    return ScheduleApi()


@pytest.fixture(scope="session")
def note_api():
    return NoteApi()


@pytest.fixture(scope="session")
def meeting_api():
    return MeetingApi()


@pytest.fixture(scope="session")
def news_api():
    return NewsApi()


@pytest.fixture(scope="session")
def finance_api():
    return FinanceApi()


@pytest.fixture(scope="session")
def customer_api():
    return CustomerApi()


@pytest.fixture(scope="session")
def contract_api():
    return ContractApi()


@pytest.fixture(scope="session")
def project_api():
    return ProjectApi()


@pytest.fixture(scope="session")
def task_api():
    return TaskApi()
