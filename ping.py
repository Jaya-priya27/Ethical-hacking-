from scapy.all import IP, ICMP, sr1

def ping_host(target_ip):
    packet = IP(dst=target_ip) / ICMP()
    reply = sr1(packet, timeout=2, verbose=0)

    if reply:
        print(f"{target_ip} is alive")
    else:
        print(f"{target_ip} is down or not responding")

ping_host("216.198.79.65")
