"""Recorta o saco de dinheiro (fundo preto) para fundo claro: máscara por luminância, fecha buracos, suaviza a borda.
Uso: python3 recorte-saco.py -> ../elementos/senerine/saco-noel-recorte.png"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
im = Image.open("../elementos/senerine/saco-noel.webp").convert("RGB")
a = np.asarray(im).astype(np.float32)
lum = np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(1.5))).astype(np.float32)
R,G,B=a[...,0],a[...,1],a[...,2]
red=(R>22)&(R>G*1.5)
m = (lum > 20) | red
m = ndi.binary_opening(m, iterations=1)
m = ndi.binary_closing(m, iterations=14)
m = ndi.binary_fill_holes(m)
lab, n = ndi.label(m)
if n > 1:
    sizes = ndi.sum(m, lab, range(1, n + 1)); m = lab == (1 + int(np.argmax(sizes)))
m = ndi.binary_erosion(m, iterations=2)
alpha = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))
# levanta as sombras dentro do saco para não parecer fumaça preta no fundo claro
x = a / 255
x = np.clip(x, 0, 1) ** 0.72 * 1.06
rgb = Image.fromarray(np.clip(x * 255, 0, 255).astype(np.uint8))
rgb.putalpha(alpha)
rgb.save("../elementos/senerine/saco-noel-recorte.png")
print("ok")
