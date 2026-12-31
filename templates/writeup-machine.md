# [Nombre de la Máquina] - Hack The Box

- **Categoría:** Starting Point / Easy / Medium / Hard
- **Sistema Operativo:** Linux / Windows
- **IP objetivo:** `10.10.x.x`
- **Técnicas clave:** Enumeración, vector de entrada, escalada de privilegios

---

## 1. Reconocimiento y Enumeración

```bash
nmap -p- --open -sS --min-rate 5000 -n -Pn 10.10.x.x -oN nmap_all.txt
nmap -sCV -p<puertos> 10.10.x.x -oN nmap_services.txt
```

Resumen de puertos y servicios encontrados:
- Puerto `XX`: Servicio / Versión

---

## 2. Explotación (Acceso Inicial)

Descripción del fallo encontrado y pasos reproducibles (sin incluir flags reales).

```bash
# Comandos utilizados
```

---

## 3. Escalada de Privilegios

Vector de escalada hacia `root` o `SYSTEM`.

```bash
# Comandos utilizados
```

---

## 4. Mitigación y Lecciones Aprendidas

- Punto de mejora de seguridad 1
- Punto de mejora de seguridad 2
