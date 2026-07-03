# Password Toolkit

A tiny security utility with two jobs: generate cryptographically strong
passwords and estimate the strength of an existing one. Pure standard library
(uses `secrets` for secure randomness).

## Usage
```bash
python passtool.py gen                 # one 16-char password
python passtool.py gen -l 24 -n 5      # five 24-char passwords
python passtool.py check "S0me-P@ss!"  # estimate strength
```

## How strength is measured
The checker estimates entropy from the character space in use
(`bits = length × log2(charset_size)`) and maps it to a rating:

| Entropy (bits) | Rating       |
|----------------|--------------|
| < 28           | Very weak    |
| 28–35          | Weak         |
| 36–59          | Reasonable   |
| 60–127         | Strong       |
| ≥ 128          | Very strong  |

Entropy is a useful heuristic, not a guarantee — it does not detect dictionary
words or common patterns.
