from pathlib import Path

FPS = 60
#modulo que usaremos
ANCHO=800
ALTO=600

RUTA_ASSETS = Path(__file__).resolve().parent / "assets"

#distingue los pixeles visibles de los transparentes
POS_OSITO = (298, 115)
POS_MENU = (21, 459)
POS_GLOBO = (219, 115)

#barras de necesidades
ANCHO_BARRA = 312
ALTO_BARRA = 16

COLOR_FONDO_BARRA = "#DFD5C6"
COLOR_ENERGIA = "#EABF7F"
COLOR_HAMBRE = "#A4CBA7"
COLOR_FELICIDAD = "#DDA8BB"
COLOR_TEXTO = "#503B46"