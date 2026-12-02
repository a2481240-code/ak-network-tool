from datetime import datetime

from system_info import get_system_info
from network_info import get_network_info, get_gateway, get_dns_servers
from connectivity import check_internet, check_dns


def generate_report():

    system = get_system_info()
    network = get_network_info()

    report_data = []

    report_data.append("AK NETWORK TOOL 2.0")
    report_data.append("=" * 45)

    report_data.append("\nREPORT DATE: " + str(datetime.now()))

    report_data.append("\nSYSTEM INFORMATION")
    for key, value in system.items():
        report_data.append(f"{key}: {value}")

    report_data.append("\nNETWORK INFORMATION")
    for key, value in network.items():
        report_data.append(f"{key}: {value}")

    report_data.append(f"Gateway: {get_gateway()}")
    report_data.append(f"DNS Servers: {', '.join(get_dns_servers())}")

    report_data.append("\nCONNECTIVITY INFORMATION")
    report_data.append(f"Internet: {check_internet()}")
    report_data.append(f"DNS: {check_dns()}")

    return "\n".join(report_data)


def save_report():

    report = generate_report()

    filename = "reports/network_report.txt"

    with open(filename, "w") as file:
        file.write(report)

    print("\nReport saved successfully!")
    print("File location:", filename)

