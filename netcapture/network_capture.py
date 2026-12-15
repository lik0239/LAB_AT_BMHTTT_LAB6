from os import getenv
from scapy.all import IP, TCP, conf, sniff

PORT = int(getenv("LAB6_PORT", "8080"))


def find_loopback():
    for card in conf.ifaces.values():
        if "npf_loopback" in card.network_name.lower():
            return card
        if card.name == "lo":
            return card
    return None


def show_packet(pkt):
    if IP in pkt and TCP in pkt:
        ip = pkt[IP]
        tcp = pkt[TCP]
        print(f"{ip.src}:{tcp.sport} -> {ip.dst}:{tcp.dport} | Flags={tcp.flags} | Len={len(pkt)}", flush=True)


def main():
    loopback = find_loopback()
    if loopback is None:
        print("[LOI] Khong tim thay card loopback.")
        return

    print(f"Listening for local TCP {PORT} (30 seconds)...", flush=True)
    sniff(iface=loopback, filter=f"tcp port {PORT}", prn=show_packet, count=20, timeout=30)
    print("Capture finished.")


if __name__ == "__main__":
    main()
