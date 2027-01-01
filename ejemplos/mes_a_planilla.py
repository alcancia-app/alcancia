"""Ejemplo: exporta los movimientos de un mes calendario y sus totales netos a una planilla.

Uso: python3 ejemplos/mes_a_planilla.py AAAA-MM [--ingles]
Lee ~/Alcancia o ALCANCIA_CARPETA; escribe un CSV privado en la carpeta actual.
Solo biblioteca estándar; no sube datos ni cambia los archivos de Alcancía.
"""
import argparse
import csv
from decimal import Decimal, InvalidOperation
import io
import json
import os
from pathlib import Path
import re


def leer_json_opcional(ruta, defecto):
    try:
        with ruta.open(encoding="utf-8") as f:
            return json.load(f, parse_float=Decimal)
    except FileNotFoundError:
        return defecto


def numero(valor):
    monto = Decimal(str(valor))
    if not monto.is_finite():
        raise ValueError("monto no finito")
    return monto


def texto_plano(valor):
    """No dejar que una planilla interprete los textos de los movimientos como fórmulas."""
    texto = str(valor or "")
    if texto.startswith(("\t", "\r", "\n")) or texto.lstrip().startswith(("=", "+", "-", "@")):
        return "'" + texto
    return texto


def armar_csv(carpeta, mes, ingles):
    categorias = {
        c["id"]: f'{c.get("emoji", "")} {c.get("nombre", c["id"])}'.strip()
        for c in leer_json_opcional(carpeta / "categorias.json", [])
    }
    presupuesto = leer_json_opcional(carpeta / "presupuesto.json", {"moneda": "", "mensual": {}})
    moneda_presupuesto = presupuesto["moneda"]
    mensual = presupuesto["mensual"]
    if not isinstance(mensual, dict):
        raise ValueError("presupuesto inválido")
    topes = {categoria: numero(tope) for categoria, tope in mensual.items()}
    totales = {}

    def nombre(categoria):
        return texto_plano(categorias.get(categoria, categoria or "Sin categoría"))

    def monto_planilla(monto):
        texto = format(monto, "f")
        return texto if ingles else texto.replace(".", ",")

    salida = io.StringIO(newline="")
    escritor = csv.writer(salida, delimiter="," if ingles else ";")
    escritor.writerow(["fecha", "descripcion", "cuenta", "categoria", "monto", "moneda", "nota", "presupuesto"])
    with (carpeta / "movimientos" / f"{mes}.csv").open(encoding="utf-8-sig", newline="") as f:
        lector = csv.DictReader(f)
        if not {"fecha", "descripcion", "cuenta", "categoria", "monto", "moneda", "nota"}.issubset(lector.fieldnames or []):
            raise ValueError("faltan columnas de movimientos")
        for mov in lector:
            monto = numero(mov["monto"])
            categoria, moneda = mov["categoria"], mov["moneda"]
            clave = (categoria, moneda)
            totales[clave] = totales.get(clave, Decimal(0)) + monto
            escritor.writerow([texto_plano(mov["fecha"]), texto_plano(mov["descripcion"]), texto_plano(mov["cuenta"]),
                               nombre(categoria), monto_planilla(monto), texto_plano(moneda), texto_plano(mov["nota"]), ""])

    # Los topes están en una sola moneda; no sumar divisas ni convertir importes.
    for categoria in topes:
        totales.setdefault((categoria, moneda_presupuesto), Decimal(0))
    for (categoria, moneda), total in sorted(totales.items()):
        tope = topes.get(categoria) if moneda == moneda_presupuesto else None
        escritor.writerow(["", "Total neto", "", nombre(categoria), monto_planilla(total), texto_plano(moneda), "",
                           monto_planilla(tope) if tope is not None else ""])
    return salida.getvalue()


def main():
    parser = argparse.ArgumentParser(description="Exportar un mes calendario de Alcancía a una planilla local.")
    parser.add_argument("mes", help="AAAA-MM")
    parser.add_argument("--ingles", action="store_true", help="usar coma de separador y punto decimal")
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]{4}-(0[1-9]|1[0-2])", args.mes):
        parser.error("el mes debe tener formato AAAA-MM, con mes de 01 a 12")

    carpeta = Path(os.environ.get("ALCANCIA_CARPETA") or Path.home() / "Alcancia")
    try:
        contenido = armar_csv(carpeta, args.mes, args.ingles).encode("utf-8-sig")
    except (OSError, ValueError, InvalidOperation, TypeError, KeyError):
        parser.exit(1, "No se pudo leer el mes o sus categorías y presupuesto. Revisa los archivos de Alcancía.\n")

    ruta = f"alcancia-{args.mes}.csv"
    try:
        # El CSV contiene información financiera: no sobrescribir ni dejar permisos abiertos.
        descriptor = os.open(ruta, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError:
        parser.exit(1, f"{ruta} ya existe. El archivo anterior no se modificó.\n")
    except OSError:
        parser.exit(1, "No se pudo crear la planilla en esta carpeta.\n")
    try:
        with os.fdopen(descriptor, "wb") as f:
            f.write(contenido)
    except OSError:
        try:
            os.unlink(ruta)
        except OSError:
            pass
        parser.exit(1, "No se pudo guardar la planilla.\n")
    print(f"Planilla guardada en {ruta}. Contiene datos privados.")


if __name__ == "__main__":
    main()
