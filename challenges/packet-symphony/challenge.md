# Packet Symphony

**Category:** Misc / Network Forensics  
**Difficulty:** Hard  
**Points:** 400  
**File:** `packet-symphony.pcap`

A network sensor captured a quiet UDP exchange between two hosts. The payloads look identical, but the sender's cadence carries the message.

**Intended solve:** Inspect packet timestamps in Wireshark or Scapy. Measure the time delta between consecutive packets. Short gaps represent 0 and long gaps represent 1. Read bits in capture order, grouping them into 8-bit bytes.

**Tools:** Wireshark, tshark, or Scapy.
