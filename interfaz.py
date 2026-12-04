import pygame

from config import(
    ANCHO_BARRA,
    ALTO_BARRA,
    COLOR_FONDO_BARRA,
    COLOR_TEXTO,
    POS_GLOBO
)

def dibujar_barra (ventana, fuente_barras, x,y, valor, color, etiqueta):
    #texto
    texto = fuente_barras.render(
        etiqueta, True, COLOR_TEXTO
    )
    rect_texto = texto.get_rect(
        topright=(x + ANCHO_BARRA, y)
    )

    ventana.blit(texto, rect_texto)
    #posicion vertical
    y_barra= y + 21
    pygame.draw.rect(
        ventana,
        COLOR_FONDO_BARRA,
        (x,y_barra,ANCHO_BARRA,ALTO_BARRA),
        border_radius=8
    )
    #calcula el ancho del relleno
    ancho_actual = int(ANCHO_BARRA*valor/100)
    if ancho_actual >0:
        pygame.draw.rect(
            ventana,
            color,
            (x,y_barra,ancho_actual,ALTO_BARRA),
            border_radius=8
        )

def dibujar_dialogo(ventana, globo_dialogo, fuente_dialogo, mensaje):
    ventana.blit(globo_dialogo, POS_GLOBO)
    texto_dialogo = fuente_dialogo.render(
        mensaje, True, COLOR_TEXTO
    )

    rect_texto = texto_dialogo.get_rect(
        center=(329, 157)
    )

    ventana.blit(texto_dialogo, rect_texto)