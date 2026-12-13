# SPDX-License-Identifier: GPL-3.0-or-later
"""Do not stage corrupt local packages or omit the corresponding source."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('pin_stager',ROOT/'scripts/stage-nautilus-pin.py')
stager=importlib.util.module_from_spec(spec);spec.loader.exec_module(stager)

class PinDelivery(unittest.TestCase):
    def test_bad_hash_is_rejected_before_any_packages_are_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);recipe=base/'recipe/defaults/nautilus/pin';recipe.mkdir(parents=True)
            inputs=base/'inputs/mighty-nautilus-pin';inputs.mkdir(parents=True)
            (inputs/'nautilus.deb').write_bytes(b'corrupt payload')
            (recipe/'lock.json').write_text(json.dumps({'version':'1','files':{'nautilus.deb':'0'*64}}))
            with patch.object(stager,'ROOT',base/'recipe'), self.assertRaisesRegex(ValueError,'hash mismatch'):
                stager.stage(base/'inputs',base/'packages',base/'root')
            self.assertFalse((base/'packages').exists())

    def test_incomplete_source_and_package_set_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            base=Path(tmp);recipe=base/'recipe/defaults/nautilus/pin';recipe.mkdir(parents=True)
            inputs=base/'inputs/mighty-nautilus-pin';inputs.mkdir(parents=True)
            data=b'not a complete source delivery'
            (inputs/'source.dsc').write_bytes(data)
            (recipe/'lock.json').write_text(json.dumps({'version':'1','files':{'source.dsc':hashlib.sha256(data).hexdigest()}}))
            with patch.object(stager,'ROOT',base/'recipe'), self.assertRaisesRegex(ValueError,'Incomplete'):
                stager.stage(base/'inputs',base/'packages',base/'root')
            self.assertFalse((base/'packages').exists())

    def test_local_version_does_not_block_debian_security_or_binary_updates(self):
        version=json.loads((ROOT/'defaults/nautilus/pin/lock.json').read_text())['version']
        for official in ('48.3-2+deb13u1','48.3-2+b1','48.3-3'):
            self.assertEqual(subprocess.run(['dpkg','--compare-versions',version,'lt',official]).returncode,0)
        self.assertEqual(subprocess.run(['dpkg','--compare-versions',version,'gt','48.3-2']).returncode,0)
