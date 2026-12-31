# Hack The Box Writeups & Security Projects

Repositorio técnico de documentación, metodologías y scripts de **Kael-santoli** enfocado en laboratorios de Hack The Box (Máquinas y Sherlocks DFIR) y futuros proyectos de ciberseguridad.

> **Aviso de cumplimiento HTB:** Este repositorio contiene únicamente documentación y scripts propios de laboratorios **retirados / Starting Point / Sherlocks permitidos**, sin incluir flags, hashes de acceso ni archivos VPN.

## Índice de Máquinas

| Nombre | Categoría | Sistema | Estado | Documentación |
| :--- | :--- | :--- | :--- | :--- |
| Archetype | Starting Point | Windows | Resuelta | [archetype](machines/starting-point/archetype/README.md) |

## Índice de Sherlocks (Blue Team / DFIR)

| Nombre | Enfoque | Herramientas | Estado | Documentación |
| :--- | :--- | :--- | :--- | :--- |
| Brutus | Análisis de logs (`auth.log`, `wtmp`) | Python (`utmp.py`) | Resuelto | [brutus](sherlocks/brutus/README.md) |
| CincoDeTiburon | Análisis de red / XOR (`pcapng`) | Python (`xor.py`, `parse_procs.py`) | Resuelto | [cincodetiburon](sherlocks/cincodetiburon/README.md) |

## Flujo rápido para documentar un nuevo laboratorio

```bash
./new_lab.sh machine <nombre>
./new_lab.sh sherlock <nombre>
./new_lab.sh project <nombre>
```
