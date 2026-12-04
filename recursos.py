import pygame
from config import RUTA_ASSETS

class Recursos:
    def __init__(self):
        #cargar imagenes
        self.fondo_habitacion = pygame.image.load(
            RUTA_ASSETS / "habitacion" / "fondo_habitacion.png"
        ).convert() #adapta la imagen para pygame

        #ventana
        self.ventana_dia = pygame.image.load(
            RUTA_ASSETS / "habitacion" / "ventana_dia.png"
        ).convert_alpha()

        self.ventana_noche = pygame.image.load(
            RUTA_ASSETS / "habitacion" / "ventana_noche.png"
        ).convert_alpha() #para conservar transparencia

        self.expresiones_osito = {
            "normal": pygame.image.load(
                RUTA_ASSETS / "osito" / "osito_normal_transparente.png"
            ).convert_alpha(),

            "molesto": pygame.image.load(
                RUTA_ASSETS / "osito" / "osito_enojado_transparente.png"
            ).convert_alpha(),

            "dormido": pygame.image.load(
                    RUTA_ASSETS / "osito" / "osito_dormido_transparente.png"
            ).convert_alpha(),

            "feliz": pygame.image.load(
                RUTA_ASSETS / "osito" / "osito_feliz_transparente.png"
            ).convert_alpha(),

            "triste": pygame.image.load(
                    RUTA_ASSETS / "osito" / "osito_triste_transparente.png"
            ).convert_alpha(),

            "confundido": pygame.image.load(
                    RUTA_ASSETS / "osito" / "osito_confundido_transparente.png"
            ).convert_alpha()
        }

        self.menu_acciones = pygame.image.load(
            RUTA_ASSETS / "interfaz" / "menu_acciones.png"
        ).convert_alpha()
        self.globo_dialogo = pygame.image.load(
            RUTA_ASSETS / "interfaz" / "globo_dialogo.png"
        ).convert_alpha()


        #recorre el diccionario de expresiones
        for estado, imagen in self.expresiones_osito.items():
            self.expresiones_osito[estado] = pygame.transform.smoothscale(
                imagen, (548, 548)
            )

        self.mascaras_osito={}
        for estado, imagen in self.expresiones_osito.items():
            self.mascaras_osito[estado] = pygame.mask.from_surface(imagen)

        #dialogos
        self.fuente_dialogo = pygame.font.Font(
            RUTA_ASSETS / "fuentes" / "Nunito-Regular.ttf",
            18
        )
        self.fuente_barras = pygame.font.Font(
            RUTA_ASSETS / "fuentes" / "Nunito-Regular.ttf",
            14
        )
