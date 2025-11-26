import pytest

from pytest_asyncio import is_async_test


def pytest_collection_modifyitems(items):
    """TODO: Implement this function"""
    for item in items:
        if is_async_test(item) and not any(
            marker.name == "asyncio" for marker in item.iter_markers()
        ):
            item.add_marker(pytest.mark.asyncio)
