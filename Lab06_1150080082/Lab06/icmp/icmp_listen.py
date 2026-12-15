from pathlib import Path
from scapy.all import sniff, IP, ICMP, get_if_list, wrpcap

OUTPUT = Path(__file__).resolve().parent / "icmp_original.pcap"

def find_loopback():
    for iface in get_if_list():
        if "loopback" in iface.lower():
            return iface
    raise RuntimeError("Khong tim thay card loopback.")

def main():
    if OUTPUT.exists():
        OUTPUT.unlink()

    iface = find_loopback()
    captured_req = []

    def handle(pkt):
        if pkt.haslayer(IP) and pkt.haslayer(ICMP):
            icmp = pkt[ICMP]
            print(f"{pkt[IP].src} -> {pkt[IP].dst} | Type={icmp.type} | ID={icmp.id} | Seq={icmp.seq}")
            if icmp.type == 8 and not captured_req:
                captured_req.append(pkt)

    print("Waiting for local ping (30 seconds)...")
    sniff(iface=iface, filter="icmp", prn=handle, count=6, timeout=30, store=False)

    if captured_req:
        wrpcap(str(OUTPUT), captured_req[0])
        print(f"Saved: {OUTPUT.name}")
    else:
        print("No echo request captured")

if __name__ == "__main__":
    main()