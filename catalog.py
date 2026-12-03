"""Lädt, prüft und ergänzt die Vorstellungen von CinemaDesk."""

from datetime import datetime
from math import isfinite
from pathlib import Path

# Die Filmdatei wird im selben Ordner wie dieses Modul gesucht.
MOVIES_FILE = Path(__file__).with_name("movies.txt")

# Jeder Saal hat ein festes Format und genau 50 Sitzplätze.
HALL_FORMATS = {
    1: "2D",
    2: "2D",
    3: "2D",
    4: "3D",
    5: "3D",
}
HALL_CAPACITY = 50


# ---------- User Story 2: Datensätze prüfen ----------

def parse_movie_line(line):
    """Prüft eine Zeile und liefert ein Vorstellungs-Dictionary."""
    # Die acht Felder sind in der Datei durch Semikolons getrennt.
    parts = line.strip().split(";")

    if len(parts) != 8:
        raise ValueError("Eine Vorstellung muss genau 8 Felder enthalten.")

    # Durch Grossbuchstaben gelten v001 und V001 als dieselbe ID.
    movie_id = parts[0].strip().upper()
    title = parts[1].strip()
    time = parts[3].strip()
    movie_format = parts[4].strip().upper()

    try:
        # Textwerte werden für Berechnungen in Zahlen umgewandelt.
        hall = int(parts[2])
        base_price = float(parts[5].replace(",", "."))
        capacity = int(parts[6])
        sold = int(parts[7])
    except ValueError:
        raise ValueError("Saal, Preis oder Sitzplatzangaben sind ungültig.")

    if movie_id == "" or title == "":
        raise ValueError("Vorstellungs-ID und Titel dürfen nicht leer sein.")

    # Die Saalnummer wird vor dem Nachschlagen des Formats geprüft.
    if hall not in HALL_FORMATS:
        raise ValueError("Die Saalnummer muss zwischen 1 und 5 liegen.")

    if movie_format not in ("2D", "3D"):
        raise ValueError("Das Format muss 2D oder 3D sein.")

    if movie_format != HALL_FORMATS[hall]:
        raise ValueError(f"Saal {hall} erlaubt nur {HALL_FORMATS[hall]}.")

    # isfinite schliesst Sonderwerte wie nan und unendlich aus.
    if not isfinite(base_price) or base_price < 0:
        raise ValueError("Der Basispreis muss eine endliche Zahl ab 0 sein.")

    if capacity != HALL_CAPACITY:
        raise ValueError("Jeder Saal muss genau 50 Sitzplätze haben.")

    if sold < 0 or sold > capacity:
        raise ValueError("Verkaufte Plätze liegen zwischen 0 und Kapazität.")

    # Uhrzeiten werden geprüft und danach einheitlich formatiert.
    try:
        start_time = datetime.strptime(time, "%H:%M")
    except ValueError:
        raise ValueError("Bitte eine gültige Uhrzeit im Format HH:MM angeben.")

    time = start_time.strftime("%H:%M")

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
    return movie


# ---------- User Story 1: Vorstellungen aus der Datei laden ----------

def load_movies(filename=MOVIES_FILE):
    """Lädt gültige Vorstellungen und meldet fehlerhafte Dateizeilen."""
    movies = []
    movie_ids = []

    try:
        with open(filename, "r", encoding="utf-8") as movie_file:
            # Fehlerhafte Datensätze werden mit Zeilennummer gemeldet.
            for line_number, line in enumerate(movie_file, start=1):
                if line.strip() == "":
                    continue

                try:
                    movie = parse_movie_line(line)

                    # Eine ID darf nur eine Vorstellung bezeichnen.
                    if movie["id"] in movie_ids:
                        raise ValueError("Vorstellungs-ID bereits vorhanden.")

                except ValueError as error:
                    print(f"Zeile {line_number} wird übersprungen: {error}")
                    continue

                # Gültige Vorstellungen werden in der Liste gesammelt.
                movies.append(movie)
                movie_ids.append(movie["id"])

    except FileNotFoundError:
        print("Keine Programmdatei gefunden. Es sind keine Vorstellungen da.")
    except (OSError, UnicodeError) as error:
        print(f"Die Programmdatei konnte nicht gelesen werden: {error}")
        return []

    return movies


# ---------- User Story 3: Vorstellungen ergänzen ----------

def save_movie(movie, filename=MOVIES_FILE):
    """Hängt eine geprüfte Vorstellung an die Datei an."""
    # Die Reihenfolge entspricht genau dem Format beim Einlesen.
    line = (
        f"{movie['id']};{movie['title']};{movie['hall']};"
        f"{movie['time']};{movie['format']};{movie['base_price']:.2f};"
        f"{movie['capacity']};{movie['sold']}"
    )

    try:
        # a+ liest den Inhalt und hängt neue Daten am Ende an.
        with open(filename, "a+", encoding="utf-8") as movie_file:
            movie_file.seek(0)
            content = movie_file.read()

            # Ein neuer Datensatz muss auf einer eigenen Zeile beginnen.
            if content != "" and not content.endswith("\n"):
                movie_file.write("\n")

            movie_file.write(line + "\n")

    except (OSError, UnicodeError) as error:
        print(f"Die Vorstellung konnte nicht gespeichert werden: {error}")
        return False

    return True


def add_movie(movies, filename=MOVIES_FILE):
    """Erfasst und speichert eine neue Vorstellung."""
    movie_ids = []
    for movie in movies:
        movie_ids.append(movie["id"])

    while True:
        print("\n--- Neue Vorstellung ---")
        print("Säle 1-3: 2D | Säle 4-5: 3D | Jeweils 50 Plätze")

        # Die Eingaben folgen der Reihenfolge in der Filmdatei.
        parts = []
        parts.append(input("Vorstellungs-ID (z. B. V006): ").strip())
        parts.append(input("Filmtitel: ").strip())
        parts.append(input("Saalnummer (1-5): ").strip())
        parts.append(input("Startzeit (HH:MM): ").strip())
        parts.append(input("Format (2D/3D): ").strip())
        parts.append(input("Basispreis in CHF: ").strip())
        parts.append(input("Anzahl Sitzplätze (50): ").strip())

        # Die neue Vorstellung hat anfangs keine verkauften Tickets.
        parts.append("0")

        try:
            # Datei und Konsoleneingaben verwenden dieselben Prüfregeln.
            movie = parse_movie_line(";".join(parts))

            if movie["id"] in movie_ids:
                raise ValueError("Diese Vorstellungs-ID existiert schon.")

        except ValueError as error:
            print(f"Ungültige Angaben: {error}")
            print("Bitte die Vorstellung nochmals vollständig eingeben.")
            continue

        if not save_movie(movie, filename):
            return False

        # Nach dem Speichern wird auch die Programmliste ergänzt.
        movies.append(movie)
        print(f"Vorstellung {movie['id']} wurde gespeichert.")
        return True


def admin_menu(movies, filename=MOVIES_FILE):
    """Zeigt das Menü für die Programmverwaltung bis zur Rückkehr."""
    while True:
        print("\n--- Programmverwaltung ---")
        print("1. Neue Vorstellung hinzufügen")
        print("2. Zurück")
        choice = input("Auswahl: ").strip()

        if choice == "1":
            add_movie(movies, filename)
        elif choice == "2":
            return
        else:
            print("Ungültige Auswahl. Bitte 1 oder 2 eingeben.")


# Beim Import durch main.py startet dieses Menü nicht automatisch.
if __name__ == "__main__":
    movies = load_movies()
    admin_menu(movies)
