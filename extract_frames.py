#!/usr/bin/env python3
"""Extrae frames de un video y los guarda como imágenes."""

import argparse
import sys
from pathlib import Path

import cv2


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extrae frames de un video.")
    parser.add_argument("--input", required=True, type=Path, help="Ruta del archivo de video.")
    parser.add_argument(
        "--steps",
        type=int,
        default=0,
        help="Cantidad de frames a omitir entre capturas (por defecto 0 = todos los frames).",
    )
    parser.add_argument("--output", required=True, type=Path, help="Carpeta destino de las imágenes.")
    parser.add_argument(
        "--format", default="jpg", choices=["jpg", "png"], help="Formato de imagen (por defecto jpg)."
    )
    args = parser.parse_args()
    if args.steps < 0:
        parser.error("--steps debe ser >= 0")
    if not args.input.is_file():
        parser.error(f"No existe el video: {args.input}")
    return args


def main() -> int:
    args = parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(args.input))
    if not cap.isOpened():
        print(f"Error: no se pudo abrir el video {args.input}", file=sys.stderr)
        return 1

    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or None
    intervalo = args.steps + 1
    indice = 0
    guardados = 0

    try:
        while True:
            if indice % intervalo == 0:
                ok, frame = cap.read()
                if not ok:
                    break
                destino = args.output / f"{args.input.stem}_frame_{indice:06d}.{args.format}"
                if not cv2.imwrite(str(destino), frame):
                    print(f"Error: no se pudo escribir {destino}", file=sys.stderr)
                    return 1
                guardados += 1
            else:
                # grab() avanza sin decodificar la imagen completa: más rápido.
                if not cap.grab():
                    break
            indice += 1
    finally:
        cap.release()

    total_txt = f" de {total}" if total else ""
    print(f"Listo: {guardados} frames guardados (leídos {indice}{total_txt}) en {args.output}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
