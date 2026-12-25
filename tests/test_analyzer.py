import pytest

from passsculpt.analyzer import analyze


def test_common_password_scores_weak():
    result = analyze("password")
    assert result["score"] <= 1
    assert result["length"] == 8


def test_long_uncommon_passphrase_scores_better_than_common_password():
    weak = analyze("password")
    strong = analyze("orbit-copper-lantern-mango-velvet-92")
    assert strong["score"] > weak["score"]


def test_empty_password_rejected():
    with pytest.raises(ValueError):
        analyze("")


def test_account_specific_terms_are_considered():
    result = analyze("Amir2026!", ["Amir"])
    assert result["score"] <= 2
