"""Vorstellungen für CinemaDesk aus einer Datei laden und ergänzen."""

from datetime import datetime
from math import isfinite
from pathlib import Path

# Der Pfad wird von catalog.py aus bestimmt, damit movies.txt gefunden wird.
MOVIES_FILE = Path(__file__).with_name("movies.txt")


# ---------- User Story 2: Datensätze prüfen ----------

def parse_movie_line(line):
    """Prüft eine Dateizeile und liefert ein Vorstellungs-Dictionary."""

    # strip entfernt Leerzeichen am Rand und den Zeilenumbruch am Ende.
    # split trennt die Zeile an jedem Semikolon in einzelne Felder.
    parts = line.strip().split(";")

    # Ohne alle acht Felder kann keine vollständige Vorstellung entstehen.
    if len(parts) != 8:
        raise ValueError("Eine Vorstellung muss genau 8 Felder enthalten.")

    # Die Listenpositionen entsprechen der Reihenfolge in movies.txt.
    # Durch Grossbuchstaben gelten V001 und v001 als dieselbe ID.
    movie_id = parts[0].strip().upper()
    title = parts[1].strip()
    time = parts[3].strip()
    movie_format = parts[4].strip().upper()

    # Dateiinhalte sind zuerst Text. Zum Rechnen werden Zahlen benötigt.
    try:
        hall = int(parts[2])

        # Das Ersetzen erlaubt Preise mit Punkt oder Komma bei der Eingabe.
        base_price = float(parts[5].replace(",", "."))

        capacity = int(parts[6])
        sold = int(parts[7])

    except ValueError:
        # Nicht umwandelbarer Text wird als ungültiger Datensatz gemeldet.
        raise ValueError("Saal, Preis oder Sitzplatzangaben sind ungültig.")

    # Auch umgewandelte Werte müssen fachlich sinnvoll sein.
    if movie_id == "" or title == "":
        raise ValueError("Vorstellungs-ID und Titel dürfen nicht leer sein.")

    if hall < 1:
        raise ValueError("Die Saalnummer muss mindestens 1 sein.")

    if movie_format not in ("2D", "3D"):
        raise ValueError("Das Format muss 2D oder 3D sein.")

    # isfinite schliesst unendliche Werte und den Sonderwert nan aus.
    if not isfinite(base_price) or base_price < 0:
        raise ValueError("Der Basispreis muss eine endliche Zahl ab 0 sein.")

    if capacity < 1:
        raise ValueError("Die Sitzplatzanzahl muss mindestens 1 sein.")

    # Es können höchstens so viele Plätze verkauft sein, wie vorhanden sind.
    if sold < 0 or sold > capacity:
        raise ValueError("Verkaufte Plätze liegen zwischen 0 und Kapazität.")

    # %H steht für Stunden und %M für Minuten. 25:80 wäre z. B. ungültig.
    try:
        start_time = datetime.strptime(time, "%H:%M")
    except ValueError:
        raise ValueError("Bitte eine gültige Uhrzeit im Format HH:MM angeben.")

    # Die Ausgabe hat immer dieselbe Form, z. B. 08:00 statt 8:00.
    time = start_time.strftime("%H:%M")

    # Ein Dictionary ordnet jedem Wert einen eindeutigen Feldnamen zu.
    movie = {
        "id": movie_id,
        "title": title,
        "hall": hall,
        "time": time,
        "format": movie_format,
        "base_price": round(base_price, 2),
        "capacity": capacity,
        "sold": sold,
    }

    # Die geprüfte Vorstellung wird an die aufrufende Funktion übergeben.
    return movie


# ---------- User Story 1: Vorstellungen aus movies.txt laden ----------

def load_movies(filename=MOVIES_FILE):
    """Lädt gültige Vorstellungen und meldet fehlerhafte Dateizeilen."""

    movies = []  # Enthält am Ende alle gültigen Vorstellungen.
    movie_ids = []  # Merkt sich IDs, damit keine doppelt geladen werden.

    try:
        # r öffnet zum Lesen; utf-8 unterstützt auch Umlaute in Filmtiteln.
        with open(filename, "r", encoding="utf-8") as movie_file:

            # enumerate zählt die Zeilen für verständliche Fehlermeldungen.
            for line_number, line in enumerate(movie_file, start=1):

                # Eine leere Zeile enthält keine Vorstellung.
                if line.strip() == "":
                    continue

                try:
                    # Die Prüffunktion meldet ungültige Werte mit ValueError.
                    movie = parse_movie_line(line)

                    if movie["id"] in movie_ids:
                        raise ValueError("Vorstellungs-ID bereits vorhanden.")

                except ValueError as error:
                    print(f"Zeile {line_number} wird übersprungen: {error}")

                    # Der Fehler betrifft nur diese Zeile.
                    # continue springt deshalb zur nächsten Dateizeile.
                    continue

                # Erst nach allen Prüfungen werden Vorstellung und ID gemerkt.
                movies.append(movie)
                movie_ids.append(movie["id"])

    except FileNotFoundError:
        # Ohne Datei bleibt die Vorstellungsliste leer.
        print("Keine Programmdatei gefunden. Es sind keine Vorstellungen da.")

    except (OSError, UnicodeError) as error:
        # Lese- oder Zeichenfehler verhindern das Laden der Programmdatei.
        print(f"Die Programmdatei konnte nicht gelesen werden: {error}")
        return []

    return movies


