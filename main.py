import pygame

from config import (
    ANCHO,
    ALTO,
    FPS,
    POS_OSITO,
    POS_MENU,
    COLOR_ENERGIA,
    COLOR_HAMBRE,
    COLOR_FELICIDAD,
)
from interfaz import dibujar_barra, dibujar_dialogo
from osito import Osito
from recursos import Recursos

#inicia pygame
pygame.init()
reloj = pygame.time.Clock()

#dimensiones de la ventana
ventana = pygame.display.set_mode((ANCHO, ALTO))
#superficie de la ventana con el titulo
pygame.display.set_caption("Mi osito virtual")
recursos = Recursos()

boton_comida = pygame.Rect(37, 471, 68, 68)
boton_jugar = pygame.Rect(130, 471, 68, 68)
boton_accesorios = pygame.Rect(223, 471, 68, 68)
boton_dormir = pygame.Rect(316, 471, 68, 68)
boton_bloqueado = pygame.Surface((68,68), pygame.SRCALPHA)

pygame.draw.rect(
    boton_bloqueado, 
    (80, 59, 70, 120),
    (0,0,68,68),
    border_radius=16
)

ejecutando = True
osito = Osito()

#funciones que comprieba si estamos tocando un pixel visible
def tocar_osito(x,y):
    local_x = x - POS_OSITO[0]
    local_y = y - POS_OSITO[1]

    if 0 <= local_x < 548 and 0 <= local_y < 548:
        return recursos.mascaras_osito[osito.expresion].get_at(
            (local_x, local_y)
        )
    return False

while ejecutando:
    #obtiene los eventos que ocurren en la ventana
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.MOUSEBUTTONDOWN:
            if evento.button == 1:
                x, y = evento.pos

                if boton_comida.collidepoint(evento.pos):
                    osito.comer()
                elif boton_jugar.collidepoint(evento.pos):
                    osito.jugar()
                elif boton_dormir.collidepoint(evento.pos):
                    osito.dormir()
                elif boton_accesorios.collidepoint(evento.pos):
                    pass 
                elif tocar_osito(x,y):
                    osito.iniciar_contacto(evento.pos)

        if evento.type == pygame.MOUSEMOTION:
            x,y = evento.pos

            osito.acariciar(
                evento.pos,
                evento.buttons[0],
                tocar_osito(x,y)
            )

        if evento.type == pygame.MOUSEBUTTONUP:
            if evento.button == 1:
                osito.finalizar_contacto()

    osito.actualizar()
        
    #blit dibuja una imagen sobre otra
    ventana.blit(recursos.fondo_habitacion, (0,0))
    if osito.estado == "dormido":
        ventana.blit(recursos.ventana_noche, (60, 72))
    else:
        ventana.blit(recursos.ventana_dia, (60, 72))

    #dibuja al osito segun el estado
    osito.expresion = osito.obtener_expresion()
    ventana.blit(recursos.expresiones_osito[osito.expresion], POS_OSITO)
    ventana.blit(recursos.menu_acciones, POS_MENU)

    #modifica la apariencia del bloque
    if not osito.puede_comer():
        ventana.blit(boton_bloqueado, boton_comida.topleft)
    if not osito.puede_dormir():
        ventana.blit(boton_bloqueado, boton_dormir.topleft)
    if not osito.puede_jugar():
        ventana.blit(boton_bloqueado, boton_jugar.topleft)

    ventana.blit(boton_bloqueado, boton_accesorios.topleft)

    dibujar_dialogo(
        ventana, recursos.globo_dialogo, recursos.fuente_dialogo, osito.obtener_mensaje()
    )
    dibujar_barra(
        ventana, recursos.fuente_barras, 471, 11, osito.energia, COLOR_ENERGIA, "Energia"
    )
    dibujar_barra(
            ventana, recursos.fuente_barras, 471, 57, osito.hambre, COLOR_HAMBRE, "Hambre"
        )
    dibujar_barra(
            ventana, recursos.fuente_barras, 471, 103, osito.felicidad, COLOR_FELICIDAD, "Felicidad"
        )
    #actualiza la pantalla
    pygame.display.flip()
    reloj.tick(FPS)

pygame.quit()
