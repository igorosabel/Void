#!/usr/bin/env python3
"""Recorta lienzos X-lienzo.png en una cuadrícula configurable de imágenes numeradas."""

import argparse
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

try:
    from PIL import Image
except ImportError:
    sys.exit('Falta Pillow. Debian: sudo apt install python3-pil | Windows: py -m pip install Pillow')


def cortar(ruta: Path, formato: str, sobrescribir: bool, columnas: int = 3, filas: int = 2) -> tuple[int, int]:
    """Guarda una cuadrícula en la misma carpeta que el lienzo."""
    prefijo = ruta.name[:-len('-lienzo.png')]
    creados = omitidos = 0
    with Image.open(ruta) as original:
        ancho, alto = original.size
        if columnas < 1 or filas < 1:
            raise ValueError('Las columnas y filas deben ser positivas.')
        if ancho < columnas or alto < filas:
            raise ValueError('El lienzo es demasiado pequeño para la cuadrícula indicada.')
        # Redondear los límites reparte los píxeles sobrantes sin perder ninguno.
        xs = [round(i * ancho / columnas) for i in range(columnas + 1)]
        ys = [round(i * alto / filas) for i in range(filas + 1)]
        # RGBA conserva transparencias y RGB cubre las imágenes opacas.
        modo = 'RGBA' if 'A' in original.getbands() or 'transparency' in original.info else 'RGB'
        with original.convert(modo) as imagen:
            print(f'{ruta.name} ({ancho} x {alto})')
            for fila in range(filas):
                for columna in range(columnas):
                    numero = fila * columnas + columna + 1
                    destino = ruta.with_name(f'{prefijo}-{numero:02d}.{formato}')
                    if destino.exists() and not sobrescribir:
                        print(f'  Omitido: {destino.name} (ya existe)')
                        omitidos += 1
                        continue
                    caja = (xs[columna], ys[fila], xs[columna + 1], ys[fila + 1])
                    w, h = caja[2] - caja[0], caja[3] - caja[1]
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
    parser.add_argument('--columnas', type=int, default=3, help='Número de columnas (por defecto: 3)')
    parser.add_argument('--filas', type=int, default=2, help='Número de filas (por defecto: 2)')
    args = parser.parse_args()
    if args.columnas < 1 or args.filas < 1:
        parser.error('Las columnas y filas deben ser mayores que cero.')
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
            c, o = cortar(ruta, args.formato, args.sobrescribir, args.columnas, args.filas)
            creados += c
            omitidos += o
        except (OSError, ValueError) as error:
            print(f'ERROR en {ruta.name}: {error}', file=sys.stderr)
            errores += 1
    print(f'\nLienzos sin error: {len(lienzos) - errores}/{len(lienzos)}. Recortes creados: {creados}. Omitidos: {omitidos}.')
    return 1 if errores else 0


if __name__ == '__main__':
    sys.exit(main())