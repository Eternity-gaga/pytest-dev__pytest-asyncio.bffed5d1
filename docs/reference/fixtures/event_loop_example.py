import asyncio


def test_event_loop_fixture(event_loop):
    """Test that the event loop fixture works correctly"""
    async def sample_coroutine():
        return 42
    
    result = event_loop.run_until_complete(sample_coroutine())
    assert result == 42
