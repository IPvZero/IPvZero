"""Report partial loss separately from missing IOS ping results."""

import re
from pathlib import Path


def ping_status(output):
    match = re.search(r"Success rate is (\d+) percent", str(output))
    if not match or int(match[1]) > 100:
        return "unknown"
    percent = int(match[1])
    return (
        "reachable"
        if percent == 100
        else "no replies"
        if percent == 0
        else f"partial ({percent}%)"
    )


def main():

    from nornir import InitNornir

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.plugins.tasks.networking import netmiko_send_command

        for i in range(1, 9):
            target = f"10.10.10.{i}"
            results = nr.run(task=netmiko_send_command, command_string=f"ping {target}")
            for host in nr.inventory.hosts:
                row = results.get(host)
                status = "unknown" if not row or row.failed else ping_status(row.result)
                print(host, target, status)


if __name__ == "__main__":
    main()
