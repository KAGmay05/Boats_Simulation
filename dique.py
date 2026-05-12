from collections import deque


class Dique:

    def __init__(self, id):
        self.id = id
        self.ocupado = False
        self.barcos = []
        self.sentido_actual = None
        self.cola_subida = deque()
        self.cola_bajada = deque()


    def liberar(self):
        self.ocupado = False
        self.barcos = []

    def cola_para(self, sentido):
        return self.cola_subida if sentido == "U" else self.cola_bajada