#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — writes the bio line to entry.txt."""

LINE = "Home every night, never judge your mess — my love language is suction."


def main() -> None:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
