"""Small, dependency-free HTML and URL safety helpers for generated news pages."""

from html import escape
from urllib.parse import urlsplit


def escape_html(value):
    """Render a value as text or an attribute value, never as trusted markup."""
    return escape("" if value is None else str(value), quote=True)


def safe_http_url(value):
    """Return a trimmed absolute HTTP(S) URL, or None for unsafe/malformed input."""
    if not isinstance(value, str):
        return None

    candidate = value.strip()
    if not candidate or any(ord(char) < 0x20 or ord(char) == 0x7F for char in candidate):
        return None

    try:
        parsed = urlsplit(candidate)
        # Accessing .port also validates malformed/out-of-range port values.
        _ = parsed.port
    except ValueError:
        return None

    if parsed.scheme.lower() not in ("http", "https"):
        return None
    if not parsed.hostname or parsed.username is not None or parsed.password is not None:
        return None
    return candidate
