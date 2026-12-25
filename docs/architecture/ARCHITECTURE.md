# Architecture — initial version

CLI -> hidden prompt or stdin -> in-memory analyzer -> zxcvbn estimator -> normalized explanation -> human/JSON output.

The password must never enter command-line arguments, logs, persistent storage, analytics or network requests. Future breach screening is opt-in and isolated behind an explicit network adapter.
