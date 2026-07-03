#!/usr/bin/env python3
"""Password toolkit: generate strong passwords and rate password strength.

Usage:
    python passtool.py gen                 # generate a 16-char password
    python passtool.py gen -l 24 -n 5      # five 24-char passwords
    python passtool.py check "S0me-P@ss"   # estimate strength
"""
import argparse
import math
import re
import secrets
import string


def generate(length):
    """Cryptographically secure password with at least one of each class."""
    pools = [string.ascii_lowercase, string.ascii_uppercase,
             string.digits, "!@#$%^&*-_=+?"]
    alphabet = "".join(pools)
    while True:
        pwd = "".join(secrets.choice(alphabet) for _ in range(length))
        # Ensure every character class is represented.
        if all(any(c in pool for c in pwd) for pool in pools):
            return pwd


def entropy_bits(password):
    """Rough Shannon-style entropy based on the character space used."""
    charset = 0
    if re.search(r"[a-z]", password): charset += 26
    if re.search(r"[A-Z]", password): charset += 26
    if re.search(r"[0-9]", password): charset += 10
    if re.search(r"[^a-zA-Z0-9]", password): charset += 32
    if charset == 0:
        return 0.0
    return len(password) * math.log2(charset)


def rate(bits):
    if bits < 28:   return "Very weak"
    if bits < 36:   return "Weak"
    if bits < 60:   return "Reasonable"
    if bits < 128:  return "Strong"
    return "Very strong"


def main():
    parser = argparse.ArgumentParser(description="Generate and evaluate passwords.")
    sub = parser.add_subparsers(dest="command", required=True)

    g = sub.add_parser("gen", help="Generate password(s)")
    g.add_argument("-l", "--length", type=int, default=16)
    g.add_argument("-n", "--count", type=int, default=1)

    c = sub.add_parser("check", help="Estimate the strength of a password")
    c.add_argument("password")

    args = parser.parse_args()

    if args.command == "gen":
        for _ in range(args.count):
            print(generate(args.length))
    elif args.command == "check":
        bits = entropy_bits(args.password)
        print(f"Length  : {len(args.password)}")
        print(f"Entropy : {bits:.1f} bits")
        print(f"Rating  : {rate(bits)}")


if __name__ == "__main__":
    main()
