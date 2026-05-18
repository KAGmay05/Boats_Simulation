from simulacion import Simulacion
import matplotlib.pyplot as plt

sim = Simulacion()
sim.iniciar()

print("=" * 45)
print("RESULTADOS DE LA SIMULACIÓN")
print("=" * 45)
print(f"Barcos completados:              {sim.barcos_completados}")
print(f"Suma total tiempos de espera:    {sim.tiempo_total_espera:.2f} min")
print(f"Tiempo promedio de espera:       {sim.tiempo_total_espera / max(sim.barcos_completados, 1):.2f} min/barco")
print(f"Suma total tiempos en sistema:   {sim.tiempo_total_sistema:.2f} min")
print(f"Tiempo promedio en sistema:      {sim.tiempo_total_sistema / max(sim.barcos_completados, 1):.2f} min/barco")
print("=" * 45)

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