import os,struct,socket
from pathlib import Path
flag=os.environ.get("FLAG","nanoCTF{configure_NANOCTF_FLAG}")
out=Path("dist"); out.mkdir(exist_ok=True)
# Classic little-endian PCAP, Ethernet + IPv4 + UDP. Packet times encode bits in delta microseconds.
def checksum(data):
 if len(data)%2: data+=b"\0"
 s=sum(struct.unpack("!%dH"%(len(data)//2),data))
 while s>>16: s=(s&0xffff)+(s>>16)
 return (~s)&0xffff
packets=[]; t=1796000000; usec=0
bits="".join(f"{b:08b}" for b in flag.encode("ascii"))
for bit in bits:
 usec += 90000 if bit=="0" else 210000
 if usec>=1000000: t+=usec//1000000; usec%=1000000
 payload=b"heartbeat"
 udp=struct.pack("!HHHH",41000,41001,8+len(payload),0)+payload
 src=socket.inet_aton("192.0.2.10"); dst=socket.inet_aton("192.0.2.20")
 ip0=struct.pack("!BBHHHBBH4s4s",0x45,0,20+len(udp),0x1234,0,64,17,0,src,dst)
 ip=ip0[:10]+struct.pack("!H",checksum(ip0))+ip0[12:]
 eth=bytes.fromhex("0200000000010200000000020800")
 frame=eth+ip+udp
 packets.append((t,usec,frame))
# PCAP global header: magic, v2.4, snaplen, Ethernet link type
buf=bytearray(struct.pack("<IHHIIII",0xa1b2c3d4,2,4,0,0,65535,1))
for sec,us,frame in packets: buf+=struct.pack("<IIII",sec,us,len(frame),len(frame))+frame
(out/"packet-symphony.pcap").write_bytes(buf)
