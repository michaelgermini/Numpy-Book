#!/usr/bin/env python3
"""
Script pour créer un favicon.ico simple pour le site NumPy
"""

import struct
import os

def create_simple_favicon():
    """Crée un favicon.ico simple avec un 'N' stylisé"""

    # Dimensions du favicon
    width, height = 16, 16

    # Header ICO
    ico_header = struct.pack('<HHH', 0, 1, 1)  # Reserved, Type, Count

    # Directory entry
    colors = 0  # >256 colors
    reserved = 0
    planes = 1
    bpp = 32
    bitmap_size = 40 + width * height * 4
    offset = 22

    dir_entry = struct.pack('<BBBBHHLL', width, height, colors, reserved, planes, bpp, bitmap_size, offset)

    # Bitmap header (BITMAPINFOHEADER)
    bitmap_header = struct.pack('<LLLHHLLLLLL', 40, width, height*2, planes, bpp, 0, 0, 0, 0, 0, 0)

    # Créer les pixels : un 'N' rouge sur fond transparent
    pixels = []
    for y in range(height):
        for x in range(width):
            # Dessiner un 'N' stylisé
            if (x >= 2 and x <= 4 and y >= 3 and y <= 12):  # Barre verticale gauche
                pixels.extend([233, 69, 96, 255])  # Rouge NumPy
            elif (x >= 6 and x <= 8 and y >= 3 and y <= 7):  # Barre diagonale haute
                pixels.extend([233, 69, 96, 255])
            elif (x >= 10 and x <= 12 and y >= 8 and y <= 12):  # Barre diagonale basse
                pixels.extend([233, 69, 96, 255])
            elif (x >= 12 and x <= 14 and y >= 3 and y <= 12):  # Barre verticale droite
                pixels.extend([233, 69, 96, 255])
            else:
                pixels.extend([0, 0, 0, 0])  # Transparent

    # Inverser les lignes (format BMP)
    pixels_reversed = []
    for y in range(height-1, -1, -1):
        start = y * width * 4
        end = (y + 1) * width * 4
        pixels_reversed.extend(pixels[start:end])

    # AND mask (tous les pixels visibles pour la transparence)
    and_mask_size = (width * height + 7) // 8
    and_mask = [0] * and_mask_size

    # Assembler le fichier ICO
    ico_data = ico_header + dir_entry + bitmap_header + bytes(pixels_reversed) + bytes(and_mask)

    # Créer le dossier static s'il n'existe pas
    os.makedirs('static', exist_ok=True)

    # Sauvegarder le favicon
    with open('static/favicon.ico', 'wb') as f:
        f.write(ico_data)

    print('✅ Favicon créé avec succès dans static/favicon.ico')
    print(f'📏 Dimensions: {width}x{height} pixels')
    print('🎨 Couleur: Rouge NumPy (#e94560)')

if __name__ == '__main__':
    create_simple_favicon()
