import os
import socket
import platform
import getpass
import sys


def get_system_info():

    system_data = {
        "Hostname": socket.gethostname(),
        "Username": getpass.getuser(),
        "Operating System": platform.system(),
        "OS Version": platform.release(),
        "Architecture": platform.machine(),
        "Python Version": sys.version.split()[0],
        "Current Directory": os.getcwd()
    }

    print("\n" + "=" * 45)
    print("          SYSTEM INFORMATION")
    print("=" * 45)

    for key, value in system_data.items():
        print(f"{key}: {value}")

    return system_data

