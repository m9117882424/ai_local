from __future__ import annotations

import os


def fuel_sources_status() -> dict[str, dict[str, bool | str]]:
    """Configuration status only. Provider-specific contracts are added only from real API docs."""
    return {
        "petrol": {
            "configured": bool(os.getenv("PETROL_API_BASE_URL") and os.getenv("PETROL_API_KEY")),
            "base_url_configured": bool(os.getenv("PETROL_API_BASE_URL")),
            "role": "first-class fuel provider",
        },
        "shell": {
            "configured": bool(os.getenv("SHELL_API_BASE_URL") and os.getenv("SHELL_API_KEY")),
            "base_url_configured": bool(os.getenv("SHELL_API_BASE_URL")),
        },
        "turpak": {
            "configured": bool(os.getenv("TURPAK_API_BASE_URL") and os.getenv("TURPAK_API_KEY")),
            "base_url_configured": bool(os.getenv("TURPAK_API_BASE_URL")),
        },
    }
