#!/usr/bin/env python3
# -*- coding: utf-8 -*-

###################
#    This file implements statistics report for pcap analysis
#    Copyright (C) 2026  Maurice Lambert

#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as published by
#    the Free Software Foundation, either version 3 of the License, or
#    (at your option) any later version.

#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU General Public License for more details.

#    You should have received a copy of the GNU General Public License
#    along with this program.  If not, see <https://www.gnu.org/licenses/>.
##################

from collections import Counter
from scapy.all import rdpcap, IP, TCP, bind_layers
from scapy.layers.http import HTTPRequest, HTTPResponse, HTTP
from scapy.layers.smb2 import SMB2_Tree_Connect_Request, SMB2_Create_Request

RESET = "\033[0m"
BOLD = "\033[1m"

RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
CYAN = "\033[96m"
WHITE = "\033[97m"
GRAY = "\033[90m"
MAGENTA = "\033[95m"

def title(text):
    print(f"\n{CYAN}{BOLD}{'═' * 65}")
    print(f"  {text}")
    print(f"{'═' * 65}{RESET}")

def section(text):
    print(f"\n{BLUE}{BOLD}┌── {text}{RESET}")

def stat(label, value, color=WHITE):
    print(f"  {GRAY}│{RESET} {label:<40} {color}{BOLD}{value}{RESET}")

def table(title_text, counter, label, limit=10, color=CYAN):
    section(title_text)
    if not counter:
        print(f"  {GRAY}│  No data{RESET}")
        return
    print(f"  {GRAY}│{RESET} {'#':<4} {label:<43} {'COUNT':>8}")
    print(f"  {GRAY}│ {'─' * 59}{RESET}")
    for i, (key, value) in enumerate(counter.most_common(limit), 1):
        print(
            f"  {GRAY}│{RESET} "
            f"{color}{i:<4}{RESET} "
            f"{str(key):<43} "
            f"{WHITE}{BOLD}{value:>8}{RESET}"
        )

def decode_value(value):
    if value is None:
        return ""

    if isinstance(value, bytes):
        try:
            return value.decode("utf-8").strip("\x00")
        except UnicodeDecodeError:
            try:
                return value.decode("utf-16le").strip("\x00")
            except UnicodeDecodeError:
                return value.hex()

    return str(value)

title("NETWORK INCIDENT RESPONSE - PCAP REPORT")
title("1. IP TRAFFIC ANALYSIS")


ip_source = Counter()
ip_destination = Counter()
tcp_source = Counter()
tcp_destination = Counter()
tcp_communications = Counter()
tcp_communication_sizes = Counter()
tcp_close_by_ip_source = Counter()
tcp_close = Counter()
tcp_deny = Counter()

http_request = Counter()
http_status_codes = Counter()
smb_files = Counter()
smb_UNC = Counter()

just_syn = []
http_bodies = {}
connections_content = []

HTTP_PORTS = [222, 8000, 8080, 8888, 8088, 8808, 5000, 3000]
for port in HTTP_PORTS:
    bind_layers(TCP, HTTP, dport=port)
    bind_layers(TCP, HTTP, sport=port)

