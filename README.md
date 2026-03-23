# Network Scanning Automation

## Project Description

This project automates common network reconnaissance tasks using Python.

Three scanning tools are implemented:

1. Ping Scanner
2. ARP Scanner
3. Nmap Scanner

These tools execute system networking commands and parse their outputs using Python.

The project demonstrates:

- Network scanning techniques
- Python subprocess usage
- Output parsing using regex
- Cross-platform scripting


---

## Requirements

Python 3.6+

Nmap installed on system

Ping and ARP commands (built-in)


---

## Install Nmap

Windows:
Download from https://nmap.org/download.html

Linux:

sudo apt install nmap

Mac:

brew install nmap


Check installation:

nmap --version


---

## How to Run

Clone repository

# commands
 python ping_scanner.py
 python nmap_scanner.py
 python arp_scanner.py