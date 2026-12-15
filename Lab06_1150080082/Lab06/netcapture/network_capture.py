import os
from scapy.all import sniff, IP, TCP, get_if_list

PORT = int(os.environ.get("LAB6_PORT", "8080"))

def find_loopback():
    for iface in get_if_list():
        if "loopback" in iface.lower():
            return iface
    raise RuntimeError("Khong tim thay card loopback (kiem tra Npcap).")

def show_packet(pkt):
    if pkt.haslayer(IP) and pkt.haslayer(TCP):
        ip = pkt[IP]
        tcp = pkt[TCP]
        print(f"{ip.src}:{tcp.sport} -> {ip.dst}:{tcp.dport} | Flags={tcp.flags} | Len={len(pkt)}")

def main():
    iface = find_loopback()
    print(f"Listening for local TCP {PORT} (30 seconds)...")
    sniff(
        iface=iface,
        filter=f"tcp port {PORT}",
        prn=show_packet,
        count=20,
        timeout=30,
        store=False,
    )

if __name__ == "__main__":
    main()
