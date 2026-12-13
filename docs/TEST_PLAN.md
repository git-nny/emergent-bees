# Kernlogik
## Anforderungen
### Partikel Allgemein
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

**Wenn**:

a. Simulation(...) erzeugt wird \
b. Wenn move() aufgerufen wird

**Dann:**

a. np.all(container[:, 1] < sim.width), \
np.all(container[:, 1] >= 0), \
np.all(container[:, 2] < sim.height),\
np.all(container[:, 2] >= 0),\
np.all(container[:, 3:5] == 0), \

b. np.all(container[:, 1] < sim.width), \
np.all(container[:, 1] >= 0), \
np.all(container[:, 2] < sim.height),\
np.all(container[:, 2] >= 0),\
np.all(container[:, 3:5] == 0)


3\. Jeder Partikel hat nur einen Typ in Bereich (0, n_types)\
Gegeben: \
Wenn: \
Dann:

4\. Gleicher Seed muss die gleiche Initialisierung ergeben\
Gegeben: \
Wenn: \
Dann:

### Simulation / Welt
- Berechnung des current_postion passiert erst in der Simulation, current_position wird ständig überschrieben
- Randbehandlung: die Welt hat periodische Grenzen, Wrap-around oder reflektierende Grenzen (Auf Typ einigen!)
- mind. 4 Partikeltypen müssen unterstützt werden
- Die Matrix hat die Form (n_types, n_types), sonst gibt es einen Fehler.
- Der Einfluss der Partikeltypen ist nur innerhalb ihres Einflussradius
- Noise funktioniert
- Dämpfung wirkt in die erwartete Richtung
- Interaktionsmatrix: Bei positivem Matrixeintrag bewegen sich zwei Partikel aufeinander zu, bei negativem voneinander weg. Genau das sollt ihr in Milestone 2 vorführen.
- Asymmetrische Matrix: A zieht B an, während B A abstößt: [i, j] und nicht [j, i]
- Ungültige Konfigurationen werden abgefangen
- Die Welt ist numerisch Stabil bei sehr kleinen Abständen: Sehr kleine Abstände oder gleiche Positionen führen nicht zu NaN/inf.
- step() läuft mehrere Male durch, ohne dass ein Fenster geöffnet wird.
- ein step verändert die Position korrekt

### Visualisierung
- Partikeltypen sind unterscheidbar