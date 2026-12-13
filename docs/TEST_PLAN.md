# Kernlogik
## A Initialisierung
1\. Die Simulation erzeugt so viele Partikel, wie dot_count (default|0|1250) vorgibt (und pro Dot jeweils 5 Werte)

**Gegeben:** 
dot_count in class Simulation bestimmt die größe des Arrays

**Wenn**: 
Simulation(...) erzeugt wird

**Dann:**
container.shape == (100,5) | (0,5) | (1250,5)

2\. Position und Movement einen festen definierten Platz und sind innerhalb ihrer Grenzen

**Gegeben:** 
container mit n dots
Position = container[:, 1:3], Movement = container[:, 3:5]

**Wenn**: Simulation(...) erzeugt wird (add_dots wird ausgeführt)

**Dann:**

a. np.all(container[:, 1] < sim.width), \
np.all(container[:, 1] >= 0), \
np.all(container[:, 2] < sim.height),\
np.all(container[:, 2] >= 0),\
np.all(container[:, 3:5] == 0)


3\. Partikel-Typen liegen in [0, n_types] und alle Typen kommen vor

**Gegeben:** 
container mit n dots
Typ = container[:, 0]

**Wenn**: Simulation(...) erzeugt wird (add_dots wird ausgeführt)

**Dann:**

np.all(np.round(container[:, 0]) == container[:, 0]) Ganzzahlig
np.all(container[:, 0] <= max(dot_types)) obere Grenze
np.all(container[:, 0] >= min(dot_types)) untere Grenze
np.array_equal(np.unique(container[:, 0]), np.array(dot_types)) jeder Typ kommt mind. einmal vor

4\. Gleicher Seed muss die gleiche Initialisierung ergeben

**Gegeben:** 

a. seed in Class Simulation --> zwei Objekcte sim1 und sim2 mit gleichem Seed \
b. zwei Simulationen sim1, sim2 mit unterschiedlichem Seed, sonst gleiche Konfig

**Wenn**:
Simulation(...) erzeugt wird \

**Dann:**

a. np.array_equal(sim1.container, sim2.container)
b. np.array_equal(sim1.container, sim2.container) == False

## B Konfiguration
5\. Matrix hat die Form (n_types, n_types), sonst Fehler

**Gegeben:** 
dot_types mit 4 Typen und eine Matrix mit falscher Form

**Wenn**: Simulation(...) erzeugt wird

**Dann:**
wird ein ValueError geworfen

6\. Ungültige Werte werden abgefangen (kommt noch, sobald kofigurationen kommen)

## C Simulationsschritt
7a\. Zwei-Partikel-Szenario: Anziehung und Abstoßung
7b\. Interaktion hängt vom Abstand ab: Zwei sonst identische Szenarien mit unterschiedlichem Abstand (< max_range) erzeugen unterschiedlich starkes Movement
8\. Asymmetrische Matrix wird richtig gelesen ([i, j] statt [j, i])
9\. Außerhalb von max_range keine Wirkung (inkl. Ecken-Fall)
10\. Distanz 0 erzeugt kein NaN 
11\. Dämpfung: Movement wird pro Schritt um den erwarteten Faktor kleiner
12\. Noise: 0 ist deterministisch, gleicher Seed ist reproduzierbar, Noise > 0 ändert das Ergebnis

## D Randbehandlung
13\. Wrap-around oder Reflexion --> muss entschieden werden


# Visualisierung?
- Partikeltypen sind unterscheidbar