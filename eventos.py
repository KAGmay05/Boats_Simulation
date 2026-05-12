LLEGADA = "llegada"
FIN_ENTRADA = "fin_entrada"
FIN_TRANSPORTE = "fin_transporte"
FIN_SALIDA = "fin_salida"


class Evento:
    def __init__(self, tiempo, tipo, data=None):
        self.tiempo = tiempo
        self.tipo = tipo
        self.data = data

    def __lt__(self, other):
        return self.tiempo < other.tiempo    
    