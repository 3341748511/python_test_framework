# pytest 配置文件，可以定义 fixtureimport pytest
import pytest
from api.httpbin_client import HttpBinClient

# 定义一个 fixture，可以在测试用例中注入 HttpBinClient
@pytest.fixture
def httpbin_client():
    return HttpBinClient()