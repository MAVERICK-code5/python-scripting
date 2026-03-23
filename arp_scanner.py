# Import required modules
# subprocess -> used to execute system commands
# platform -> detect operating system (Windows/Linux/Mac)
# re -> parse command output using regular expressions
import subprocess
import platform
import re


# Function to retrieve the ARP table from the system
def get_arp_table():

    # Detect the operating system
    os_type = platform.system().lower()

    # ARP command is same for Windows, Linux, and Mac
    if os_type == "windows":
        command = ["arp", "-a"]
    else:
        command = ["arp", "-a"]

    try:
        # Execute the ARP command using subprocess
        result = subprocess.run(
            command,
            stdout=subprocess.PIPE,  # Capture command output
            stderr=subprocess.PIPE,  # Capture error messages
            text=True                # Convert output into string format
        )
        return result.stdout

    # Handle errors if command fails
    except Exception as e:
        print("Error retrieving ARP table:", e)
        return None


# Function to parse ARP output and extract IP and MAC addresses
def parse_arp(output):
 
    pattern = r'(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F:-]{17})'

    # Find all matches in the ARP output
    matches = re.findall(pattern, output)

    return matches


# Function to display ARP entries in a formatted table
def display_results(entries):

    print("\nIP Address\t\tMAC Address")
    print("---------------------------------------------")

    # Loop through all entries and display them
    for ip, mac in entries:
        print(f"{ip}\t\t{mac}")

    print("\nTotal entries:", len(entries))


# Function to save ARP results to a file
def save_to_file(entries):

    # Open file in write mode
    with open("arp_results.txt", "w") as f:

        # Write each IP and MAC address pair
        for ip, mac in entries:
            f.write(f"{ip} {mac}\n")

    print("Results saved to arp_results.txt")


# Main program execution
def main():

    print("=== ARP Scanner ===")
    print("Scanning ARP table...\n")

    # Retrieve ARP table output
    output = get_arp_table()

    # If ARP table is successfully retrieved
    if output:

        # Parse the ARP output to extract IP-MAC mappings
        entries = parse_arp(output)

        # Display the results in table format
        display_results(entries)

        # Ask user if they want to save results
        save = input("\nSave results to file? (y/n): ")

        # Save results if user chooses yes
        if save.lower() == "y":
            save_to_file(entries)


# Execute program only when script is run directly
if __name__ == "__main__":
    main()