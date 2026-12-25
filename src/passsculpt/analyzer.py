"""Password guessability analysis. Passwords are processed in memory only."""

from __future__ import annotations

from typing import Any

from zxcvbn import zxcvbn


def analyze(password: str, user_inputs: list[str] | None = None) -> dict[str, Any]:
    """Estimate password guessability without storing or transmitting the secret."""
    if not isinstance(password, str):
        raise TypeError("password must be a string")
    if not password:
        raise ValueError("password must not be empty")

    result = zxcvbn(password, user_inputs=user_inputs or [])
    score = int(result["score"])
    feedback = result.get("feedback", {})
    sequence = result.get("sequence", [])
    patterns = sorted({str(item.get("pattern", "unknown")) for item in sequence})
    return {
        "score": score,
        "label": ("Very weak", "Weak", "Fair", "Strong", "Very strong")[score],
        "guesses": int(result.get("guesses", 0)),
        "warning": feedback.get("warning") or None,
        "suggestions": list(feedback.get("suggestions", [])),
        "patterns": patterns,
        "length": len(password),
        "has_lower": any(ch.islower() for ch in password),
        "has_upper": any(ch.isupper() for ch in password),
        "has_digit": any(ch.isdigit() for ch in password),
        "has_symbol": any(not ch.isalnum() for ch in password),
    }
