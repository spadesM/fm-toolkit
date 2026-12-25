"""CLI entrypoint for ``python -m fm26save``."""

from __future__ import annotations

import sys

from fm26save.cli import main

if __name__ == "__main__":
    sys.exit(main())
