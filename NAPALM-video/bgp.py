"""Compare IOS and EOS responses to get_bgp_neighbors."""

import json
import os


def main():
    from napalm import get_network_driver

    username = os.environ["LAB_USERNAME"]
    password = os.environ["LAB_PASSWORD"]
    for platform, switches in [("ios", range(2, 6)), ("eos", range(6, 9))]:
        driver = get_network_driver(platform)
        for number in switches:
            name = f"SWITCH{number}"
            print(name)
            with driver(name, username, password) as device:
                print(json.dumps(device.get_bgp_neighbors(), indent=4))


if __name__ == "__main__":
    main()
