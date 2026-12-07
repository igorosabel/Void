#!/usr/bin/env python3
"""Recorta lienzos X-lienzo.png en seis imágenes X-01 a X-06."""

import argparse
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

try:
    from PIL import Image
except ImportError:
    sys.exit('Falta Pillow. Debian: sudo apt install python3-pil | Windows: py -m pip install Pillow')


def cortar(ruta: Path, formato: str, sobrescribir: bool) -> tuple[int, int]:
    """Guarda una cuadrícula 3 x 2 en la misma carpeta que el lienzo."""
    prefijo = ruta.name[:-len('-lienzo.png')]
    creados = omitidos = 0
    with Image.open(ruta) as original:
        ancho, alto = original.size
        if ancho < 3 or alto < 2:
            raise ValueError('El lienzo es demasiado pequeño.')
        if ancho % 3 or alto % 2:
            raise ValueError(f'Tamaño {ancho} x {alto}: no es divisible exactamente en 3 columnas y 2 filas.')
        w, h = ancho // 3, alto // 2
        # RGBA conserva transparencias y RGB cubre las imágenes opacas.
        modo = 'RGBA' if 'A' in original.getbands() or 'transparency' in original.info else 'RGB'
        with original.convert(modo) as imagen:
            print(f'{ruta.name} ({ancho} x {alto})')
            for fila in range(2):
                for columna in range(3):
                    numero = fila * 3 + columna + 1
                    destino = ruta.with_name(f'{prefijo}-{numero:02d}.{formato}')
                    if destino.exists() and not sobrescribir:
                        print(f'  Omitido: {destino.name} (ya existe)')
                        omitidos += 1
                        continue
                    caja = (columna * w, fila * h, (columna + 1) * w, (fila + 1) * h)
                    with imagen.crop(caja) as recorte:
                        # Escribir primero en un temporal evita dejar un archivo incompleto.
                        with NamedTemporaryFile(dir=ruta.parent, prefix='.recorte-', suffix='.tmp', delete=False) as tmp:
                            temporal = Path(tmp.name)
                        try:
                            if formato == 'webp':
                                recorte.save(temporal, format='WEBP', lossless=True, quality=80, method=4, exact=True)
                            else:
                                recorte.save(temporal, format='PNG')
                            temporal.replace(destino)
                        finally:
                            temporal.unlink(missing_ok=True)
                    print(f'  Creado: {destino.name} ({w} x {h})')
                    creados += 1
    return creados, omitidos


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ruta', type=Path, help='Carpeta donde buscar los lienzos')
    parser.add_argument('formato', nargs='?', choices=('webp', 'png'), default='webp', help='Formato de salida (por defecto: webp)')
    parser.add_argument('--sobrescribir', action='store_true', help='Reemplazar recortes que ya existen')
    args = parser.parse_args()
    carpeta = args.ruta.expanduser().resolve()
    if not carpeta.is_dir():
        parser.error(f'La carpeta no existe: {carpeta}')
    lienzos = sorted(p for p in carpeta.glob('*-lienzo.png') if p.is_file() and p.name != '-lienzo.png')
    if not lienzos:
        print(f'No se encontraron archivos X-lienzo.png en {carpeta}')
        return 0
    creados = omitidos = errores = 0
    for ruta in lienzos:
        try:
            c, o = cortar(ruta, args.formato, args.sobrescribir)
            creados += c
            omitidos += o
        except (OSError, ValueError) as error:
            print(f'ERROR en {ruta.name}: {error}', file=sys.stderr)
            errores += 1
    print(f'\nLienzos sin error: {len(lienzos) - errores}/{len(lienzos)}. Recortes creados: {creados}. Omitidos: {omitidos}.')
    return 1 if errores else 0


if __name__ == '__main__':
    sys.exit(main())