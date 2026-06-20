import pytest

from utils.config import config


@pytest.mark.recorded
def test_full_recorded_flow_reference(page, browser_context, require_recorded):
    """Optional end-to-end replay based on V Web Recorder.

    This is intentionally optional because the original recording contains OTP,
    account-specific state, dashboard content, and external popup navigation.
    Keep it as a reference/replay test, not as a default smoke test.
    """
    from data.test_session_recorded import test_hercules_works

    test_hercules_works()
