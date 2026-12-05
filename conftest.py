# Makes pytest put this folder on sys.path, so `from env.world import ...` works
# no matter which folder pytest is started from. Do not delete.

import pytest


@pytest.fixture(autouse=True)
def main_map():
    """Every test starts on the small 10x10 test map; a test that switches maps cannot leak it."""
    from env.world import use_map
    use_map("10x10")
    yield
    use_map("10x10")
