"""Run a comma-separated list of show commands."""

from pathlib import Path


def parse_commands(raw):
    commands = [c.strip() for c in raw.split(",") if c.strip()]
    if not commands or any(
        not c.lower().startswith("show ") or not c.isprintable() or "|" in c
        for c in commands
    ):
        raise ValueError("Enter show commands separated by commas")
    return commands


def main():

    from nornir import InitNornir
    from nornir.plugins.functions.text import print_result

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        from nornir.plugins.tasks.networking import netmiko_send_command

        for command in parse_commands(input("Show commands, separated by commas: ")):
            print_result(nr.run(task=netmiko_send_command, command_string=command))


if __name__ == "__main__":
    main()
