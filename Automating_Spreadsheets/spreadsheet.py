"""Write a single CSV report after all workers have finished."""

import csv
from datetime import datetime
from pathlib import Path

FIELDS = (
    "hostname",
    "chassis_sn",
    "number_of_intfs",
    "system_image",
    "image_type",
    "os",
    "uptime",
    "version",
    "compiled_date",
)


def export(results, path):
    with open(path, "x", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["device", "status", *FIELDS])
        for name, row in sorted(results.items()):
            data = row.result if not row.failed and isinstance(row.result, dict) else {}
            info = data.get("version")
            if not isinstance(info, dict):
                info = {}
            status = (
                "failed"
                if row.failed
                else "complete"
                if all(k in info for k in FIELDS)
                else "incomplete"
            )
            writer.writerow([name, status, *(info.get(k, "") for k in FIELDS)])


def main():

    from nornir import InitNornir

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.plugins.tasks.networking import netmiko_send_command

        results = nr.run(
            task=netmiko_send_command, command_string="show version", use_genie=True
        )
        path = datetime.now().strftime("devicereport-%Y%m%d-%H%M%S-%f.csv")
        export(results, path)
        print(path)


if __name__ == "__main__":
    main()
