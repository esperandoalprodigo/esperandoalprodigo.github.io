"""Comprueba que todos los cambios aprobados de _comprobaciones/cambios.yml siguen en la web.

Se ejecuta en GitHub después de construir la web y antes de publicarla. Si falta algún cambio
aprobado, termina con error y GitHub NO publica: la web se queda con la última versión buena.
También se ejecuta antes de entregar cada versión nueva.

Uso (desde la carpeta del proyecto, con la web ya construida en _site):
    python3 _comprobaciones/comprobar.py
"""
import datetime
import glob
import os
import re
import sys

import yaml

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)


def leer(ruta):
    with open(ruta, encoding="utf-8") as f:
        return f.read()


def dias_entradas():
    """Reflexión el lunes (el lanzamiento, martes 15 de diciembre de 2026); las demás, jueves, viernes o sábado."""
    errores = []
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    for ruta in sorted(glob.glob("_posts/*.md")):
        texto = leer(ruta)
        fm = texto.split("---", 2)[1] if texto.startswith("---") else ""
        f = re.search(r"""(?m)^date:\s*['"]?(\d{4}-\d{2}-\d{2})""", fm)
        t = re.search(r"(?m)^tipo:\s*['\"]?(\w+)", fm)
        if not f or not t:
            continue
        fecha = datetime.date.fromisoformat(f.group(1))
        dia = fecha.weekday()
        if t.group(1) == "reflexion":
            if dia != 0 and fecha != datetime.date(2026, 12, 15):
                errores.append(f"{ruta}: la reflexión sale en {dias[dia]}, no en lunes")
        elif dia not in (3, 4, 5):
            errores.append(f"{ruta}: la entrada corta sale en {dias[dia]}, no en jueves, viernes o sábado")
    return errores


ESPECIALES = {"dias_entradas": dias_entradas}


def comprobar(c):
    """Devuelve una lista de errores (vacía si la comprobación pasa)."""
    if "contiene" in c or "fuente" in c:
        d = c.get("contiene") or c.get("fuente")
        if not os.path.exists(d["archivo"]):
            return [f"no existe {d['archivo']}"]
        return [] if d["texto"] in leer(d["archivo"]) else [f"{d['archivo']} no contiene «{d['texto']}»"]
    if "no_contiene" in c:
        d = c["no_contiene"]
        malos = [r for r in glob.glob(d["patron"], recursive=True) if d["texto"] in leer(r)]
        return [f"{r} contiene «{d['texto']}»" for r in malos[:3]]
    if "especial" in c:
        return ESPECIALES[c["especial"]]()
    return [f"comprobación desconocida: {c}"]


def main():
    datos = yaml.safe_load(open("_comprobaciones/cambios.yml", encoding="utf-8"))
    fallos, aplicados, pendientes = [], 0, []
    for cambio in datos["cambios"]:
        if cambio.get("estado") != "aplicado":
            pendientes.append(cambio)
            continue
        aplicados += 1
        for c in cambio.get("comprobaciones", []):
            for e in comprobar(c):
                fallos.append(f"[{cambio['id']}] {cambio['pedido']}\n      → {e}")
    print(f"Cambios aprobados comprobados: {aplicados}")
    for p in pendientes:
        print(f"  Pendiente: {p['pedido']}")
    if fallos:
        print(f"\nFALTAN {len(fallos)} cambios aprobados. No se publica:\n")
        print("\n".join("  " + f for f in fallos))
        sys.exit(1)
    print("Todo en orden: están todos los cambios aprobados.")


if __name__ == "__main__":
    main()
