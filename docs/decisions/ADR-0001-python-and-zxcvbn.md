# ADR-0001: Python and zxcvbn

Status: accepted for M0; dependency version/license verification remains open.

Python is selected because this beginner project prioritizes readable implementation, testability and learning. zxcvbn is used as the established guessability estimator rather than reimplementing its matching/scoring algorithm. PassSculpt owns input privacy, explanation normalization, UX, tests and packaging.

No password hashing/storage functionality is in scope. No network breach check is enabled by default.

The installed zxcvbn 4.5.0 distribution reports MIT licensing in package metadata; the exact version is pinned in the runtime dependency declaration. Re-check upstream provenance and license files before a public release.