for packet in rdpcap("236-XLMRat.pcap"):
    if packet.haslayer(IP):
        ip_source[packet[IP].src] += 1
        ip_destination[packet[IP].dst] += 1
    if packet.haslayer(TCP):
        if packet[TCP].flags == "S":
            tcp_source[packet[IP].src] += 1
            just_syn.append((packet[IP].src, packet[IP].dst, packet[TCP].dport))
        elif packet[TCP].flags == "SA":
            tcp_destination[f'{packet[IP].src}:{packet[TCP].sport}'] += 1
            tcp_communications[f'{packet[IP].dst} -> {packet[IP].src}:{packet[TCP].sport}'] += 1
            if (packet[IP].dst, packet[IP].src, packet[TCP].sport) in just_syn:
                just_syn.remove((packet[IP].dst, packet[IP].src, packet[TCP].sport))
        elif packet[TCP].flags == "R":
            tcp_close[f'{packet[IP].dst} -> {packet[IP].src}:{packet[TCP].sport}'] += 1
            tcp_close_by_ip_source[packet[IP].dst] += 1
        elif packet[TCP].payload:
            dst_to_src = f'{packet[IP].dst} -> {packet[IP].src}:{packet[TCP].sport}'
            src_to_dst = f'{packet[IP].src} -> {packet[IP].dst}:{packet[TCP].dport}'
            if dst_to_src in tcp_communications:
                tcp_communication_sizes[dst_to_src] += len(packet[TCP].payload)
            elif src_to_dst in tcp_communications:
                tcp_communication_sizes[src_to_dst] += len(packet[TCP].payload)
            if (packet[IP].src, packet[IP].dst, packet[TCP].dport) in connections_content:
                http_bodies[(packet[IP].src, packet[IP].dst, packet[TCP].dport)] += bytes(packet[TCP].payload)
            # else:
                # print(f'{dst_to_src!r} and {src_to_dst!r} not in {list(tcp_communications.keys())}')
                # raise ValueError(f'{dst_to_src!r} and {src_to_dst!r} not in {list(tcp_communications.keys())}')

        if packet.haslayer(HTTPRequest):
            req = packet[HTTPRequest]
            host = decode_value(req.Host)
            path = decode_value(req.Path)
            method = decode_value(req.Method)
            http_request[method + " " + host + path] += 1
            if (packet[IP].dst, packet[IP].src, packet[TCP].sport) in connections_content:
                connections_content.remove((packet[IP].dst, packet[IP].src, packet[TCP].sport))
        elif packet.haslayer(HTTPResponse):
            response = packet[HTTPResponse]
            status = decode_value(response.Status_Code)
            reason = decode_value(response.Reason_Phrase)
            http_bodies[(packet[IP].src, packet[IP].dst, packet[TCP].dport)] = bytes(response.payload)
            http_status_codes[status] += 1
            connections_content.append((packet[IP].src, packet[IP].dst, packet[TCP].dport)) 

        if packet.haslayer(SMB2_Tree_Connect_Request):
            req = packet[SMB2_Tree_Connect_Request]
            path = decode_value(req.Path)
            smb_UNC[path] += 1
        elif packet.haslayer(SMB2_Create_Request):
            req = packet[SMB2_Create_Request]
            for field_name, field_value in req.Buffer:
                if field_name == "Name":
                    smb_files[field_value] += 1

for packet in just_syn:
    tcp_deny[f'{packet[0]} -> {packet[1]}:{packet[2]}'] += 1

table("TOP IP SOURCES", ip_source, "SOURCE IP", 10, GREEN)
table("TOP IP DESTINATIONS", ip_destination, "DESTINATION IP", 10, YELLOW)

title("2. TCP CONNECTION ANALYSIS")
table("TCP SYN - CONNECTION ATTEMPTS", tcp_source, "SOURCE IP", 15, CYAN)
table("TCP SYN-ACK - RESPONSIVE PORTS", tcp_destination, "IP:PORT", 15, GREEN)
table("TCP COMMUNICATIONS", tcp_communications, "COMMUNICATION", 20, GREEN)
table("TCP COMMUNICATION SIZES", tcp_communication_sizes, "SIZE", 20, GREEN)
table("SOURCE IP - TCP RESET EVENTS", tcp_close_by_ip_source, "IP SOURCE", 15, RED)
table("TCP RESET EVENTS", tcp_close, "COMMUNICATION", 15, RED)
table("TCP SYN WITHOUT OBSERVED RESPONSE", tcp_deny, "SOURCE -> DESTINATION:PORT", 20, YELLOW)

title("3. HTTP ANALYSIS")
table("HTTP REQUESTS", http_request, "REQUEST", 30, GREEN)
table("HTTP RESPONSES", http_status_codes, "RESPONSE", 30, GREEN)

title("5. SMBv2 ANALYSIS")
table("SMB UNIVERSAL NAMING CONVENTION", smb_UNC, "UNC", 30, GREEN)
table("SMB FILES", smb_files, "FILE", 30, GREEN)

title("4. INCIDENT RESPONSE SUMMARY")

total_syn = sum(tcp_source.values())
total_synack = sum(tcp_destination.values())
total_rst = sum(tcp_close.values())
total_deny = sum(tcp_deny.values())

stat("Unique source IP addresses", len(ip_source), CYAN)
stat("Unique destination IP addresses", len(ip_destination), CYAN)

stat("Total SYN attempts", total_syn, YELLOW)
stat("Total SYN-ACK responses", total_synack, GREEN)
stat("Total RST events", total_rst, RED)
stat("SYN without observed response", total_deny, YELLOW)

stat("Identified TCP communications", len(tcp_communications), GREEN)

title("END OF ANALYSIS")
print(f"{GREEN}{BOLD}  PCAP analysis completed.{RESET}\n")

for content in http_bodies.values():
    print(content.decode('latin1'))
