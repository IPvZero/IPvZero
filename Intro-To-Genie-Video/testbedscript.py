"""Generate a ten-router IOSv testbed with placeholder credentials."""

import sys

import yaml


def build_testbed():
    devices = {}
    for i in range(1, 11):
        name = f"R{i}"
        devices[name] = {
            "alias": name,
            "os": "ios",
            "type": "IOSv",
            "connections": {
                "defaults": {"class": "unicon.Unicon"},
                "console": {"protocol": "ssh", "ip": f"192.0.2.{i}"},
            },
            "custom": {"abstraction": {"order": ["os", "type"]}},
        }
    return {
        "testbed": {
            "credentials": {
                "default": {"username": "REPLACE_ME", "password": "REPLACE_ME"}
            }
        },
        "devices": devices,
    }


def main():
    yaml.safe_dump(build_testbed(), sys.stdout, explicit_start=True, sort_keys=False)


if __name__ == "__main__":
    main()