# ---------- User Story 3: Neue Vorstellung speichern ----------

def save_movie(movie, filename=MOVIES_FILE):
    """Hängt eine bereits geprüfte Vorstellung an die Programmdatei an."""

    # Die Werte stehen in derselben Reihenfolge wie beim Einlesen.
    # :.2f schreibt den Preis immer mit zwei Nachkommastellen.
    line = (
        f"{movie['id']};{movie['title']};{movie['hall']};"
        f"{movie['time']};{movie['format']};{movie['base_price']:.2f};"
        f"{movie['capacity']};{movie['sold']}"
    )

    try:
        # a+ erlaubt Lesen und hängt neue Daten immer am Dateiende an.
        with open(filename, "a+", encoding="utf-8") as movie_file:

            # seek(0) setzt die Leseposition auf den Anfang der Datei.
            movie_file.seek(0)
            content = movie_file.read()

            # Jede Vorstellung braucht eine eigene Zeile. Falls nötig,
            # wird nach dem bisherigen Inhalt ein Zeilenumbruch ergänzt.
            if content != "" and not content.endswith("\n"):
                movie_file.write("\n")

            # Die neue Vorstellung wird mit einem Zeilenumbruch gespeichert.
            movie_file.write(line + "\n")

    except (OSError, UnicodeError) as error:
        print(f"Die Vorstellung konnte nicht gespeichert werden: {error}")
        return False  # Meldet, dass das Speichern fehlgeschlagen ist.

    return True  # Die Vorstellung wurde erfolgreich gespeichert.


def add_movie(movies, filename=MOVIES_FILE):
    """Fragt eine neue Vorstellung ab und ergänzt Datei und Programmliste."""

    # Die vorhandenen IDs werden zum Prüfen der neuen ID benötigt.
    movie_ids = []

    for movie in movies:
        movie_ids.append(movie["id"])

    # Bei ungültigen Angaben beginnt die Erfassung nochmals von vorne.
    while True:
        print("\n--- Neue Vorstellung ---")

        # Die Eingaben werden in der Reihenfolge der Dateifelder gesammelt.
        parts = []
        parts.append(input("Vorstellungs-ID (z. B. V003): ").strip())
        parts.append(input("Filmtitel: ").strip())
        parts.append(input("Saalnummer: ").strip())
        parts.append(input("Startzeit (HH:MM): ").strip())
        parts.append(input("Format (2D/3D): ").strip())
        parts.append(input("Basispreis in CHF: ").strip())
        parts.append(input("Anzahl Sitzplätze: ").strip())

        # Eine neue Vorstellung hat noch keine verkauften Tickets.
        parts.append("0")

        try:
            # join verbindet die Eingaben mit Semikolons zu einer Zeile.
            # So gelten dieselben Prüfungen wie beim Laden aus der Datei.
            movie = parse_movie_line(";".join(parts))

            if movie["id"] in movie_ids:
                raise ValueError("Diese Vorstellungs-ID existiert schon.")

        except ValueError as error:
            print(f"Ungültige Angaben: {error}")
            print("Bitte die Vorstellung nochmals vollständig eingeben.")
            continue

        # Bei einem Speicherfehler wird die Programmliste nicht verändert.
        if not save_movie(movie, filename):
            return False

        # Nach dem Speichern ist die Vorstellung auch sofort in der Liste.
        movies.append(movie)

        print(f"Vorstellung {movie['id']} wurde gespeichert.")
        return True


def admin_menu(movies, filename=MOVIES_FILE):
    """Zeigt das Admin-Menü, bis die Rückkehr ausgewählt wird."""

    # Nach jeder Aktion erscheint das Menü erneut, bis return es beendet.
    while True:
        print("\n--- Programmverwaltung ---")
        print("1. Neue Vorstellung hinzufügen")
        print("2. Zurück")

        # strip entfernt versehentlich eingegebene Leerzeichen am Rand.
        choice = input("Auswahl: ").strip()

        if choice == "1":
            add_movie(movies, filename)

        elif choice == "2":
            return  # Beendet das Menü und kehrt zum Aufrufer zurück.

        else:
            print("Ungültige Auswahl. Bitte 1 oder 2 eingeben.")


# Beim direkten Start werden zuerst die Vorstellungen geladen.
# Beim Import durch ein anderes Modul wird dieser Startteil übersprungen.
if __name__ == "__main__":
    movies = load_movies()
    admin_menu(movies)
