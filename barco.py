class Barco:
    def __init__(self, id, tamaño, tiempo_llegada, sentido):
        self.id = id
        self.tamaño = tamaño
        self.tiempo_llegada = tiempo_llegada
        self.tiempo_inicio_servicio = None
        self.sentido = sentido


    def unidades(self):
        if self.tamaño == 'P':
            return 1
        elif self.tamaño == 'M':
            return 2
        elif self.tamaño == 'G':
            return 4