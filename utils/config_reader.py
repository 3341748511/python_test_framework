import yaml
import os

def load_config(file_path="config/config.yaml"):
    """加载配置文件"""
    abs_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), file_path)
    with open(abs_path, 'r', encoding='utf-8') as file:
        return yaml.safe_load(file)

config = load_config()
BASE_URL = config['env']['base_url']
TIMEOUT = config['env']['timeout']