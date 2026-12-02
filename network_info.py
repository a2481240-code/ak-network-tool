import socket
import subprocess
import ipaddress


def get_network_info():

    network_data = {}

    try:
        result = subprocess.run(
            ["ip", "-j", "addr"],
            capture_output=True,
            text=True,
            check=True
        )

        import json

        interfaces = json.loads(result.stdout)

        for interface in interfaces:

            interface_name = interface["ifname"]

            if interface_name == "lo":
                continue

            for address in interface.get("addr_info", []):

                if address["family"] == "inet":

                    ip_address = address["local"]
                    prefix = address["prefixlen"]

                    network = ipaddress.ip_interface(
                        f"{ip_address}/{prefix}"
                    )

                    network_data = {
                        "Interface": interface_name,
                        "Status": "UP" if "UP" in interface["flags"] else "DOWN",
                        "IP Address": ip_address,
                        "Subnet": str(network.network),
                        "Prefix Length": prefix
                    }

                    return network_data

        return {"Error": "No active IPv4 interface found"}

    except (subprocess.CalledProcessError, ValueError, KeyError):
        return {"Error": "Unable to detect network information"}


def display_network_info():

    data = get_network_info()

    print("\n" + "=" * 45)
    print("          NETWORK INFORMATION")
    print("=" * 45)

    for key, value in data.items():
        print(f"{key}: {value}")

def display_network_info():

    data = get_network_info()

    print("\n" + "=" * 45)
    print("          NETWORK INFORMATION")
    print("=" * 45)

    for key, value in data.items():
        print(f"{key}: {value}")

    print("Gateway:", get_gateway())
    print("DNS Servers:", ", ".join(get_dns_servers()))

def get_gateway():

    try:
        result = subprocess.run(
            ["ip", "route"],
            capture_output=True,
            text=True,
            check=True
        )

        for line in result.stdout.splitlines():

            parts = line.split()

            if parts and parts[0] == "default":
                return parts[2]

        return "Gateway not found"

    except subprocess.CalledProcessError:
        return "Gateway detection failed"


def get_dns_servers():

    dns_servers = []

    try:
        with open("/etc/resolv.conf", "r") as file:

            for line in file:

                parts = line.split()

                if parts and parts[0] == "nameserver":
                    dns_servers.append(parts[1])

        return dns_servers if dns_servers else ["DNS not found"]

    except OSError:
        return ["Unable to read DNS information"]
