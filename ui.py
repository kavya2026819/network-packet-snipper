import streamlit as st
from scapy.all import sniff, IP

st.title("Network Packet Sniffer")

def process_packet(packet):
    if packet.haslayer(IP):
        st.write({
            "Source": packet[IP].src,
            "Destination": packet[IP].dst,
            "Protocol": packet[IP].proto
        })

if st.button("Start Sniffing"):
    sniff(prn=process_packet, count=10)