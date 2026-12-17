"""Collect facts, interfaces and the ARP table."""

from pathlib import Path


def main():

    from nornir import InitNornir
    from nornir.plugins.functions.text import print_result

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.plugins.tasks.networking import napalm_get

        print_result(
            nr.run(task=napalm_get, getters=["facts", "interfaces", "arp_table"])
        )


if __name__ == "__main__":
    main()
