import socket

def recent(port):
    with open("recents.txt", 'a') as fh:
        fh.write(port)

def scanner(host):
    ip = socket.gethostbyname(host)

    print(f"[*] Looking for Port:{port}...")
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        if s.connect_ex((ip, port)) == 0:
            print(f"Port {port} is Open")

#target = "testphp.vulnweb.com" #sample target
#p = [80, 443, 8080, 8443, 22, 23 ,3389, 5900, 21, 25, 587, 110, 995, 143, 993, 53, 135] #list of targets

print("====================================================")
with open('recents.txt', 'r') as fh:
    recent_ips = fh.readlines()
    print("Recently Used IPs...")
    for i in recent_ips:
        i = i.rstrip('\n')
        print(i)
target = input("Enter the Target Domain name or IP address:")
temp = target + '\n'
recent(temp)
while True:
    print("====================================================")
    print("                     PORT-KNOCK                    ")
    print("____________________________________________________")
    print("1. SCAN THE HOST FOR OPEN PORTS. ")
    print("2. SEARCH FOR A SPECIFIC PORTS FOR THE HOST. ")
    print("3. Exit")
    ch = int(input("Enter your choice:"))
    if ch == 1:
        r = input("Enter the Range for the port scanning (else press enter for all 0 to 65535 ports):")
        if r:
            for port in range(int(r)+1):
                scanner(target)
            print("Scan Complete!")
        else:
            for port in range(65536):
                scanner(target)
            print("Scan Complete!")

    elif ch == 2:
        ports = []
        print("Enter port (to cancel inputing / when you are done) enter 'x' or any string:")
        while True:
            try:
                p = int(input("->"))
                if p not in ports:
                    ports.append(p)

            except ValueError:
                print("Your Entered Ports are - ", ports)
                break

        for port in ports:
            scanner(target)

    elif ch == 3:
        print("Breaking the loop.... Exiting")
        break
