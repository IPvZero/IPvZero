"""Archive lab output in a new timestamped file per run."""

import os
import re
from datetime import datetime, timezone
from pathlib import Path


def save(host, stamp, command, content):
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", host):
        raise ValueError("Invalid archive hostname")
    path = Path("config-archive") / stamp / command / f"{host}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(
        path,
        "x",
        encoding="utf-8",
        opener=lambda name, flags: os.open(name, flags, 0o600),
    ) as stream:
        stream.write(content)
    return path


def backup(task, stamp):
    from nornir.plugins.tasks.networking import netmiko_send_command

    for command in ("show run", "show cdp neighbor detail", "show version"):
        response = task.run(task=netmiko_send_command, command_string=command)
        save(task.host.name, stamp, command, response.result)


def main():

    from nornir import InitNornir

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S.%fZ")
        results = nr.run(task=backup, stamp=stamp)
        if results.failed:
            raise SystemExit("Backup failed on " + ", ".join(results.failed_hosts))
        print("Saved under config-archive", stamp)


if __name__ == "__main__":
    main()
