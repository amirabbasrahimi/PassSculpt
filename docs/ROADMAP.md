# Roadmap

## M0 — Safe local foundation
- [x] zxcvbn-based estimator and explanatory output.
- [x] Hidden interactive input and stdin automation.
- [x] Privacy boundary, tests, Docker and CI.
- [ ] Verify lint, tests and container locally.
- [ ] Review dependency metadata/license and create local Git commit.

## M1 — Better explanations
- Explain length, repeats, sequences, keyboard walks, dictionary/common-password matches and personal-term matches.
- Persian/English feedback catalog with localization tests.
- Clearly separate heuristic indicators from zxcvbn match evidence.

## M2 — Usability
- Optional local web UI, clipboard-safe interaction and accessibility.
- Configurable policy guidance aligned with current NIST/OWASP recommendations; avoid arbitrary character-class composition rules.

## M3 — Optional breach screening
- Only after explicit opt-in: HIBP Pwned Passwords k-anonymity range lookup.
- Offline mode remains default; disclose the hash-prefix request and network metadata.
- Never send raw passwords or full hashes.

## M4 — Release readiness
- Windows/Ubuntu tests, dependency/license audit, SBOM, security review, reproducible container and release automation.
