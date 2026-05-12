TIEMPO_SIMULACION = 12 * 60

NUM_DIQUES = 5
CAPACIDAD_DIQUE = 6

LAMBDA_APERTURA = 1/4
LAMBDA_ENTRADA = 1/2
LAMBDA_TRANSPORTE = 1/7
LAMBDA_SALIDA = 1/1.5

# Arrival parameters by size and time window (minutes since 8:00).
# Each tuple is (inicio, fin, mu, var) for the interarrival time.
ARRIVAL_PARAMS = {
	"P": [
		(0, 180, 5, 2),
		(180, 540, 3, 1),
		(540, 720, 10, 2),
	],
	"M": [
		(0, 180, 15, 3),
		(180, 540, 10, 5),
		(540, 720, 20, 5),
	],
	"G": [
		(0, 180, 45, 3),
		(180, 540, 35, 7),
		(540, 720, 60, 9),
	],
}
