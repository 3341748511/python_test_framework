import requests
from utils.config_reader import BASE_URL, TIMEOUT

class HttpBinClient:
    """封装对 httpbin.org 的 API 调用"""

    def get_with_params(self, key: str, value: str):
        """发送 GET 请求"""
        url = f"{BASE_URL}/get"
        params = {key: value}
        response = requests.get(url, params=params, timeout=TIMEOUT)
        return response

    def post_json(self, json_data: dict):
        """发送 POST JSON 请求"""
        url = f"{BASE_URL}/post"
        response = requests.post(url, json=json_data, timeout=TIMEOUT)
        return response