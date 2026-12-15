from scapy.all import ARP, Ether, conf, srp
import requests


def get_vendor(mac):
    try:
        resp = requests.get(f"https://api.macvendors.com/{mac}", timeout=5)
        if resp.status_code == 200:
            return resp.text.strip()
        return f"HTTP {resp.status_code}"
    except requests.RequestException as err:
        return f"Loi tra cuu: {err}"


def main():
    try:
        iface, my_ip, gateway = conf.route.route("0.0.0.0")
        card = conf.ifaces.dev_from_networkname(iface)
    except (ValueError, OSError, KeyError):
        print("[LOI] Khong xac dinh duoc card mang hoac gateway.")
        return

    print("Card:", card.name)
    print("IP may:", my_ip)
    print("Gateway:", gateway)

    confirm = input("Xac nhan dung mang rieng duoc phep? (y/N): ").strip().lower()
    if confirm != "y":
        print("Da huy.")
        return

    pkt = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=gateway)
    ans, _ = srp(pkt, iface=iface, timeout=3, verbose=0)

    if not ans:
        print("No ARP reply")
        return

    for _, rcv in ans:
        ip = rcv[ARP].psrc
        mac = rcv[ARP].hwsrc
        print(f"ARP Reply: {ip} -> {mac}")
        lookup = input("Tra hang MAC? (y/N): ").strip().lower()
        if lookup == "y":
            print("Vendor:", get_vendor(mac))


if __name__ == "__main__":
    main()
