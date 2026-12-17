"""Build an OSPF underlay and a full mesh of iBGP neighbours."""

import argparse
import os
import re
from pathlib import Path


def apply_requested():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="Send changes to the lab devices"
    )
    return parser.parse_args().apply


SIZE = 50


def commands(name, asn, key):
    if not re.fullmatch(r"R[1-9][0-9]*", name) or int(name[1:]) > SIZE:
        raise ValueError(f"Expected R1 through R{SIZE}")
    if not str(asn).isdigit() or not 1 <= int(asn) <= 4294967295:
        raise ValueError("Invalid autonomous system number")
    if not key or any(c.isspace() for c in key):
        raise ValueError("Use a nonempty BGP key without whitespace")
    local = int(name[1:])
    address = f"10.10.10.{local}"
    lines = [
        "interface loop0",
        f"ip address {address} 255.255.255.255",
        "ip ospf 1 area 0",
        "exit",
        "router ospf 1",
        f"router-id {address}",
        "exit",
        "interface range e0/1-3",
        "ip unnumbered loop0",
        "ip ospf network point-to-point",
        "ip ospf 1 area 0",
        "exit",
        f"router bgp {asn}",
    ]
    for peer in range(1, SIZE + 1):
        if peer == local:
            continue
        prefix = f"neighbor 10.10.10.{peer}"
        lines.extend(
            [
                f"{prefix} remote-as {asn}",
                f"{prefix} update-source loopback0",
                f"{prefix} password {key}",
                f"{prefix} timers 10 30",
            ]
        )
    return lines


def deploy(task, plans):
    from nornir.plugins.tasks.networking import netmiko_send_config

    task.run(netmiko_send_config, config_commands=plans[task.host.name])


def main():
    apply = apply_requested()

    from nornir import InitNornir

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        hosts = nr.inventory.hosts
        if (
            set(hosts) != {f"R{i}" for i in range(1, SIZE + 1)}
            or len({str(h["asn"]) for h in hosts.values()}) != 1
        ):
            raise ValueError(
                "Check the router names and common AS before building the mesh"
            )
        key = os.environ["LAB_BGP_KEY"] if apply else "<redacted>"
        plans = {name: commands(name, host["asn"], key) for name, host in hosts.items()}
        if not apply:
            for name, lines in plans.items():
                print(name, *lines, sep="\n")
            return
        result = nr.run(task=deploy, plans=plans)
        if result.failed:
            raise SystemExit("Check failed routers: " + ", ".join(result.failed_hosts))
        print("Commands sent. Verify OSPF and BGP adjacencies separately.")


if __name__ == "__main__":
    main()
