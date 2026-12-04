import pygame

class Osito:
    def __init__(self):
        self.estado = "normal"
        self.expresion = "normal"

        #necesidades
        self.energia = 100
        self.hambre = 25
        self.felicidad = 70

        #temporizador
        self.tiempo_enojo = 0
        self.tiempo_confundido = -1000
        self.tiempo_jugar = -2000

        self.descenso_sueno = pygame.time.get_ticks()
        self.descenso_hambre = pygame.time.get_ticks()
        self.descenso_felicidad = pygame.time.get_ticks()
        self.caricia =pygame.time.get_ticks()

        #interacciones
        self.inicio_click = None
        self.acariciando = False

    def obtener_mensaje(self):
        if self.estado == "dormido":
            return "Zzz.."
        elif self.estado == "molesto":
            return "Ush"
        elif self.hambre <30:
            return "Tengo hambre :("
        elif self.energia <30:
            return "Tengo sueñooo.."
        elif self.felicidad < 30:
            return "Me siento solo.."
        else:
            return "Holaa"

    def obtener_expresion(self):
        if self.estado == "dormido":
            return "dormido"
        elif self.estado == "molesto":
            return "molesto"
        elif pygame.time.get_ticks() - self.tiempo_confundido < 1000:
            return "confundido"
        elif self.acariciando or pygame.time.get_ticks() - self.tiempo_jugar < 2000:
            return "feliz"
        elif self.hambre < 30 or self.energia < 30 or self.felicidad < 30:
            return "triste"
        else:
            return "normal"

    def puede_comer(self):
        return self.hambre < 100 and self.estado != "dormido"
    def comer(self):
        if self.puede_comer():
            self.hambre = min(100, self.hambre + 20)
            self.tiempo_confundido = pygame.time.get_ticks()

    def puede_jugar(self):
        return (self.estado != "dormido" and self.felicidad < 100 and self.energia >= 20 and self.hambre >=5)
    def jugar(self):
        if self.puede_jugar():
            self.felicidad = min(100, self.felicidad + 20)
            self.energia -= 10
            self.hambre -= 5
            self.tiempo_jugar = pygame.time.get_ticks()

    def puede_dormir(self):
        return self.energia < 100 and self.estado != "dormido"
    def dormir(self):
        if self.puede_dormir():
            self.estado = "dormido"
            self.descenso_sueno = pygame.time.get_ticks()

    #distigue entre un toque y una caricia
    def iniciar_contacto(self, posicion):
        self.inicio_click = posicion
        self.acariciando = False
    
    def acariciar(self, posicion, presionado, tocando):
        x, y= posicion

        if self.inicio_click is not None:
            if (x - self.inicio_click[0])**2 + (y - self.inicio_click[1])**2 > 10**2:
                self.acariciando = True
        if self.acariciando and presionado and self.estado != "dormido":
            if tocando:
                if pygame.time.get_ticks() - self.caricia >= 500:
                    self.felicidad = min(100, self.felicidad + 1)
                    self.caricia = pygame.time.get_ticks()

    def finalizar_contacto(self):
        if self.inicio_click is not None:
            if not self.acariciando:
                if self.estado == "dormido":
                    self.energia = max(1, self.energia)
                    self.descenso_sueno = pygame.time.get_ticks()
                self.estado = "molesto"
                self.tiempo_enojo = pygame.time.get_ticks()
            self.inicio_click = None
            self.acariciando = False

    def actualizar(self):
        ahora = pygame.time.get_ticks()
        #duracion del enojo
        if self.estado == "molesto":
            if ahora - self.tiempo_enojo >= 2000:
                self.estado = "normal"
        #energia
        if ahora -self.descenso_sueno >= 1000:
            if self.estado == "dormido":
                self.energia += 1
            elif self.energia > 0:
                self.energia -= 1
            self.descenso_sueno = ahora
        #hambre
        if ahora - self.descenso_hambre >= 3000:
            if self.hambre > 0:
                self.hambre -= 1
            self.descenso_hambre = ahora
        #felicidad
        if ahora - self.descenso_felicidad >= 5000:
            if self.felicidad > 0 and not self.acariciando:
                self.felicidad -= 1
            self.descenso_felicidad = ahora

        #dormir y despertar
        if self.energia == 0:
            self.estado = "dormido"
        elif self.energia >= 100 and self.estado == "dormido":
            self.energia = 100
            self.estado = "normal"




