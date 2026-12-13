# Emergent-Bees

## Klassen

``` mermaid
classDiagram


    GUI --> Simulation
    SimulationConfig --> GUI

    class Simulation{
        + array container
        + float array interaction_matrix
        + list int dot_types
        + int dot_count
        + int noise_strength
        + int max_range
        + int height
        + int width
        - __rng(seed)

        add_dots()
        add_dot()
        wiggle()
        interaction()
        movement()
        update_interaction_matrix()
        remove_dots()
        regulate_dot_count()
    }

    class GUI{
        + pyside6 app.use_app
        + rgba dot_colors
        + canvas
        + view
        + Simulation simulation
        + visual
        + timer

        window()
        regulator()
        on_draw()

    }


    class SimulationConfig{

            + int n_particles
            + int n_types
            + int seed

    + calculate new positions()

    }
```

- Reibung, Interaktion für Geschwindigkeit
- in array-struktur
    Container -> nd.array 
    - Dinge eher einzeln mit Typ Numpy array

## Typen
Dot
-> Sachen, die alle Dots gemein haben und gemeinsam erben. Geschwindigkeit findet sich in Größe des Bewegungsvektors (?)

Dot_Type
-> einzelne Dot Klassen. Styling, Attraction, verbleibende Lebenszeit werden gespeichert

Dot_Instance
-> der einzelne Punkt (keine eigene Klasse, sondern Instanz des Typens)

## Inhalt:
    
- Wer führt einen Simulationsschritt aus? -> der User :)
- Wie gelangt der aktuelle Zustand zur Visualisierung? Numpy berechnet, zweites Programm nur zum Rendern
- Wie können Simulation und Benchmark ohne GUI laufen?
-> print-statements für 1-2 Punkte :) und nur ein Punkt (mit festem Seed?)


## Special Gimmicks (Game of Life)
- Lebensdauer?
- Fortpflanzung (via Maiose)