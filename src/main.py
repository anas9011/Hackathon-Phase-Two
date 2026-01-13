#!/usr/bin/env python3
"""
Phase I CLI Todo Application - Main entry point.

This is the main entry point for the Phase I CLI Todo application.
It provides a menu-driven interface for managing an in-memory task list.

Usage:
    python src/main.py

References:
    - FR-015: Main loop
    - quickstart.md: Running instructions
"""

from cli.interface import main_loop


def main() -> None:
    """Start the Todo CLI application."""
    main_loop()


if __name__ == "__main__":
    main()
