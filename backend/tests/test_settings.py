import pytest
from pydantic import ValidationError

from app.settings import LocalSettings

REF = "a" * 20
URL = f"https://{REF}.supabase.co"


@pytest.fixture
def local_env(monkeypatch, tmp_path):
    pin = tmp_path / "project-ref"
    pin.write_text(REF, encoding="ascii")
    monkeypatch.setattr("app.settings.PROJECT_REF", pin)
    monkeypatch.setenv("FRONTEND_ORIGIN", "http://127.0.0.1:5173")
    monkeypatch.setenv("SUPABASE_URL", URL)
    monkeypatch.setenv("SUPABASE_PUBLISHABLE_KEY", "sb_publishable_synthetic")
    monkeypatch.setenv("CONNECT_TIMEOUT_SECONDS", "3")
    monkeypatch.setenv("REQUEST_TIMEOUT_SECONDS", "10")
    return pin


def test_local_settings(local_env):
    settings = LocalSettings(_env_file=None)
    assert settings.connect_timeout_seconds == 3
    assert "synthetic" not in repr(settings)


@pytest.mark.parametrize(
    "name,value",
    [
        ("SUPABASE_URL", f"https://{'b' * 20}.supabase.co"),
        ("SUPABASE_URL", URL.replace("https:", "http:")),
        ("SUPABASE_URL", URL + ".example.com"),
        ("SUPABASE_URL", URL + "@example.com"),
        ("SUPABASE_URL", URL + "/rest/v1"),
        ("SUPABASE_URL", URL + ":443"),
        ("SUPABASE_URL", URL + "?x=1"),
        ("SUPABASE_URL", "http://127.0.0.1:54321"),
        ("SUPABASE_URL", "http://127.0.0.1:54321@example.com"),
        ("SUPABASE_URL", "http://127.0.0.1:54322"),
        ("FRONTEND_ORIGIN", "*"),
        ("SUPABASE_PUBLISHABLE_KEY", "sb_secret_synthetic"),
        ("SUPABASE_PUBLISHABLE_KEY", ""),
        ("CONNECT_TIMEOUT_SECONDS", "0"),
        ("REQUEST_TIMEOUT_SECONDS", "inf"),
    ],
)
def test_reject_unsafe_configuration(local_env, monkeypatch, name, value):
    monkeypatch.setenv(name, value)
    with pytest.raises(ValidationError) as error:
        LocalSettings(_env_file=None)
    assert "synthetic" not in str(error.value)


def test_missing_key(local_env, monkeypatch):
    monkeypatch.delenv("SUPABASE_PUBLISHABLE_KEY")
    with pytest.raises(ValidationError):
        LocalSettings(_env_file=None)


@pytest.mark.parametrize("ref", ["", "invalid", "a" * 19 + "."])
def test_bad_pin(local_env, ref):
    local_env.write_text(ref, encoding="ascii")
    with pytest.raises(ValidationError):
        LocalSettings(_env_file=None)


def test_missing_pin(local_env, monkeypatch):
    monkeypatch.setattr("app.settings.PROJECT_REF", local_env.with_name("absent"))
    with pytest.raises(ValidationError):
        LocalSettings(_env_file=None)
