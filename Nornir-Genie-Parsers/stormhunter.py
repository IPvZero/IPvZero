"""Flag cumulative broadcast counts for investigation. A count alone cannot prove a storm."""

from pathlib import Path


def inspect_counts(interfaces):
    if not isinstance(interfaces, dict) or not interfaces:
        raise ValueError("Expected structured Genie interface data")
    for name, info in interfaces.items():
        try:
            count = int(info["counters"]["in_broadcast_pkts"])
        except (TypeError, KeyError, ValueError):
            yield name, "counter unavailable"
            continue
        if count >= 1500:
            yield name, f"{count} broadcasts. Compare a later sample to measure rate."


def main():

    from nornir import InitNornir

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.plugins.tasks.networking import netmiko_send_command

        results = nr.run(
            task=netmiko_send_command, command_string="show interfaces", use_genie=True
        )
        for host, row in results.items():
            if row.failed:
                print(host, "collection failed")
                continue
            for interface, message in inspect_counts(row.result):
                print(host, interface, message)


if __name__ == "__main__":
    main()
