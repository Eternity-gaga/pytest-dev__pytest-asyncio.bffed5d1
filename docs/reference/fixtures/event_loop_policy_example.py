import asyncio

import pytest


class CustomEventLoopPolicy(asyncio.DefaultEventLoopPolicy):
    pass


@pytest.fixture(scope="module")
def event_loop_policy(request):
    """TODO: Implement this function"""
    policy = CustomEventLoopPolicy()
    asyncio.set_event_loop_policy(policy)
    return policy


@pytest.mark.asyncio(loop_scope="module")
async def test_uses_custom_event_loop_policy():
    assert isinstance(asyncio.get_event_loop_policy(), CustomEventLoopPolicy)
