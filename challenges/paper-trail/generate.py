import os
from pathlib import Path
flag=os.environ.get("FLAG","nanoCTF{configure_NANOCTF_FLAG}")
out=Path("dist"); out.mkdir(exist_ok=True)
def esc(s): return s.replace("\\","\\\\").replace("(","\\(").replace(")","\\)")
stream=b"BT /F1 18 Tf 72 740 Td (Quarterly Relay Maintenance Report) Tj /F1 11 Tf 0 -28 Td (All monitored systems reported nominal status.) Tj 0 -18 Td (This document was automatically generated for archival review.) Tj ET"
objs=[
 b"<< /Type /Catalog /Pages 2 0 R >>",
 b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
 b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
 b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
 b"<< /Length "+str(len(stream)).encode()+b" >>\nstream\n"+stream+b"\nendstream",
 b"<< /Title (Quarterly Relay Maintenance) /Author (Operations Archive) /Subject ("+esc(flag).encode()+b") /Creator (NanoCTF Document Export) >>"
]
pdf=bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n"); offsets=[0]
for i,obj in enumerate(objs,1):
 offsets.append(len(pdf)); pdf+=f"{i} 0 obj\n".encode()+obj+b"\nendobj\n"
xref=len(pdf); pdf+=f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode()
for off in offsets[1:]: pdf+=f"{off:010d} 00000 n \n".encode()
pdf+=f"trailer\n<< /Size {len(offsets)} /Root 1 0 R /Info 6 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode()
(out/"paper-trail.pdf").write_bytes(pdf)
