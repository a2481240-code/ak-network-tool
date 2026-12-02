import socket


def check_internet():

    try:
        socket.create_connection(("1.1.1.1", 53), timeout=3)
        return "Connected"

    except OSError:
        return "Not Connected"


def check_dns():

    try:
        ip = socket.gethostbyname("google.com")
        return f"DNS Working - IP Address: {ip}"

    except socket.gaierror:
        return "DNS Resolution Failed"

import socket


def check_internet():

    try:
        connection = socket.create_connection(
            ("www.google.com", 443),
            timeout=5
        )

        connection.close()

        return "Connected"

    except OSError:
        return "Not Connected"


def check_dns():

    try:
        ip = socket.gethostbyname("google.com")

        return f"DNS Working - IP Address: {ip}"

    except socket.gaierror:

        return "DNS Resolution Failed"


