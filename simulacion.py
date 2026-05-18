import heapq
from eventos import *
from barco import Barco
from dique import Dique
from utils import exponencial, normal_positiva
import config

class Simulacion:
    def __init__(self):
        self.tiempo = 0
        self.eventos = []
        self.diques = [Dique(i) for i in range(config.NUM_DIQUES)]

        self.barco_id = 0
        self.tiempo_total_espera = 0   # total queue-wait across all diques and all boats
        self.tiempo_total_sistema = 0
        self.barcos_completados = 0

        self.hist_tiempo = []
        self.hist_cola = []
        self.hist_en_sistema = []
        self.hist_completados = []

    def horario(self, evento):
        heapq.heappush(self.eventos, evento)

    def siguiente_evento(self):
        if (self.eventos ):
            return heapq.heappop(self.eventos)
        return None
    
    def iniciar(self):
        for size in ["P", "M", "G"]:
            for sentido in ["U", "D"]:
                self.programar_siguiente_llegada(size, sentido, self.tiempo)

        while self.eventos and self.tiempo < config.TIEMPO_SIMULACION:
            evento = self.siguiente_evento()
            self.tiempo = evento.tiempo

            if evento.tipo == LLEGADA:
                size, sentido = evento.data
                self.procesar_llegada(size, sentido)

            elif evento.tipo == FIN_ENTRADA:
                self.fin_entrada(evento.data)

            elif evento.tipo == FIN_TRANSPORTE:
                self.fin_transporte(evento.data)

            elif evento.tipo == FIN_SALIDA:
                self.fin_salida(evento.data)        

            self.registrar_estado()

    def registrar_estado(self):
        total_cola = 0
        total_ocupados = 0
        for dique in self.diques:
            total_cola += len(dique.cola_subida) + len(dique.cola_bajada)
            total_ocupados += len(dique.barcos)

        self.hist_tiempo.append(self.tiempo)
        self.hist_cola.append(total_cola)
        self.hist_en_sistema.append(total_cola + total_ocupados)
        self.hist_completados.append(self.barcos_completados)

    def procesar_llegada(self, size, sentido):

        barco = Barco(self.barco_id, size, self.tiempo, sentido)
        self.barco_id += 1

        dique_inicial = self.diques[0] if sentido == "U" else self.diques[-1]
        dique_inicial.cola_para(sentido).append(barco)
        self.intentar_iniciar_ciclo(dique_inicial)

        self.programar_siguiente_llegada(size, sentido, self.tiempo)

    def intentar_iniciar_ciclo(self, dique):
        if dique.ocupado:
            return

        sentido = self.seleccionar_sentido(dique)
        if sentido is None:
            return

        cola = dique.cola_para(sentido)
        seleccionados = []
        capacidad = config.CAPACIDAD_DIQUE

        i = 0
        while i < len(cola):
            barco = cola[i]
            unidades = barco.unidades()

            if unidades <= capacidad:
                seleccionados.append(barco)
                capacidad -= unidades
                del cola[i]
            else:
                i += 1

        if not seleccionados:
            return

        dique.ocupado = True
        dique.barcos = seleccionados
        dique.sentido_actual = sentido

        for b in seleccionados:
            # Accumulate the time this boat spent waiting in this dique's queue
            b.tiempo_espera_acum += self.tiempo - b.tiempo_ingreso_cola
            if b.tiempo_inicio_servicio is None:
                b.tiempo_inicio_servicio = self.tiempo

        tiempo = exponencial(config.LAMBDA_APERTURA)

        for _ in seleccionados:
            tiempo += exponencial(config.LAMBDA_ENTRADA)

        self.horario(Evento(self.tiempo + tiempo, FIN_ENTRADA, dique))

    def fin_entrada(self, dique):
        t = exponencial(config.LAMBDA_TRANSPORTE)
        self.horario(Evento(self.tiempo + t, FIN_TRANSPORTE, dique))

    def fin_transporte(self, dique):
        t = 0
        for _ in dique.barcos:
            t += exponencial(config.LAMBDA_SALIDA)
        self.horario(Evento(self.tiempo + t, FIN_SALIDA, dique))

    def fin_salida(self, dique):
        barcos_saliendo = list(dique.barcos)
        sentido = dique.sentido_actual
        dique.liberar()

        siguiente_id = self.siguiente_dique(dique.id, sentido)
        if siguiente_id is None:
            # All boats have completed the canal
            for barco in barcos_saliendo:
                self.barcos_completados += 1
                self.tiempo_total_sistema += (self.tiempo - barco.tiempo_llegada)
                self.tiempo_total_espera += barco.tiempo_espera_acum
        else:
            # Add ALL boats to the next dique's queue first, then trigger once.
            # This prevents the first boat from starting a cycle that excludes
            # the rest of the batch (they all arrive at the same simulation time).
            dique_siguiente = self.diques[siguiente_id]
            for barco in barcos_saliendo:
                barco.tiempo_ingreso_cola = self.tiempo  # reset queue-entry time
                dique_siguiente.cola_para(sentido).append(barco)
            self.intentar_iniciar_ciclo(dique_siguiente)

        self.intentar_iniciar_ciclo(dique)

    def programar_siguiente_llegada(self, size, sentido, tiempo_actual):
        mu, sigma = self.obtener_params_llegada(tiempo_actual, size)
        if mu is None:
            return

        delta = normal_positiva(mu, sigma)
        t_sig = tiempo_actual + delta
        if t_sig <= config.TIEMPO_SIMULACION:
            self.horario(Evento(t_sig, LLEGADA, (size, sentido)))

    def obtener_params_llegada(self, tiempo_actual, size):
        for inicio, fin, mu, var in config.ARRIVAL_PARAMS[size]:
            if inicio <= tiempo_actual < fin:
                return mu, var ** 0.5
        return None, None

    def seleccionar_sentido(self, dique):
        if dique.cola_subida and dique.cola_bajada:
            if dique.sentido_actual == "U":
                return "D"
            if dique.sentido_actual == "D":
                return "U"
            return "U"

        if dique.cola_subida:
            return "U"
        if dique.cola_bajada:
            return "D"
        return None

    def siguiente_dique(self, dique_id, sentido):
        if sentido == "U":
            siguiente = dique_id + 1
            if siguiente < config.NUM_DIQUES:
                return siguiente
            return None

        siguiente = dique_id - 1
        if siguiente >= 0:
            return siguiente
        return None
            

