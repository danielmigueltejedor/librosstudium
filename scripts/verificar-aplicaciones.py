"""Recalcula resultados de los talleres Studium. Ejecutar con Python 3."""
from math import exp, isclose, log, pi, sqrt

checks = 0


def comprobar(nombre, valor, esperado, margen):
    global checks
    if not isclose(valor, esperado, abs_tol=margen, rel_tol=0):
        raise ValueError(f"{nombre}: {valor} frente a {esperado} ± {margen}")
    checks += 1


# Fluidos. Reponer el resultado en los balances de ambas pasadas.
for velocidad, peso in [(20, 190), (30, -190)]:
    comprobar("Potencia de rueda", velocidad * (peso + .5 * velocidad**2), 7800, 1e-8)
comprobar("Potencia por longitud", 4*pi*.1*50**2*.04**2/(1-.5**2), 6.70, .005)
comprobar("Viscosidad", 10/(4*pi*.05**2*40**2), .199, .0005)
for mm, re, u in [(1, 80, .8), (2, 120, .6)]:
    comprobar("Re del chorro", 1000*u*mm/1000/.01, re, 1e-8)

# Vuelo. Volver a la polar, sin depender de la ecuación cuadrática.
for area, densidad, peso, cd0, k, empuje, raices in [
    (20, 1.2, 12000, .02, .05, 1110, [625, 4000]),
    (16, 1, 8000, .025, .04, 880, [400, 4000]),
]:
    for v2 in raices:
        qs = area*densidad*v2/2
        comprobar("Equilibrio", qs*(cd0+k*(peso/qs)**2), empuje, 1e-8)
comprobar("Combustible", 1200*exp(9.81*.24*300000/(3.6e6*.8*15))-1150, 69.78, .005)
v = sqrt(1000/sqrt(.025/.04))
comprobar("Planeo con viento", 1200*(1-8/v)/(2*sqrt(.025*.04)), 14710, 5)

# Materiales. Usar magnitudes en SI y reconstruir la curva.
comprobar("Tenacidad", 1.12*506.9*sqrt(pi*.002), 45, .005)
comprobar("Curva S-N", 600*(56871/1000)**(log(.5)/log(1000)), 400, .01)
comprobar("Holgura", 200*(.001+3e-6*178.3*exp(180000/8.314*(1/1000-1/1050))), .5, .0001)
comprobar("Grieta central", 48/sqrt(pi*.003), 494.4, .05)
comprobar("Miner", 5000/20000+(45000+90000)/180000, 1, 1e-8)

# Estructuras. Cierre por proyección, compatibilidad y equilibrio de momentos.
comprobar("Acortamiento en mm", .833*.6, .5, .001)
comprobar("Juego en mm", 1000*(8*4*7/(6*6000)-3.481*27/(3*6000)), 1, .001)
comprobar("Par en nudo", (.0015*4)*(6000/3+4000/4), 18, 1e-8)
comprobar("Flecha de punta", 6*4**4/(8*8000)-9*4**3/(3*8000), 0, 1e-8)
for x in [1, 4]:
    comprobar("Momento nulo", -12+15*x-3*x**2, 0, 1e-8)

# Cohete. Contrastar las masas antes y después de cada separación.
comprobar("Delta v", 2600*log(4000/1300)+3000*log(1000/280), 6741.1, .05)
comprobar("Sesgo", 2600*log(1300/1000), 682.1, .05)
comprobar("Escalonamiento", 2800*log((1000/280)*(200/56)/(1000/136)), 1542.3, .05)
comprobar("Pérdidas", 3000*log(2)-9.81*40-55, 1632.04, .005)
comprobar("Límite", 2500*log(1/.2), 4023.6, .05)
print(f"{checks} comprobaciones numéricas superadas.")
