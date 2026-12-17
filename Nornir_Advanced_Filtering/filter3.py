"""Select lab devices before deploying a text configuration."""

import argparse
from pathlib import Path


def apply_requested():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="Send changes to the lab devices"
    )
    return parser.parse_args().apply


CONFIG = Path("config_textfile")


def configure(task):
    from nornir.plugins.tasks.networking import (
        netmiko_send_command,
        netmiko_send_config,
    )

    task.run(task=netmiko_send_config, config_file=str(CONFIG))
    task.run(task=netmiko_send_command, command_string="show banner motd")


def main():
    apply = apply_requested()

    from nornir import InitNornir
    from nornir.plugins.functions.text import print_result

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.core.filter import F

        targets = nr.filter(F(data__age__le=35) | F(groups__contains="actor"))
        print("Targets:", list(targets.inventory.hosts))
        if not apply:
            print("Inspect", CONFIG.resolve(), "before using --apply")
            return
        print_result(targets.run(task=configure))


if __name__ == "__main__":
    main()
