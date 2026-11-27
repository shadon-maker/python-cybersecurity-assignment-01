# CyberGuard v1.0

**Personal Account Security Monitoring System**, a beginner Python cybersecurity simulation.

Author: Nicholas Anankpieng, University of Mines and Technology (UMaT), Ghana

## What it does

CyberGuard collects basic account information and produces a security report for an analyst. It:

- Collects username, email, password, age, IP address, failed login attempts and account status
- Flags login activity:
  - 0 failed attempts: none detected
  - 1 to 4: low security alert
  - 5 or more: critical warning, possible brute-force attack
- Reports whether the account is active or inactive
- Rates password strength by length (under 8 weak, 8 to 11 moderate, 12 or more strong)
- Prints a security report that changes with the input (the password is never displayed)

## How to run

```bash
python cyberguard.py
```

Requires Python 3. No extra libraries.

## Test scenarios

| Test | Failed attempts | Status | Password | Expected result |
|------|-----------------|--------|----------|-----------------|
| 1. Normal account | 0 | Active | SecurePass123 | Threat level LOW |
| 2. Suspicious account | 7 | Active | mypassword123 | Threat level HIGH, brute-force warning |
| 3. Disabled account | 2 | Inactive | hello123 | Account inactive warning, MODERATE password |

## Concepts demonstrated

Variables, strings, integers, floats, Booleans, `input()`/`print()`, `type()`, type conversion, comparison operators, and `if`/`elif`/`else`. No loops, functions or other advanced features are used, as required by the project brief.

> The password check is a simple educational length test, not a full password security assessment.
