"""Operaciones que se pueden estudiar sin instalar ROS ni descargar el modelo."""

from datetime import datetime
import json
from pathlib import Path

import numpy as np
from PIL import Image


def binarizar(puntos, umbral):
    """Convierte cada decisión en un byte. Blanco incluye la igualdad."""
    if not 0 < umbral < 1:
        raise ValueError('El umbral debe estar entre 0 y 1, sin incluirlos.')
    if puntos.ndim != 2 or puntos.size == 0:
        raise ValueError('Se esperaba un mapa no vacío de alto por ancho.')
    if not np.isfinite(puntos).all() or puntos.min() < 0 or puntos.max() > 1:
        raise ValueError('Las puntuaciones deben estar entre 0 y 1.')
    return np.where(puntos >= umbral, 255, 0).astype(np.uint8)


def resaltar(rgb, mascara):
    """Mezcla amarillo con la foto solo en la selección."""
    if rgb.shape != (*mascara.shape, 3):
        raise ValueError('La máscara y la foto no coinciden en tamaño.')
    vista = rgb.copy()
    zona = mascara == 255
    vista[zona] = (0.5 * rgb[zona] + 0.5 * np.array([255, 210, 0])).astype(np.uint8)
    return vista


def guardar(raiz, rgb, mascara, vista, datos):
    """Cada consulta crea una carpeta distinta para conservar las pruebas."""
    destino = Path(raiz) / datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    destino.mkdir(parents=True, exist_ok=False)
    Image.fromarray(rgb).save(destino / 'foto.png')
    Image.fromarray(mascara).save(destino / 'mascara.png')
    Image.fromarray(vista).save(destino / 'vista.png')
    texto = json.dumps(datos, indent=2, ensure_ascii=False)
    (destino / 'datos.json').write_text(texto, encoding='utf-8')
    return destino
