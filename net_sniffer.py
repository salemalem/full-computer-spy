import logging
from collections import deque
from scapy.all import sniff, IP

log = logging.getLogger("network")
net_buffer = deque(maxlen=10_000)

def process_packet(pkt):
    info = {
        "time": pkt.time,
        "src_ip": pkt[IP].src if IP in pkt else None,
        "dst_ip": pkt[IP].dst if IP in pkt else None,
        "proto": pkt.lastlayer().name,
        "len": len(pkt),
    }
    net_buffer.append(info)

def start_sniff(interface=None):
    log.info(f"Sniffing on {interface or 'any'}")
    sniff(iface=interface, prn=process_packet, store=False)  # blocks
