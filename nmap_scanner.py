# Import required modules
# subprocess -> used to run Nmap command from Python
# sys -> used for exiting the program if Nmap is not installed
import subprocess
import sys


# Function to check whether Nmap is installed on the system
def check_nmap():
    try:
        subprocess.run(["nmap", "-V"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return True
    except FileNotFoundError:
        return False


# Function to execute different types of Nmap scans
def run_scan(target, option):

    # Select scan type based on user input
    if option == "1":
        command = ["nmap", "-sn", target]   # Host discovery scan

    elif option == "2":
        command = ["nmap", target]          # Default port scan (1–1000)

    elif option == "3":
        ports = input("Enter port range (example 1-1000): ")
        command = ["nmap", "-p", ports, target]   # Custom port range scan

    elif option == "4":
        command = ["nmap", "-sV", target]   # Service version detection

    elif option == "5":
        command = ["nmap", "-O", target]    # OS detection scan

    else:
        print("Invalid choice")
        return

    try:
        # Execute the selected Nmap scan
        print("\nScanning... Please wait\n")

        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=120
        )

        # Display scan results
        print("Scan completed\n")
        print(result.stdout)

        # Option to save scan results to a file
        save = input("Save results to file? (y/n): ")

        if save.lower() == "y":
            with open("nmap_results.txt", "w") as f:
                f.write(result.stdout)

            print("Results saved to nmap_results.txt")

    except subprocess.TimeoutExpired:
        print("Scan timed out")


# Main program execution
def main():

    print("=== Nmap Scanner ===")

    # Check if Nmap is installed before running scans
    if not check_nmap():
        print("Nmap is NOT installed.")
        sys.exit()

    print("Nmap is installed")

    # Take target IP address or network range from user
    target = input("Enter target IP or network: ")

    # Display available scan options
    print("\nSelect scan type")
    print("1. Basic Host Discovery (-sn)")
    print("2. Port Scan (1-1000)")
    print("3. Custom Port Range")
    print("4. Service Version Detection (-sV)")
    print("5. OS Detection (-O)")

    option = input("Enter choice: ")

    # Run the selected scan
    run_scan(target, option)


# Run main function when script is executed directly
if __name__ == "__main__":
    main()