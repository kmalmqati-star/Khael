network_tools.py
import socket
import platform
import argparse


def network_check(host, port):
    print("OpenIT Toolkit v1.0")
    print("System:", platform.system())
    print("Target:", host)

    try:
        ip = socket.gethostbyname(host)
        print("DNS: OK")
        print("IP Address:", ip)
    except OSError as error:
        print("DNS Error:", error)
        return

    try:
        with socket.create_connection(
            (host, port), timeout=5
        ):
            print("Connection: Successful")
    except OSError as error:
        print("Connection Error:", error)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="OpenIT Network Diagnostics"
    )
    parser.add_argument(
        "--host", default="example.com"
    )
    parser.add_argument(
        "--port", type=int, default=443
    )
    args = parser.parse_args()
    network_check(args.host, args.port)
