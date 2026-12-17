"""Display switchport output."""

from pathlib import Path


def main():

    from nornir import InitNornir
    from nornir.plugins.functions.text import print_result

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.plugins.tasks.networking import netmiko_send_command

        results = nr.run(
            task=netmiko_send_command,
            command_string="show interface switchport",
            use_textfsm=False,
        )
        print_result(results)


if __name__ == "__main__":
    main()
