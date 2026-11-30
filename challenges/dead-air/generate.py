import os, math, wave, struct
from pathlib import Path

flag = os.environ.get("FLAG", "nanoCTF{configure_NANOCTF_FLAG}")
out = Path("dist"); out.mkdir(exist_ok=True)
rate, bit_seconds = 22050, 0.16
samples = []
# Each bit is represented by one of two stable tones, visible as horizontal bars.
for byte in flag.encode("ascii"):
    for shift in range(7, -1, -1):
        bit = (byte >> shift) & 1
        freq = 1250 if bit else 650
        n = int(rate * bit_seconds)
        for i in range(n):
            envelope = min(1.0, i/180, (n-i)/180)
            samples.append(int(10500 * envelope * math.sin(2*math.pi*freq*i/rate)))
with wave.open(str(out/"dead-air.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
    w.writeframes(b"".join(struct.pack("<h", x) for x in samples))
