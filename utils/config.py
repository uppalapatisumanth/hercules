import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


def _bool(name: str, default: bool = False) -> bool:
    value = os.getenv(name)
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}


def _int(name: str, default: int) -> int:
    try:
        return int(os.getenv(name, default))
    except ValueError:
        return default


def _float(name: str, default: float) -> float:
    try:
        return float(os.getenv(name, default))
    except ValueError:
        return default


@dataclass(frozen=True)
class Config:
    base_url: str = os.getenv("BASE_URL", "https://hercules.works").rstrip("/")
    superj_url: str = os.getenv("SUPERJ_URL", "https://superj.app/Welcome")
    headless: bool = _bool("HEADLESS", False)
    slow_mo_ms: int = _int("SLOW_MO_MS", 0)
    default_timeout_ms: int = _int("DEFAULT_TIMEOUT_MS", 30000)
    action_wait_seconds: float = _float("ACTION_WAIT_SECONDS", 1.0)
    browser_channel: str = os.getenv("BROWSER_CHANNEL", "").strip()
    executable_path: str = os.getenv("EXECUTABLE_PATH", "").strip()

    run_auth_tests: bool = _bool("RUN_AUTH_TESTS", False)
    run_recorded_flow: bool = _bool("RUN_RECORDED_FLOW", False)

    test_email: str = os.getenv("TEST_EMAIL", "")
    test_password: str = os.getenv("TEST_PASSWORD", "")
    test_signup_email: str = os.getenv("TEST_SIGNUP_EMAIL", "")
    test_signup_password: str = os.getenv("TEST_SIGNUP_PASSWORD", "Password@123")
    test_otp: str = os.getenv("TEST_OTP", "")
    test_full_name: str = os.getenv("TEST_FULL_NAME", "Test User")

    root_dir: Path = Path(__file__).resolve().parents[1]


config = Config()
