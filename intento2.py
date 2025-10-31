import numpy as np
from matplotlib import pyplot as plt

def f(x):
    return (x**2)

a=5
b=10
n= 5  

deltax= (b-a)/n

subintervalos=np.array([a+(i+1)* deltax for i in range(n)])


curvaenx = np.linspace(a, b, 500)
curvaeny = f(curvaenx)

fdex = f(subintervalos)

totalsuma = 0
for y in fdex:
    totalsuma = totalsuma+(y * deltax)

plt.figure(figsize=(8, 5))
plt.title(f"Suma de Riemann = {totalsuma}")
plt.grid(True)
plt.plot(curvaenx, curvaeny, label="f(x)", color="blue")
plt.scatter(subintervalos, fdex, color="red", label="Puntos")
plt.show()
print("Resultado: ",totalsuma)