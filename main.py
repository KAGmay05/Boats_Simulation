from simulacion import Simulacion
import matplotlib.pyplot as plt

sim = Simulacion()
sim.iniciar()

print("Tiempo total espera primer dique:", sim.tiempo_total_espera_primero)
print("Tiempo total en el sistema:", sim.tiempo_total_sistema)
print("Barcos completados:", sim.barcos_completados)

fig, axs = plt.subplots(2, 1, figsize=(9, 7), sharex=True)

axs[0].plot(sim.hist_tiempo, sim.hist_cola, label="En cola")
axs[0].plot(sim.hist_tiempo, sim.hist_en_sistema, label="En sistema")
axs[0].set_ylabel("Barcos")
axs[0].legend()

axs[1].plot(sim.hist_tiempo, sim.hist_completados, color="tab:green")
axs[1].set_xlabel("Tiempo (min)")
axs[1].set_ylabel("Completados")

plt.tight_layout()
plt.show()