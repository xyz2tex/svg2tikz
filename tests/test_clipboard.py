"""Regression tests for Linux clipboard command selection."""

import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from svg2tikz.tikz_export import copy_to_clipboard


@unittest.skipUnless(
    sys.platform == "linux", "Requires POSIX clipboard helper fixtures"
)
class LinuxClipboardTest(unittest.TestCase):
    """Check helper selection and the arguments and input delivered to real subprocesses."""

    def test_clipboard_helpers(self):
        """Prefer Wayland helpers only on Wayland, while preserving X11 fallback."""
        cases = [
            ({"WAYLAND_DISPLAY": "wayland-0"}, ("xclip", "xsel", "wl-copy"), "wl-copy"),
            ({"XDG_SESSION_TYPE": "wayland"}, ("xclip", "wl-copy"), "wl-copy"),
            ({}, ("xclip", "xsel", "wl-copy"), "xclip -selection clipboard"),
            (
                {"WAYLAND_DISPLAY": "wayland-0"},
                ("xclip",),
                "xclip -selection clipboard",
            ),
            ({}, ("xsel",), "xsel --clipboard --input"),
            ({"WAYLAND_DISPLAY": "wayland-0"}, (), None),
        ]

        for display, installed, expected in cases:
            with (
                self.subTest(display=display, installed=installed),
                tempfile.TemporaryDirectory() as directory,
            ):
                path = Path(directory)
                calls = path / "calls"
                for command in installed:
                    helper = path / command
                    helper.write_text(
                        '#!/bin/sh\nprintf "%s\\n" "${0##*/}${*:+ $*}" >> "$CLIPBOARD_TEST_CALLS"\n'
                        '/bin/cat >> "$CLIPBOARD_TEST_CALLS"\n',
                        encoding="utf-8",
                    )
                    helper.chmod(0o700)

                payload = "Ti𝑘Z"
                environ = {
                    "PATH": directory,
                    "CLIPBOARD_TEST_CALLS": str(calls),
                    **display,
                }
                with patch.dict(os.environ, environ, clear=True):
                    self.assertEqual(
                        copy_to_clipboard(payload.encode()), expected is not None
                    )
                if expected:
                    self.assertEqual(
                        calls.read_text(encoding="utf-8"), f"{expected}\n{payload}"
                    )
                else:
                    self.assertFalse(calls.exists())
