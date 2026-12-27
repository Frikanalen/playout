import os

# playout_lib.config reads CASPAR_HOST at import time and raises if unset.
# Set a dummy value before any test module imports playout_lib.
os.environ.setdefault("CASPAR_HOST", "test-caspar-host")


import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def fresh_layer_holders():
    """Which item holds which layer is process-wide state: start each test clean."""
    from playout_lib import items

    items._layer_holders.clear()
    yield
    items._layer_holders.clear()
