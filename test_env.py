import numpy as np
import matplotlib.pyplot as plt
class Cuerpo:
    def __init__(self, nombre, masa, posicion, velocidad, color = "Black"):
        self.nombre = nombre
        self.masa = masa
        self.posicion = np.array(posicion,dtype=float)
        self.velocidad = np.array(velocidad, dtype=float)
        self.color = color

        self.historial_x = []
        self.historial_y = []

    def actualizar_historial(self):
        self.historial_x.append(self.posicion[0])
        self.historial_y.append(self.posicion[1])

def calcular_fuerzas(cuerpos):
    G = 1.0

    fuerzas = []

    for i, cuerpo_1 in enumerate(cuerpos):
        fuerza_total = np.zeros(2)
        for j, cuerpo_2 in enumerate(cuerpos):
            if i == j:
                continue
            vector_r = cuerpo_2.posicion - cuerpo_1.posicion
            magnitud_r = np.linalg.norm(vector_r)
            if magnitud_r == 0:
                continue
            unitario_r = vector_r / magnitud_r
            magnitud_f = G * (cuerpo_1.masa * cuerpo_2.masa) /(magnitud_r**2)
            fuerza_total += magnitud_f * unitario_r
        fuerzas.append(fuerza_total)
    return fuerzas

def paso_simulacion(cuerpos, dt):
    fuerzas = calcular_fuerzas(cuerpos)

    for i, cuerpo in enumerate(cuerpos):
        fuerza = fuerzas[i]
        aceleracion = fuerza / cuerpo.masa
        cuerpo.velocidad += aceleracion * dt
        cuerpo.posicion += cuerpo.velocidad * dt
        cuerpo.actualizar_historial()

if __name__ == "__main__":
    sol = Cuerpo("sol", 1000, [0,0], [0,0], "Yellow")
    tierra = Cuerpo("tierra", 10, [100, 0], [0, 3.2])
    cuerpos = [sol, tierra]
    dt = 0.1
    pasos = 2000

    print("simulando")
    for _ in range(pasos):
        paso_simulacion(cuerpos, dt)

    print("graficando")
    plt.figure(figsize=(8, 8))

    for cuerpo in cuerpos:
        plt.plot(cuerpo.historial_x, cuerpo.historial_y, label=cuerpo.nombre, color=cuerpo.color)
        plt.scatter(cuerpo.posicion[0], cuerpo.posicion[1], color=cuerpo.color, s=100)
    
    plt.legend()
    plt.grid(True)
    plt.axis("equal")
    plt.show()

