"""Check Python runtime and optional command-line tools without exposing secrets."""
import importlib.util, platform, sys

def check_environment():
    optional = {name: importlib.util.find_spec(name) is not None for name in ('requests', 'bs4', 'lxml')}
    return {'python': sys.version.split()[0], 'platform': platform.platform(), 'python_supported': sys.version_info >= (3,10), 'optional_packages': optional}

if __name__ == '__main__':
    import json
    print(json.dumps(check_environment(), indent=2))
