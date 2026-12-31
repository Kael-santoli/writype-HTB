import sys, struct, datetime

tipos = {2: "Proceso", 3: "Ruta", 4: "Comando", 5: "PPID", 7: "Usuario"}

for line in sys.stdin:
    parts = line.strip().split("\t")
    if len(parts) < 2 or not parts[1]:
        continue
    frame = parts[0]
    b = bytes.fromhex(parts[1].replace(":", ""))
    if len(b) < 12:
        continue
    if b[:4] != b"\x03\x00\x00\x00":
        print(f"=== Frame {frame} | Tipo distinto: {b[:4].hex()} ({len(b)} bytes) ===")
        continue
    pid = struct.unpack("<I", b[8:12])[0]
    print(f"=== Frame {frame} | PID: {pid} ===")
    i = 12
    while i + 4 <= len(b):
        t, l = struct.unpack("<HH", b[i:i+4])
        if t == 0 and l == 0:
            break
        val = b[i+4:i+4+l]
        if t == 5 and l == 4:
            print(f"  PPID: {struct.unpack('<I', val)[0]}")
        elif t == 9 and l == 8:
            ns = struct.unpack("<Q", val)[0]
            dt = datetime.datetime.fromtimestamp(ns // 1_000_000_000, tz=datetime.timezone.utc)
            print(f"  Inicio UTC: {dt.strftime('%Y-%m-%d %H:%M:%S')}")
        elif t in tipos:
            texto = val.replace(b"\x00", b" ").decode("utf-8", errors="ignore").strip()
            print(f"  {tipos[t]}: {texto}")
        i += 4 + ((l + 3) & ~3)
