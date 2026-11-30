import struct,sys
p=sys.argv[1] if len(sys.argv)>1 else "dist/packet-symphony.pcap"
b=open(p,"rb").read()
magic=b[:4]
if magic==bytes.fromhex("d4c3b2a1"): endian="<"
elif magic==bytes.fromhex("a1b2c3d4"): endian=">"
else: raise SystemExit("Unsupported PCAP magic")
off=24; times=[]
while off+16<=len(b):
 sec,usec,inc,orig=struct.unpack_from(endian+"IIII",b,off); off+=16
 if off+inc>len(b): break
 times.append(sec+usec/1e6); off+=inc
bits=[]
for a,c in zip(times,times[1:]): bits.append("1" if c-a>0.14 else "0")
print(bytes(int("".join(bits[i:i+8]),2) for i in range(0,len(bits)-7,8)).decode("ascii"))
