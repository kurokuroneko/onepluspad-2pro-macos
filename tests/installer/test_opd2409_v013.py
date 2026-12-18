# SPDX-License-Identifier: BSD-2-Clause-Patent
"""OPD2409 boot-time memory, cache isolation and packaging checks."""
import os
from pathlib import Path
import runpy
import subprocess
import sys
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[2] / 'tools'


class BoardReleaseTests(unittest.TestCase):
    def test_board_specific_boot_parts(self):
        keys = []
        for board in ('erhai', 'opd2409'):
            with patch.dict(os.environ, ERHAI_BOARD=board):
                build = runpy.run_path(str(TOOLS / 'build'))
                keys.append(build['boot_parts_version']())
                kc = runpy.run_path(str(TOOLS / 'boot-build-kc.py'))
                self.assertEqual('oppo,opd2409' in kc['board_dts'](), board == 'opd2409')
                self.assertIn('ERHAI_BOARD=' + board, build['board_env_args']())
                rules = runpy.run_path(str(TOOLS / 'erhai-memory.py'))
                self.assertEqual(rules['board_reserved_regions'](board), rules['board_reserved_regions']())
        self.assertNotEqual(*keys)

    def test_reject_oneplus_archives_before_network_or_build(self):
        result = subprocess.run([sys.executable, '-B', TOOLS / 'build', 'bundle', '--board', 'opd2409',
                                 '--layout', 'android-linux-macos', '--prebuilt', 'auto', '--dry-run',
                                 '--inputs', '/tmp', '--output', '/tmp/opd2409-preview'],
                                capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('OnePlus prebuilt archives', result.stderr)

    def test_pack_geometry(self):
        size = subprocess.check_output([sys.executable, '-B', TOOLS / 'installer-pack', '--board', 'opd2409',
                                        '--layout', 'android-linux-macos', '--android-gib', '128',
                                        '--linux-gib', '128', '--print-disk-size-mib'], text=True)
        self.assertEqual(int(size), 207721)
