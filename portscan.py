import socket

def scan_ports(target_ip, ports, timeout=0.5):
    open_ports = []

    for port in ports:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)

        if sock.connect_ex((target_ip, port)) == 0:
            open_ports.append(port)

        sock.close()

    return open_ports
