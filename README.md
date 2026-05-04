# Helft Alina

Statische Lernplattform zur Vorbereitung auf die mündliche Nachprüfung in **Java OOP** an der DHBW Ravensburg. Auf Alinas konkrete Defizite aus der Klausureinsicht (04.05.2026) zugeschnitten.

**Live:** [GitHub Pages – nach Aktivierung](https://luggels.github.io/Helft_Alina/)

## Was drin ist

- **Defizit-Analyse** — was in der Original-Klausur schiefging und warum
- **Rekonstruierte Originalklausur** (10 Aufgaben) mit Live-Checker im Browser
- **8 Defizit-Übungen** (else-Block, Comparable, instanceof, null-Check, Konstruktor-Verkettung, static vs. Instanz, Exception-Message, super.enter)
- **2 Probeklausuren** in anderen Domänen, gleiche Struktur (Zoo, Library)
- **Soll-Lösung** für die Originalklausur
- **14-Tage-Trainingsplan** auf dem Dashboard

## Design

Catppuccin Mocha. Nachgebildet im Stil der DHBW-Klausur-Oberfläche (Sidebar, Aufgabenraster mit nummerierten Kreisen, rote Akzente).

## Stack

Reines HTML + CSS + JS. Keine Build-Pipeline. Direkt auf GitHub Pages deploybar.

## Lokal öffnen

```bash
cd Helft_Alina
python3 -m http.server 8000
# → http://localhost:8000
```

## Struktur

```
Helft_Alina/
├── index.html              # Landing
├── defizite.html           # Defizit-Analyse
├── dashboard.html          # 14-Tage-Plan + Theoriefragen
├── kurse.html              # Kursübersicht
├── klausuren/
│   ├── 24-04-2026.html     # Originalklausur (rekonstruiert)
│   ├── probe-zoo.html      # Probeklausur Zoo
│   └── probe-library.html  # Probeklausur Library
├── aufgaben/
│   ├── index.html
│   ├── 01-else-block.html
│   ├── 02-comparable.html
│   └── ... (08)
├── solutions/
│   └── 24-04-2026.html     # Soll-Lösung
└── assets/
    ├── css/catppuccin.css
    └── js/check.js
```

## Quelle

Die Defizite stammen aus einer Klausureinsicht (Zoom-Aufzeichnung 04.05.2026, 41 min) zwischen Steffen Merk (Dozent) und Alina Wagner (Studentin). Aufgabenstellung und Klassenmodell wurden aus dem Transkript + Bildschirminhalten rekonstruiert.

## Lizenz

Unlizenziert / privat. Aufgaben und Klausurinhalte sind didaktische Rekonstruktionen, kein Originaltext der DHBW.
