ports = {22: "SSH", 53: "DNS", 80: "HTTP", 443: "HTTPS", 3389: "RDP"}

for port in ports:
    print("Port", port, "->", ports[port])
