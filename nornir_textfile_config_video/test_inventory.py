"""Offline checks for the lesson inventory."""

import subprocess
import sys
import unittest
from pathlib import Path

import yaml


class InventoryTest(unittest.TestCase):
    def test_generated_yaml(self):
        script = Path(__file__).with_name("generate_hosts.py")
        output = subprocess.check_output([sys.executable, str(script)])
        hosts = yaml.safe_load(output)
        self.assertEqual(list(hosts), [f"R{i}" for i in range(1, 11)])
        for i, host in enumerate(hosts.values(), 1):
            self.assertEqual(
                host,
                {
                    "hostname": f"192.0.2.{i}",
                    "platform": "ios",
                    "groups": ["cisco_group"],
                },
            )

    def test_import_is_quiet(self):
        output = subprocess.check_output(
            [sys.executable, "-c", "import generate_hosts"],
            cwd=Path(__file__).parent,
        )
        self.assertEqual(output, b"")


if __name__ == "__main__":
    unittest.main()
