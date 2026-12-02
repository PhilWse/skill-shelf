---
type: handover
project: KoWi-Übung 3 – Scale-up-Kostenrechnung
date: 2026-11-25 14:00 CET
created: 2026-11-18
revision: 2
mode: update
surface: desktop app with folder
source: Chat „Übung 3 Kostenrechnung“
model: Claude
coverage: full
sensitive: none
status: active
tags: [handover]
---

# Übergabe: KoWi-Übung 3 – Scale-up-Kostenrechnung

> Synthetischer Testfall. Alle Zahlen und Inhalte sind erfunden.

**Zuerst lesen:** CLAUDE.md

## 1. Ziel

Übungsblatt 3 mit Musterlösung für die Vorlesung „Kosten und Wirtschaftlichkeit von Bioprozessen“: Herstellkosten pro Dosis beim Scale-up von 50 L auf 500 L berechnen. Fertig ist es, wenn Blatt, Lösung und Kalkulation konsistent sind und das Blatt zum Druck bereit ist.

**Rahmenbedingungen und feste Vorgaben**
- Aufgaben auf Deutsch, Einheiten nach SI
- Zahlen in der Lösung müssen exakt aus kalkulation.csv stammen
- Maximal 4 Aufgaben, Bearbeitungszeit 90 min

## 2. Wo wir stehen

**Status:** Blatt fertig, Musterlösung für Aufgaben 1–3 geschrieben, Aufgabe 4 fehlt.

- **Erledigt:** uebung_03.md (Aufgaben 1–4); Lösungen 1–3
- **In Arbeit:** Lösung Aufgabe 4 (Sensitivitätsanalyse Medienkosten)
- **Blockiert:** nichts

**Entscheidungen**

| Entscheidung | Warum | Verworfene Optionen |
|---|---|---|
| Scale-up-Exponent 0,6 für Anlagenkosten | Lehrbuchwert, im Vorlesungsskript eingeführt | Exponent 0,7 |
| Sensitivität nur für Medienkosten | Hält Aufgabe 4 in 20 min lösbar | Monte-Carlo über alle Kostenpositionen |

## 3. Dateien

| Pfad / Link | Rolle | Status | Hinweis |
|---|---|---|---|
| uebung_03.md | Übungsblatt | maßgeblich | Aufgaben 1–4 |
| loesung_03.md | Musterlösung | Entwurf | Aufgaben 1–3 fertig |
| kalkulation.csv | Kalkulationsgrundlage | maßgeblich | Alle Zahlen der Lösung stammen hieraus |
| uebung_03_v1.md | alte Fassung | überholt | nicht mehr verwenden |

## 4. Changelog

- 2026-11-25: Lösungen 1–3 geschrieben, Zahlen aus kalkulation.csv übernommen [belegt]
- 2026-11-18: Blatt mit 4 Aufgaben erstellt; v1 hatte 5 Aufgaben und war zu lang [belegt]

## 5. Was schiefging und warum

| Symptom | Ursache | Folge / Vorkehrung |
|---|---|---|
| Herstellkosten in Lösung 2 zunächst um Faktor 10 zu hoch | Volumen in L statt m³ in die Kostenformel eingesetzt [belegt] | Einheiten in jeder Formel ausschreiben |

## 6. Nächste Schritte

1. Lösung zu Aufgabe 4 schreiben (Medienkosten ±20 %, Werte aus kalkulation.csv)
2. Konsistenzcheck: alle Zahlen in loesung_03.md gegen kalkulation.csv prüfen
3. Blatt an Druckstelle senden [Nutzer]

**Offene Fragen**
- Soll Aufgabe 4 zusätzlich eine Grafik verlangen?

## Einstiegs-Prompt

```text
Lies die Übergabe HANDOFF.md und die unter „Zuerst lesen“ genannten Dateien. Bestätige Ziel, aktuellen Stand und nächsten Schritt in höchstens fünf Zeilen. Nenne Abweichungen (fehlende oder geänderte Dateien, blockierende Fragen). Warte dann auf mein Go.
```
