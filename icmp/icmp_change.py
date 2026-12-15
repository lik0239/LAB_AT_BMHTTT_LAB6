from pathlib import Path
from scapy.all import ICMP, IP, Raw, rdpcap

INPUT = Path(__file__).resolve().parent / "icmp_original.pcap"

if INPUT.is_file():
    pkts = rdpcap(str(INPUT))
    if pkts:
        original = pkts[0]
        source = INPUT.name
    else:
        original = IP(src="127.0.0.1", dst="127.0.0.1") / ICMP(type=8, id=1, seq=1) / Raw(load=b"LAB6")
        source = "offline (RAM)"
else:
    original = IP(src="127.0.0.1", dst="127.0.0.1") / ICMP(type=8, id=1, seq=1) / Raw(load=b"LAB6")
    source = "offline (RAM)"

old_payload = bytes(original[Raw].load) if Raw in original else b""
modified = original.copy()
if Raw in modified:
    modified[Raw].load = b"LAB6_MODIFIED"
else:
    modified = modified / Raw(load=b"LAB6_MODIFIED")

del modified[IP].len
del modified[IP].chksum
del modified[ICMP].chksum
modified = IP(bytes(modified[IP]))

print("Source:", source)
print(f"Payload truoc ({len(old_payload)} byte):", old_payload)
new_payload = bytes(modified[Raw].load)
print(f"Payload sau ({len(new_payload)} byte):", new_payload)
print("IP len:", modified[IP].len, "| IP chksum:", hex(modified[IP].chksum), "| ICMP chksum:", hex(modified[ICMP].chksum))
modified.show()
