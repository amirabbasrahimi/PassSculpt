# Competitive Research — preliminary desk review

## Existing solutions
- Dropbox zxcvbn: established guessability estimator using pattern matching and feedback; mature baseline, not a full end-user product.
- zxcvbn-python ports: quality and maintenance vary; choose a maintained Python distribution and pin after install/test verification.
- HIBP Pwned Passwords: optional breached-password screening using a k-anonymity range protocol; introduces a network privacy trade-off.
- Browser password meters and password managers: provide strength feedback/generation, often integrated into a larger account-security product.

## PassSculpt differentiation hypothesis
Privacy-first local CLI, explicit explanation of detected patterns, account-specific term analysis, offline-by-default operation, reproducible tests and lightweight container distribution. Do not claim a novel strength-scoring algorithm; the scoring engine is an established dependency.

## Sources
- https://github.com/dropbox/zxcvbn
- https://github.com/dwolfhub/zxcvbn-python
- https://haveibeenpwned.com/API/v3#PwnedPasswords
- https://pages.nist.gov/800-63-4/sp800-63b.html
- https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
