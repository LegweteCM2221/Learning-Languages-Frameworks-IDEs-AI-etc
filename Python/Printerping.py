
import csv
import subprocess

Ipaddresess = [
    "192.168.10.126",
    "192.168.80.23",
    "192.168.3.20",
    "192.168.90.43",
    "192.168.3.22",
    "192.168.3.21",
    "192.168.2.146",
    "192.168.3.58",
    "192.168.2.253",
    "192.168.2.145",
    "192.168.50.50",
    "192.168.40.31",
    "192.168.10.36",
    "192.168.90.42",
    "192.168.2.212",
    "192.168.10.3",
    "192.168.3.24",
    "192.168.2.251",
    "192.168.3.26",
    "192.168.2.207",
    "192.168.2.99",
    "192.168.2.183",
    "192.168.30.122"
    "10.0.2.6"
]
#  
subprocess.run("cls", shell=True)

for ip_address in Ipaddresess:
    response = subprocess.run(["ping", "-n", "1", ip_address], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if response.returncode == 0:
        print(f"{ip_address} is reachable.")
    else:
        print(f"{ip_address} is not reachable.")

response = subprocess.run(["ping", "-n", "1", "10.0.2.6"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

if(response.returncode == 0):
    print(f"10.0.2.6 is reachable.")
else:
    print(f"10.0.2.6 is not reachable.")
