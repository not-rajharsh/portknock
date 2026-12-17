import socket

def scanner(host_name, port_list):
    open_ports = []
    ip = socket.gethostbyname(host_name)
    print(f"Scanning {ip}")
    for port in port_list:
        print(f"[*] Looking for Port:{port}...")
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1.0)
            if s.connect_ex((ip, port)) == 0:
                print(f"Port {port} is Open")
                open_ports.append(port)
    print("Scan Complete!")


target = "testphp.vulnweb.com" #sample target
p = [80, 443, 8080, 8443, 22, 23 ,3389, 5900, 21, 25, 587, 110, 995, 143, 993, 53, 135] #list of targets

scanner(target, p)
