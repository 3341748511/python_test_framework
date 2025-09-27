import pytest
import yaml
import os
from utils.config_reader import BASE_URL

# 读取测试数据
def load_test_data():
    abs_path = os.path.join(os.path.dirname(__file__), '../data/test_data.yaml')
    with open(abs_path, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)

# 使用 pytest 参数化进行数据驱动
@pytest.mark.parametrize("params", load_test_data())
def test_get_with_params(httpbin_client, params):
    """测试 GET 请求带参数"""
    key = params['paramKey']
    value = params['paramValue']
    expected_host = params['expectedHost']

    response = httpbin_client.get_with_params(key, value)

    assert response.status_code == 200
    response_json = response.json()
    assert response_json['args'][key] == value
    assert response_json['headers']['Host'] == expected_host
    print(f"✅ 测试通过: {key}={value}")

# 另一个测试用例
def test_post_json(httpbin_client):
    """测试 POST JSON 请求"""
    json_data = {"test": "data", "number": 123}
    response = httpbin_client.post_json(json_data)

    assert response.status_code == 200
    response_json = response.json()
    assert response_json['json'] == json_data
    print("✅ POST JSON 测试通过")