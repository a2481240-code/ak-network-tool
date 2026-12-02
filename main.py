from report import save_report
from system_info import get_system_info
from network_info import display_network_info
from connectivity import check_internet, check_dns


def main():

    while True:

        print("\n" + "=" * 45)
        print("          AK NETWORK TOOL 2.0")
        print("=" * 45)

        print("[1] System Information")
        print("[2] Network Information")
        print("[3] Internet Connectivity")
        print("[4] DNS Resolution") 
        print("[5] Generate Network Report")
        print("[0] Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            get_system_info()

        elif choice == "2":
            display_network_info()

        elif choice == "3":
            print("\nInternet Status:", check_internet())

        elif choice == "4":
            print("\nDNS Status:", check_dns())
        elif choice == "5":
            save_report()

        elif choice == "0":
            print("\nThank you for using AK Network Tool!")
            break

        else:
            print("\nInvalid choice! Please try again.")


if __name__ == "__main__":
    main()

