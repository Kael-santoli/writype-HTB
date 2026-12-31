# CincoDeTiburon — Hack The Box Sherlock (Network & Malware DFIR)

- **Categoría:** Sherlock (Blue Team / Network & Process Forensics)
- **Artefactos:** Captura de red `CincoDeTiburon.pcapng`, binario extraído `RobRunAimBot_stream30.exe`, artefacto cifrado `stash.bin` y stream TLS/TCP `stream37`
- **Herramientas:** Wireshark, `tshark`, `strings`, [`scripts/xor.py`](scripts/xor.py), [`scripts/parse_procs.py`](scripts/parse_procs.py)

---

## 1. Escenario

Análisis forense integral de una captura de tráfico de red (`.pcapng`) tras la ejecución de un supuesto "aimbot" malicioso en una estación Windows (`10.0.0.34`), rastreando su comunicación C2 hacia `10.0.0.6`, la recuperación de artefactos cifrados con XOR y la reconstrucción de telemetría de procesos desde flujos de red.

---

## 2. Metodología y Análisis

### 2.1. Extracción del payload desde tráfico TCP (`stream 30`)

Inspeccionando las transferencias en la captura `.pcapng` se extrae el ejecutable `RobRunAimBot_stream30.exe`. El análisis de cadenas (`strings`) revela llamadas a `VirtualProtect` (`KERNEL32.dll`), un User-Agent moderno (`Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:133.0) Gecko/20100101 Firefox/133.0`), la IP de control `10.0.0.6` y un bloque marcado como `PAYLOAD:`.

### 2.2. Decodificación de `stash.bin` mediante XOR ([`xor.py`](scripts/xor.py))

Al identificar la clave XOR repetitiva empleada por el artefacto (`H3sN0tC0mingH0m3`), se implementa un decodificador en Python:

```python
data = open("stash.bin", "rb").read()
key = b"H3sN0tC0mingH0m3"
out = bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))
print(out.decode("utf-8", "replace"))
```

Esto recupera íntegramente el texto oculto del usuario incluyendo notas personales y credenciales locales almacenadas para el instalador.

### 2.3. Análisis de `stream 37` y parseo binario de procesos ([`parse_procs.py`](scripts/parse_procs.py))

El flujo TCP 37 (`10.0.0.34:50402 -> 10.0.0.6:9876`) transporta negociación TLS con indicador `DOWNGRD` y certificado emitido para `mayert.kutch.bauch.io`. Para interpretar los mensajes binarios de telemetría tipo TLV (`tag-length-value`) encapsulados en la captura, se desarrolló `parse_procs.py`:

```bash
tshark -r CincoDeTiburon.pcapng -T fields -e frame.number -e data | python3 scripts/parse_procs.py
```

El script desempaqueta en little-endian cada registro (`PID` + campos `Proceso`, `Ruta`, `Comando`, `PPID`, `Usuario`) permitiendo reconstruir el árbol de ejecución capturado.

---

## 3. Indicadores de Compromiso (IOCs)

| Tipo | Indicador | Detalle |
| :--- | :--- | :--- |
| **Binario malicioso** | `RobRunAimBot_stream30.exe` | Extraído de flujo TCP; usa `VirtualProtect` |
| **Servidor C2 / Destino** | `10.0.0.6:9876` | Conexión desde víctima `10.0.0.34:50402` |
| **Certificado / Dominio** | `mayert.kutch.bauch.io` | Observado en flujo TLS 37 (`DOWNGRD`) |
| **Clave XOR** | `H3sN0tC0mingH0m3` | Utilizada sobre `stash.bin` |

---

## 4. Mitigación Recomendada

1. Bloquear ejecución de ejecutables no firmados descargados desde rutas de usuario y aplicar listas de control de aplicaciones (AppLocker / WDAC).
2. Aplicar segmentación de red y filtrado de tráfico saliente (*egress filtering*) hacia puertos no estándar como `9876/TCP`.
3. Educar y restringir herramientas de terceros no verificadas (cheats/aimbots) que actúan como vectores frecuentes de troyanos e infostealers.
