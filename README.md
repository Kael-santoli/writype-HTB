# writype-HTB — Writeups & DFIR Analysis

Repositorio técnico de **Kael-santoli (lymax1337)** con documentación reproducible de máquinas y Sherlocks de **Hack The Box**, scripts propios en Python y medidas de mitigación.

> **Nota ética:** Se documentan únicamente máquinas de **Starting Point / retiradas** y **Sherlocks** con foco educativo y metodológico. No se publican flags, archivos `.ovpn` ni binarios maliciosos.

---

## Máquinas (Red Team)

| Máquina | Categoría | OS | Vectores Clave | Writeup |
| :--- | :--- | :--- | :--- | :--- |
| **Archetype** | Starting Point | Windows | SMB, `prod.dtsConfig`, MSSQL `xp_cmdshell`, Impacket `psexec` | [Ver writeup](machines/starting-point/archetype/README.md) |

## Sherlocks (Blue Team / DFIR)

| Sherlock | Disciplina | Artefactos | Herramientas / Scripts | Writeup |
| :--- | :--- | :--- | :--- | :--- |
| **Brutus** | Linux Log Forensics | `auth.log`, `wtmp` | `grep`, [`utmp.py`](sherlocks/brutus/scripts/utmp.py) | [Ver writeup](sherlocks/brutus/README.md) |
| **CincoDeTiburon** | Network & Malware DFIR | `.pcapng`, `stash.bin`, `stream37` | Wireshark, `tshark`, [`xor.py`](sherlocks/cincodetiburon/scripts/xor.py), [`parse_procs.py`](sherlocks/cincodetiburon/scripts/parse_procs.py) | [Ver writeup](sherlocks/cincodetiburon/README.md) |

---

## Crear un nuevo laboratorio

```bash
./new_lab.sh machine <nombre>
./new_lab.sh sherlock <nombre>
./new_lab.sh project <nombre>
```
