#!/usr/bin/env python3
"""Convierte PNG a WebP sin pérdida y elimina los PNG convertidos."""

import argparse
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

try:
    from PIL import Image, features
except ImportError:
    sys.exit('Falta Pillow. Debian: sudo apt install python3-pil | Windows: py -m pip install Pillow')


def convertir(ruta: Path) -> bool:
    """Convierte y verifica una imagen antes de eliminar el PNG original."""
    destino = ruta.with_suffix('.webp')
    if destino.exists() or destino.is_symlink():
        print(f'  Omitido: {ruta.name} (ya existe {destino.name}; PNG conservado)')
        return False

    # No destruir PNG de 16 bits, que WebP no puede conservar íntegramente.
    with ruta.open('rb') as archivo:
        cabecera = archivo.read(29)
    if len(cabecera) >= 25 and cabecera[:8] == b'\x89PNG\r\n\x1a\n' and cabecera[24] == 16:
        raise ValueError('PNG de 16 bits: no se puede conservar su profundidad en WebP.')

    temporal = None
    try:
        with Image.open(ruta) as original:
            if original.format != 'PNG':
                raise ValueError('El archivo no contiene una imagen PNG.')
            if getattr(original, 'is_animated', False) or getattr(original, 'n_frames', 1) > 1:
                raise ValueError('PNG animado: no se convierte para evitar perder fotogramas.')
            # Mismo criterio de color que cortar_lienzos.py.
            modo = 'RGBA' if 'A' in original.getbands() or 'transparency' in original.info else 'RGB'
            with original.convert(modo) as imagen:
                with NamedTemporaryFile(dir=ruta.parent, prefix='.webp-', suffix='.tmp', delete=False) as tmp:
                    temporal = Path(tmp.name)
                # Exactamente los mismos parámetros que cortar_lienzos.py.
                imagen.save(temporal, format='WEBP', lossless=True, quality=80, method=4, exact=True)
                # Decodificar y comparar todos los píxeles antes de borrar nada.
                with Image.open(temporal) as comprobacion:
                    if comprobacion.format != 'WEBP' or comprobacion.size != imagen.size:
                        raise ValueError('La imagen generada no tiene el formato o tamaño esperado.')
                    with comprobacion.convert(modo) as verificada:
                        if verificada.tobytes() != imagen.tobytes():
                            raise ValueError('La verificación de píxeles ha fallado; PNG conservado.')

        # Los archivos originales están cerrados, también en Windows.
        if destino.exists() or destino.is_symlink():
            print(f'  Omitido: {ruta.name} (el destino ya existe; PNG conservado)')
            return False
        temporal.replace(destino)
        ruta.unlink()
        print(f'  Convertido: {ruta.name} -> {destino.name} (PNG eliminado)')
        return True
    finally:
        if temporal is not None:
            temporal.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ruta', type=Path, help='Carpeta donde buscar imágenes PNG')
    parser.add_argument('--recursivo', action='store_true', help='Incluir los subdirectorios')
    args = parser.parse_args()
    carpeta = args.ruta.expanduser().resolve()
    if not carpeta.is_dir():
        parser.error(f'La carpeta no existe: {carpeta}')
    if not features.check('webp'):
        parser.error('La instalación de Pillow no tiene soporte WebP.')
    elementos = carpeta.rglob('*') if args.recursivo else carpeta.iterdir()
    imagenes = sorted(p for p in elementos if p.suffix.lower() == '.png' and p.is_file() and not p.is_symlink())
    if not imagenes:
        print(f'No se encontraron archivos PNG en {carpeta}')
        return 0
    convertidos = omitidos = errores = 0
    for ruta in imagenes:
        try:
            if convertir(ruta):
                convertidos += 1
            else:
                omitidos += 1
        except (OSError, ValueError, Image.DecompressionBombError) as error:
            print(f'ERROR en {ruta}: {error}', file=sys.stderr)
            errores += 1
    print(f'\nPNG encontrados: {len(imagenes)}. Convertidos: {convertidos}. Omitidos: {omitidos}. Errores: {errores}.')
    return 1 if errores else 0


if __name__ == '__main__':
    sys.exit(main())