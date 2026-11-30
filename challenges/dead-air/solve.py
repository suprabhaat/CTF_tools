import wave, struct, math, sys
p = sys.argv[1] if len(sys.argv)>1 else "dist/dead-air.wav"
with wave.open(p,"rb") as w:
    rate=w.getframerate(); raw=w.readframes(w.getnframes())
x=[v[0] for v in struct.iter_unpack("<h",raw)]
bit_n=int(rate*0.16); bits=[]
for start in range(0,len(x)-bit_n+1,bit_n):
    frame=x[start+200:start+bit_n-200]
    crossings=sum(1 for a,b in zip(frame,frame[1:]) if a<=0<b)
    freq=crossings*rate/(2*len(frame))
    bits.append("1" if freq>950 else "0")
data=bytes(int("".join(bits[i:i+8]),2) for i in range(0,len(bits),8))
print(data.decode("ascii"))
