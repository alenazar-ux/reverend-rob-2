# Reverend Rob 2 – Hit and Run

Ein Zombie-Actionspiel von **Melo Games**. Rennen, springen, klettern, schießen: sechs Level durch eine Stadt, in der die Erde aufreißt.

**Spielen:** https://alenazar-ux.github.io/reverend-rob-2/

## Level

1. Blutmeile
2. Altstadt
3. Hafen
4. Über den Dächern
5. Linie 13
6. Kathedrale

Am Ende jedes Levels wartet ein eigener Endgegner.

## Steuerung

| | Handy | Tastatur |
|---|---|---|
| Laufen | Pfeile links unten | Pfeiltasten oder A und D |
| Springen und klettern | HOPP (an der Leiter gedrückt halten) | Leertaste, W oder Pfeil hoch |
| Schießen | Fadenkreuz | F, X, Enter oder Maustaste |
| Weihwasser werfen | Flasche | C, E oder G |
| Pause | oben rechts | P oder Esc |

## Als App installieren

- **Android:** Link in Chrome öffnen, drei Punkte, „App installieren“ oder „Zum Startbildschirm hinzufügen“.
- **iPhone:** Link in Safari öffnen, Teilen, „Zum Home-Bildschirm“.

## Technik

WebGL 2 für die Grafik, [Matter.js](https://brm.io/matter-js/) für die Physik, [GSAP](https://gsap.com/) für Animationen der Oberfläche. Häuser und Gegenstände sind in Blender gebaut (Ordner `werkzeug`), Musik und Geräusche mit numpy erzeugt. Nach Änderungen `python3 werkzeug/sw_bauen.py` ausführen, dann hochladen.
