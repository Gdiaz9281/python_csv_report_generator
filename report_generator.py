import csv
from collections import defaultdict
from pathlib import Path


INPUT_FILE = "ventas.csv"
OUTPUT_FILE = "reporte.csv"


def leer_ventas(nombre_archivo: str) -> list[dict]:
    ventas = []

    with open(nombre_archivo, mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)

        for fila in lector:
            try:
                producto = fila["producto"].strip()
                precio = float(fila["precio"])
                cantidad = int(fila["cantidad"])

                ventas.append(
                    {
                        "producto": producto,
                        "precio": precio,
                        "cantidad": cantidad,
                    }
                )
            except (KeyError, ValueError) as err:
                print(f"Fila inválida ignorada: {fila} -> {err}")

    return ventas


def generar_reporte(ventas: list[dict]) -> list[dict]:
    resumen = defaultdict(lambda: {"cantidad_total": 0, "monto_total": 0.0})

    for venta in ventas:
        producto = venta["producto"]
        cantidad = venta["cantidad"]
        precio = venta["precio"]

        resumen[producto]["cantidad_total"] += cantidad
        resumen[producto]["monto_total"] += cantidad * precio

    reporte = []

    for producto, datos in resumen.items():
        reporte.append(
            {
                "producto": producto,
                "cantidad_total": datos["cantidad_total"],
                "monto_total": round(datos["monto_total"], 2),
            }
        )

    reporte.sort(key=lambda x: x["producto"].lower())
    return reporte


def guardar_reporte(nombre_archivo: str, reporte: list[dict]) -> None:
    with open(nombre_archivo, mode="w", newline="", encoding="utf-8") as archivo:
        campos = ["producto", "cantidad_total", "monto_total"]
        escritor = csv.DictWriter(archivo, fieldnames=campos)

        escritor.writeheader()
        escritor.writerows(reporte)


def main() -> None:
    if not Path(INPUT_FILE).exists():
        print(f"No se encontró el archivo: {INPUT_FILE}")
        return

    ventas = leer_ventas(INPUT_FILE)

    if not ventas:
        print("No hay datos válidos para procesar.")
        return

    reporte = generar_reporte(ventas)
    guardar_reporte(OUTPUT_FILE, reporte)

    print("Reporte generado correctamente.")
    print(f"Archivo de salida: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()