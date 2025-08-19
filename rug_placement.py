#!/usr/bin/env python3
"""
Compatibility wrapper.

This legacy entry-point delegates to the structured package CLI in `rugplacer.cli`.
"""

from rugplacer.cli import main


if __name__ == "__main__":
	raise SystemExit(main())

