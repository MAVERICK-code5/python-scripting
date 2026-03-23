# Import required modules
import subprocess   # subprocess -> run system commands like ping
import platform    # platform -> detect operating system (Windows/Linux/Mac)
import re       # re -> parse command output using regular expressions
import sys     # sys -> handle system level operations if needed
 

 # Function to ping a single host
def ping_host(host):
    os_type = platform.system().lower()
       
        # Windows uses -n for number of packets
    # Linux/Mac uses -c for number of packets
    if os_type == "windows":
        command = ["ping", "-n", "4", host]
    else:
        command = ["ping", "-c", "4", host]

    try:
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=10
        )

        output = result.stdout

        if result.returncode == 0:
            avg_time = extract_avg_time(output)
            return True, avg_time
        else:
            return False, None
    # Handle timeout error
    except subprocess.TimeoutExpired:
        return False, None


def extract_avg_time(output):
    match = re.search(r'Average = (\d+)ms', output)
    if match:
        return match.group(1) + " ms"

    match = re.search(r'avg[/=](\d+\.?\d*)', output)
    if match:
        return match.group(1) + " ms"

    return "Unknown"

# Function to scan multiple hosts
def scan_multiple_hosts(hosts):
    for host in hosts:
        reachable, avg_time = ping_host(host)

        print("\nHost:", host)

        if reachable:
            print("Status: Reachable")
            print("Average Time:", avg_time)
        else:
            print("Status: Unreachable")

# Main program execution
def main():
    print("=== Ping Scanner ===")

    choice = input("Ping single host? (y/n): ").lower()

    if choice == "y":
        host = input("Enter hostname or IP: ")
        reachable, avg_time = ping_host(host)

        print("\nHost:", host)

        if reachable:
            print("Status: Reachable")
            print("Average Time:", avg_time)
        else:
            print("Status: Unreachable")
  # Multiple host scan
    else:
        hosts = input("Enter hosts separated by space: ")
        host_list = hosts.split()
        scan_multiple_hosts(host_list)


if __name__ == "__main__":
    main()