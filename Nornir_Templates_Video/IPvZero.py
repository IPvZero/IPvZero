"""Render EIGRP locally before deploying with NAPALM."""

import argparse
from pathlib import Path


def apply_requested():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply", action="store_true", help="Send changes to the lab devices"
    )
    return parser.parse_args().apply


def basic_configuration(task, apply):
    from nornir.plugins.tasks import networking, text

    rendered = task.run(
        task=text.template_file,
        template="eigrp.j2",
        path=f"templates/{task.host['vendor']}",
    )
    if apply:
        task.run(
            task=networking.napalm_configure,
            replace=False,
            configuration=rendered.result,
        )
    return rendered.result


def main():
    apply = apply_requested()

    from nornir import InitNornir
    from nornir.plugins.functions.text import print_result

    if Path.cwd() != Path(__file__).resolve().parent:
        raise SystemExit(
            "Run from the lesson directory to select the right lab inventory."
        )
    with InitNornir(logging={"enabled": False}) as nr:
        print_result(nr.run(task=basic_configuration, apply=apply))


if __name__ == "__main__":
    main()
