"""Preview replacement descriptions for up to eight ports."""

import argparse
import re
from pathlib import Path


def apply_requested():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="Send changes to the lab devices"
    )
    return parser.parse_args().apply


def describe(rows):
    if not isinstance(rows, list):
        raise TypeError("TextFSM did not return a list of switchports")
    # The lesson targets the first eight ports only.
    for row in rows[:8]:
        port = row["interface"]
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9/.-]*", port):
            raise ValueError("Unexpected interface name")
        # Administrative mode tells us how a port was configured.
        mode = row.get("admin_mode", "").lower()
        if "trunk" in mode:
            description = "This is a TRUNK link"
        elif "access" in mode:
            vlan = str(row["access_vlan"])
            if not vlan.isdigit():
                raise ValueError("Expected numeric access VLAN")
            description = f"Access port connected to VLAN {vlan}"
        elif "down" in row.get("mode", "").lower():
            description = "Link down"
        else:
            continue
        # Enter interface mode before changing its description.
        yield [f"interface {port}", f"description {description}"]


def update(task, apply):
    from nornir.plugins.tasks.networking import (
        netmiko_send_command,
        netmiko_send_config,
    )

    result = task.run(
        task=netmiko_send_command,
        command_string="show interface switchport",
        use_textfsm=True,
    )
    # Build the whole device plan before sending the first command.
    plan = list(describe(result.result))
    # Reading the switchport table requires a connection even in preview mode.
    if apply:
        for commands in plan:
            task.run(task=netmiko_send_config, config_commands=commands)
    return plan


def main():
    apply = apply_requested()

    from nornir import InitNornir
    from nornir.plugins.functions.text import print_result

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        print_result(nr.run(task=update, apply=apply))


if __name__ == "__main__":
    main()
