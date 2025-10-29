import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# 1. Datos de ejemplo
# -----------------------------
f1 = 3
f2 = 4
Tstart = 0
Tend = 1
fsampling = 1000
Npoints = int(Tend*fsampling)
t = np.linspace(Tstart, Tend, Npoints)      # eje temporal (de 0 a 3s, 10,000 ptos)
seno = 0.7*np.sin(2*np.pi*f1*t)
coseno = np.cos(2*np.pi*f2*t)
ruido = seno*coseno +  0.1*np.random.randn(len(t))

# -----------------------------
# 2. Configuración de estilo
# -----------------------------
plt.style.use("seaborn-v0_8-darkgrid")  # estilo base

plt.rcParams["figure.figsize"] = (10, 6)

plt.rcParams["axes.facecolor"] = "#111111"   # fondo negro

plt.rcParams["axes.edgecolor"] = "white"

plt.rcParams["axes.labelcolor"] = "white"

plt.rcParams["xtick.color"] = "white"

plt.rcParams["ytick.color"] = "white"

plt.rcParams["figure.facecolor"] = "#111111"

# -----------------------------
# 3. Plot
# -----------------------------
fig, ax = plt.subplots()

# Señal seno
ax.plot(t, seno, label="Seno", color="cyan", linewidth=2)

# Señal coseno con estilo dashed
ax.plot(t, coseno, label="Coseno", color="magenta", linestyle="--", linewidth=2)

# Señal ruidosa con transparencia
ax.plot(t, ruido, label="Señal ruidosa", color="yellow", alpha=0.6)

# -----------------------------
# 4. Extras visuales
# -----------------------------
ax.set_title("Visualización de señales", fontsize=18, color="white", pad=15)
ax.set_xlabel("Tiempo [s]", fontsize=12)
ax.set_ylabel("Amplitud", fontsize=12)

# Leyenda
ax.legend(facecolor="#222222", edgecolor="white", fontsize=10)

# -----------------------------
# 5. Mostrar
# -----------------------------
plt.tight_layout()
plt.show()

"""
# -----------------------------
# 6. Fourier (novedad en la rama)
# -----------------------------
fft_vals = np.fft.fft(ruido)
fft_freqs = np.fft.fftfreq(len(t), d=(t[1]-t[0]))

# Solo parte positiva
mask = fft_freqs >= 0
fft_vals = np.abs(fft_vals[mask])
fft_freqs = fft_freqs[mask]

# -----------------------------
# 7. Visualización
# -----------------------------
#plt.style.use("seaborn-v0_8-darkgrid")
fig, axs = plt.subplots(2, 1, figsize=(10, 8))

# Señales
axs[0].plot(t, seno, label="Seno", color="cyan", linewidth=2)
axs[0].plot(t, coseno, label="Coseno", color="magenta", linestyle="--", linewidth=2)
axs[0].plot(t, ruido, label="Señal ruidosa", color="yellow", alpha=0.6)
axs[0].set_title("Señales en el tiempo")
axs[0].legend()

# Fourier
axs[1].stem(fft_freqs/fsampling, fft_vals, linefmt="red", basefmt="--")
axs[1].set_title("Espectro de frecuencias (FFT)")
axs[1].set_xlabel("Frecuencia [Hz]")
axs[1].set_ylabel("Magnitud")

plt.tight_layout()
plt.show()

"""