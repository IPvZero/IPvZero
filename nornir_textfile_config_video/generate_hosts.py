"""Print a Nornir lab inventory as YAML without contacting any devices."""

import sys

import yaml


def build_inventory():
    """Use documentation addresses until the learner supplies lab addresses."""
    return {
        f"R{number}": {
            "hostname": f"192.0.2.{number}",
            "platform": "ios",
            "groups": ["cisco_group"],
        }
        for number in range(1, 11)
    }


if __name__ == "__main__":
    yaml.safe_dump(build_inventory(), sys.stdout, explicit_start=True, sort_keys=False)
