"""
googleeditor_app.py - the standalone launcher for Google Editor.

Starts the local server and opens the native desktop window (or your browser with --browser).
Built on top of the complete ShortsForge v0.36.0 core engine and algorithms.
"""

from shortsforge.app.desktop import main

if __name__ == "__main__":
    raise SystemExit(main())
