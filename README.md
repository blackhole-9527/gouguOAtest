# 勾股OA - 接口自动化测试项目

基于 **Python + Pytest + Requests + Allure** 构建的接口自动化测试框架。

## 项目结构

```
gougu_oa_api_test/
├── config/              # 配置文件
│   └── config.py        # 环境配置、Cookie、账号
├── api/                 # API 封装层
│   ├── base_api.py      # 基础请求封装
│   ├── login_api.py     # 登录认证
│   ├── oa_api.py        # OA 主模块（工作/日程/笔记/会议/公告）
│   ├── finance_api.py   # 财务模块（报销）
│   └── business_api.py  # 业务模块（客户/合同/项目/任务）
├── testcases/           # 测试用例
│   ├── test_login.py    # 登录认证测试
│   ├── test_oa.py       # OA 主模块测试
│   ├── test_finance.py  # 财务模块测试
│   ├── test_business.py # 业务模块测试
│   └── test_api_spec.py # 接口规范验证
├── data/                # 测试数据
│   └── test_data.py     # 数据生成工具
├── utils/               # 工具类
│   └── assertions.py    # 统一断言
├── reports/             # 测试报告输出目录
├── conftest.py          # pytest fixtures
├── pytest.ini           # pytest 配置
└── requirements.txt     # 依赖清单
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 配置 Cookie

打开 `config/config.py`，修改 `PHPSESSID`：

```python
# 从浏览器 F12 → Application → Cookies → 复制 PHPSESSID
PHPSESSID = os.getenv("OA_PHPSESSID", "你的PHPSESSID值")
```

或者通过环境变量设置：

```bash
set OA_PHPSESSID=你的PHPSESSID值
```

### 3. 运行测试

```bash
# 运行所有测试
pytest

# 运行指定模块
pytest testcases/test_finance.py

# 运行指定标签
pytest -m "login"

# 生成 Allure 报告
pytest --alluredir=reports/allure-results
allure serve reports/allure-results
```

### 4. 查看报告

```bash
# 生成并打开 Allure 报告
allure serve reports/allure-results
```

## 测试覆盖

| 模块 | 测试内容 | 用例数 |
|------|---------|--------|
| 登录认证 | 正常/异常登录、验证码、未登录鉴权 | 5 |
| 工作汇报 | 列表查询、字段验证 | 1 |
| 日程管理 | 列表查询、数据完整性 | 1 |
| 笔记管理 | 列表查询 | 1 |
| 会议管理 | 列表查询 | 1 |
| 新闻公告 | 列表查询 | 1 |
| 报销管理 | 查询/新增/边界值/分页/权限 | 7 |
| 客户管理 | 列表查询、分页 | 2 |
| 合同管理 | 列表、字段完整性 | 2 |
| 项目管理 | 列表、任务统计 | 2 |
| 任务管理 | 列表查询 | 1 |
| 接口规范 | 统一格式验证（6个模块） | 6 |

## 已发现的真实 API

| 方法 | 接口路径 | 说明 |
|------|---------|------|
| POST | `/home/login/login_submit` | 登录 |
| GET | `/captcha.html` | 验证码 |
| GET | `/oa/work/datalist` | 工作汇报列表 |
| GET | `/oa/schedule/datalist` | 日程列表 |
| GET | `/oa/note/datalist` | 笔记列表 |
| GET | `/oa/meeting/datalist` | 会议列表 |
| GET | `/oa/news/datalist` | 新闻公告列表 |
| GET | `/finance/expense/datalist` | 报销列表 |
| POST | `/finance/expense/add` | 新增报销 |
| POST | `/finance/expense/submit` | 提交审核（需权限） |
| POST | `/finance/expense/check` | 审核操作（需权限） |
| POST | `/finance/expense/delete` | 删除报销（需权限） |
| GET | `/customer/Customer/datalist` | 客户列表 |
| GET | `/contract/Contract/datalist` | 合同列表 |
| GET | `/project/index/datalist` | 项目列表 |
| GET | `/project/Task/datalist` | 任务列表 |
