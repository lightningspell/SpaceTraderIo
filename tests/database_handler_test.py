"""This programm is used to test the database_handler programm.
"""
import pytest

"""
Struktur:
Zu testen ist (Unittest):
- Agenten hinzufügen und bekommen -> Mit State
- Waypoint hinzufügen und bekommen -> Auch mit Traits und Systems und Orbitale
- Spacereset -> Add und current_reset
- Factionen -> Hinzufügen

Herausforderungen:
- Datenbank nur lesen nicht direkt schreiben.
- CI/CD durchlauf auch ohne Datenbank ermöglichen
- API nicht aufrufen sondern nur mocken

Vorgehen:
1. pyproject.toml für den richtigen pfad
2. API und DB Mock antworten aufsetzen
"""