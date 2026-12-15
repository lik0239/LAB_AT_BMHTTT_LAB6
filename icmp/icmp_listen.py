from pathlib import Path
from scapy.all import ICMP, IP, conf, sniff, wrpcap

OUTPUT = Path(__file__).resolve().parent / "icmp_original.pcap"


def find_loopback():
    for card in conf.ifaces.values():
        if "npf_loopback" in card.network_name.lower():
            return card
        if card.name == "lo":
            return card
    return None


def main():
    OUTPUT.unlink(missing_ok=True)
    loopback = find_loopback()
    if loopback is None:
        print("[LOI] Khong tim thay card loopback.")
        return

    print("Waiting for local ping...", flush=True)
    packets = sniff(iface=loopback, filter="icmp", count=6, timeout=30)

    requests = []
    for pkt in packets:
        if IP in pkt and ICMP in pkt:
            icmp = pkt[ICMP]
            print(f"{pkt[IP].src} -> {pkt[IP].dst} | Type={icmp.type} | ID={icmp.id} | Seq={icmp.seq}", flush=True)
            if icmp.type == 8:
                requests.append(pkt)

    if requests:
        wrpcap(str(OUTPUT), requests)
        print(f"Saved: {OUTPUT.name}")
    else:
        print("No echo request captured")


if __name__ == "__main__":
    main()
