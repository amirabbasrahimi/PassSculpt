# PassSculpt

A local-first password strength analyzer that explains guessability and gives targeted improvement suggestions.

## Privacy

- Password entry is hidden by default; passwords are not accepted as command-line arguments.
- Analysis runs locally in process memory.
- Passwords are never written to files, logs, telemetry or network requests.
- Optional account-specific terms can be supplied to improve detection of personal-pattern reuse.
- No breach lookup is performed in the initial version.

## Quick start

    python -m venv .venv
    . .venv/bin/activate
    pip install -e '.[dev]'
    passsculpt
    pytest -q

For automation, pipe a secret via stdin rather than a command-line argument:

    printf '%s\n' 'example-only-not-a-real-secret' | passsculpt --stdin --json

## Docker

    docker compose run --rm passsculpt

PassSculpt uses zxcvbn as a guessability estimator. It does not hash, store, validate or recover account passwords. A score is an estimate, not a security guarantee.
