"""Check IOS OSPF and optionally enable area 0 on every interface."""

import argparse
import os
import re


def apply_requested():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="Send changes to the lab devices"
    )
    return parser.parse_args().apply


COMMANDS = ["router ospf 1", "network 0.0.0.0 255.255.255.255 area 0"]


def has_ospf(config):
    if (
        not config.strip()
        or re.search(r"(?m)^\s*%", config)
        or not config.rstrip().endswith("\nend")
    ):
        raise ValueError("Cannot confirm running configuration")
    return bool(re.search(r"(?m)^router ospf\s+\d+", config))


def main():
    apply = apply_requested()
    from netmiko import ConnectHandler

    for number in range(1, 9):
        name = f"R{number}"
        with ConnectHandler(
            host=name,
            device_type="cisco_ios",
            username=os.environ["LAB_USERNAME"],
            password=os.environ["LAB_PASSWORD"],
            secret=os.getenv("LAB_ENABLE_SECRET", ""),
        ) as conn:
            if not conn.check_enable_mode():
                conn.enable()
            if has_ospf(conn.send_command("show running-config")):
                print(name, "already has an OSPF process")
                continue
            print(name, COMMANDS)
            if (
                apply
                and input(f"Enable OSPF on all interfaces of {name}? [y/N] ")
                .strip()
                .lower()
                == "y"
            ):
                print(conn.send_config_set(COMMANDS))
                if not has_ospf(conn.send_command("show running-config")):
                    raise RuntimeError(f"{name}: OSPF process not found after change")
                print(name, "OSPF process found. Check neighbours separately.")


if __name__ == "__main__":
    main()
