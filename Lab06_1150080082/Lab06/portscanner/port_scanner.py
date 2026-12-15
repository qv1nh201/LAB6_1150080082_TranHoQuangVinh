import os
import socket

HOST = "127.0.0.1"
LAB6_PORT = int(os.environ.get("LAB6_PORT", "8080"))
PORTS = [80, 443, LAB6_PORT]

def check_port(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(3)
        try:
            s.connect((HOST, port))
            return "OPEN"
        except ConnectionRefusedError:
            return "CLOSED (refused)"
        except Exception as e:
            return f"UNKNOWN ({type(e).__name__})"

if __name__ == "__main__":
    for p in PORTS:
        print(f"{HOST}:{p} -> {check_port(p)}")