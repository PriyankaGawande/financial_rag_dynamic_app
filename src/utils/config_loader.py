
import yaml
from functools import lru_cache

@lru_cache()
def load_config(path: str = "config/config.yaml"):
    with open(path, "r") as f:
        return yaml.safe_load(f)
