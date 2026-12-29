"""M1 development settings. Validate before creating any clients."""

import re
from pathlib import Path
from typing import Literal

from pydantic import Field, ValidationError, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

BACKEND = Path(__file__).resolve().parents[1]
PROJECT_REF = BACKEND.parent / "supabase" / ".dev-project-ref"


class LocalSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BACKEND / ".env",
        env_file_encoding="utf-8",
        hide_input_in_errors=True,
        frozen=True,
        extra="forbid",
    )

    frontend_origin: Literal["http://127.0.0.1:5173"]
    supabase_url: str
    supabase_publishable_key: str = Field(pattern=r"^sb_publishable_[A-Za-z0-9_-]+$", repr=False)
    connect_timeout_seconds: float = Field(gt=0, le=60)
    request_timeout_seconds: float = Field(gt=0, le=60)

    @field_validator("supabase_url")
    @classmethod
    def require_development_project(cls, url: str) -> str:
        # Copying another environment's URL and key must not change the approved target.
        try:
            ref = PROJECT_REF.read_text(encoding="utf-8-sig").strip()
        except (OSError, UnicodeError):
            raise ValueError("Missing or unreadable development project reference") from None
        if not re.fullmatch(r"[a-z0-9]{20}", ref) or url != f"https://{ref}.supabase.co":
            raise ValueError("Expected the approved Supabase development project")
        return url


if __name__ == "__main__":
    try:
        LocalSettings()
    except ValidationError as error:
        fields = ", ".join(str(e["loc"][0]) for e in error.errors(include_input=False))
        raise SystemExit(f"Check backend environment settings: {fields}") from None
    print("Development settings validated. No network requests made.")
