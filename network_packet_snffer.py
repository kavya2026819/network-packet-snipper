import tkinter as tk
from scapy.all import sniff, IP, TCP, UDP
import threading

# Function to analyze packets
def process_packet(packet):
    if packet.haslayer(IP):
        ip = packet[IP]
        src = ip.src
        dst = ip.dst

        if packet.haslayer(TCP):
            protocol = "TCP"
        elif packet.haslayer(UDP):
            protocol = "UDP"
        else:
            protocol = "OTHER"

        data = f"Source: {src}  -->  Destination: {dst}  | Protocol: {protocol}"

        # Display in GUI
        text_box.insert(tk.END, data + "\n")
        text_box.see(tk.END)

        # Save to file
        with open("packets_log.txt", "a") as f:
            f.write(data + "\n")


# Start sniffing in thread
def start_sniffing():
    thread = threading.Thread(target=lambda: sniff(prn=process_packet, store=False))
    thread.daemon = True
    thread.start()


# GUI Setup
window = tk.Tk()
window.title("Network Packet Sniffer")
window.geometry("800x500")

title = tk.Label(window, text="Network Packet Sniffer", font=("Arial", 18))
title.pack(pady=10)

btn = tk.Button(window, text="Start Sniffing", command=start_sniffing)
btn.pack(pady=10)

text_box = tk.Text(window)
text_box.pack(expand=True, fill="both")

window.mainloop()