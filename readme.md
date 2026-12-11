
### Network Discovery & Port Scanner

This tool is a network discovery and port scanning tool developed in Python using Scapy. It combines TCP SYN, UDP, and XMAS scanning techniques for port analysis.

Nmap was used as a technical reference throughout development, helping explore scanning techniques, understand network responses, and compare different approaches to port scanning.

## Features

- **TCP SYN Scan:** analyze ports using TCP SYN packets.
- **UDP Scan:** investigate ports using UDP packets.
- **XMAS Scan:** analyze ports using TCP packets with FIN, PSH, and URG flags.
- **Target Input:** support for IP addresses, domains, and URLs.
- **Port Selection:** scan specific ports or custom port ranges.

## Technologies

- Python 3
- Scapy

## Installation

Clone the repository:

```
git clone https://github.com/mariabeinar/scapy-network-scanner
```

Navigate to the project directory:

```
cd scapy-network-scanner
```

Install the dependencies:

```
pip install -r requirements.txt
```

## Usage

Run the application with the required privileges for packet transmission and capture:

```
sudo python3 main.py
```



bash
pip install -r requirements.txt

## Usage

Run the application with the required privileges for packet transmission and capture:

```bash
sudo python3 main.py
```

Follow the interactive menu to select the desired scanning technique, specify the target, and configure the ports to be analyzed.

## Learning Objectives

This project was developed as a hands-on learning experience focused on:

- Understanding TCP/IP protocols and network communication.
- Learning packet creation, transmission, and analysis with Scapy.
- Exploring different port scanning techniques.
- Implementing host discovery mechanisms.
- Improving Python programming and modular code organization.
- Developing practical cybersecurity and network reconnaissance skills.
- Studying existing network scanning tools, such as Nmap, as technical references.

## Future Improvements

The following features are planned for future versions:

- [ ] **Ping Sweep:** implement ICMP-based host discovery to identify active devices within a specified network range.
- [ ] **IPv6 Support:** extend target validation and scanning capabilities to IPv6 addresses and networks.
- [ ] **URL Validation:** improve URL parsing and validation, including scheme, hostname, and port extraction.
- [ ] **URL Port Handling:** automatically identify and use explicitly specified ports in URLs when preparing scanning targets.
- [ ] **TCP Timestamp Filtering:** explore TCP timestamp options in SYN scan responses as an additional packet analysis mechanism.
- [ ] **Improved Host Discovery:** expand Ping Sweep with additional discovery methods, such as ARP scanning.
- [ ] **Service Detection:** identify services and protocols running on open ports.
- [ ] **Banner Grabbing:** collect service banners to obtain additional information about detected services.
- [ ] **Performance Optimization:** improve scanning speed through packet batching, timeout adjustments, and retry configuration.
- [ ] **Scan Results Export:** support exporting scan results to CSV and JSON files.
- [ ] **Additional Scan Information:** provide more detailed classifications of open, closed, and filtered ports.

## References

- [Scapy Documentation](https://scapy.readthedocs.io/)
- [Nmap Documentation](https://nmap.org/book/man.html)
- [Python Documentation](https://docs.python.org/3/)

## Disclaimer
This Scapy Network Scanner was developed for educational purposes and cybersecurity learning. It should only be used on networks and systems owned by the user or where explicit authorization for testing has been granted.
