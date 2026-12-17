import socket
import os

def clear():
    os.system('cls')

def scanner(ip, port_list):
    open_ports = []
    print(f"Scanning {ip}")
    for port in port_list:
        print(f"[*] Looking for Port:{port}...")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            if s.connect_ex((ip, port)) == 0:
                print(f"Port {port} is Open")
                open_ports.append(port)
    print("Scan Complete!")
    for i in open_ports:
        print(f"Open Ports of '{ip}' is/are ", end='')
        print(i, end=' ')


target = "testphp.vulnweb.com" #sample target
p = [80, 443, 8080, 8443, 22, 23 ,3389, 5900, 21, 25, 587, 110, 995, 143, 993, 53, 135] #list of targets

scanner(target, p)
