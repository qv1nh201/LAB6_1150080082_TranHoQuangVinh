import requests
from scapy.all import ARP, Ether, srp , conf

def get_vendor(mac):
    try:
        r = requests.get(f"https://api.macvendors.com/{mac}", timeout=5)
        return r.text.strip() if r.status_code == 200 else "Unknown"
    except Exception:
        return "Lookup failed"

def main():
    route = conf.route.route("0.0.0.0")
    iface, local_ip, gateway_ip = route[0], route[1], route[2]
    print(f"interface: {iface}")
    print(f"local IP: {local_ip}")
    print(f"gateway IP: {gateway_ip}")

    confirm = input("Xac nhan dung mang rieng va gateway nay? (y/n): ").strip().lower()
    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=gateway_ip)
    ans, _ = srp(pkt, iface=iface, timeout=3 , verbose=False)

    if not ans:
        print("No ARP reply")
        return
    for _, rcv in ans:
        mac = rcv.hwsrc
        print(f"ARP reply -> IP: {rcv.psrc} | MAC:{mac}")
        if lookup == "y":
            print(f"Vendor -> {get_vendor(mac)}")

if __name__ == "__main__":
    main()