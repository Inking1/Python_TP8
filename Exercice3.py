import csv
from datetime import datetime


# Gestionnaire de contexte BatchProcessor


class BatchProcessor:
    def __init__(self, csv_path, log_path="journal.log"):
        self.csv_path = csv_path
        self.log_path = log_path
        self.csv_file = None
        self.log_file = None

    def __enter__(self):
        try:
            self.csv_file = open(self.csv_path, mode="r", newline="", encoding="utf-8")
        except Exception as e:
            raise IOError(f"Erreur d'ouverture du fichier CSV : {e}")

        try:
            self.log_file = open(self.log_path, mode="a", encoding="utf-8")
        except Exception as e:
            self.csv_file.close()
            raise IOError(f"Erreur d'ouverture du fichier log : {e}")

        self._log("Début du traitement batch")
        self.reader = csv.reader(self.csv_file)
        return self

    def traiter(self):
        try:
            for i, row in enumerate(self.reader, start=1):
                self._log(f"Début traitement ligne {i}")
                print(f"Traitement simulé : {row}")
                self._log(f"Fin traitement ligne {i}")
        except Exception as e:
            self._log(f"Erreur pendant le traitement : {e}")
            raise

    def _log(self, message):
        timestamp = datetime.now()
        self.log_file.write(f"[{timestamp}] {message}\n")
        self.log_file.flush()

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type:
            self._log(f"Exception détectée : {exc_type.__name__} — {exc_value}")

        self._log("Fin du traitement batch")

        if self.csv_file:
            self.csv_file.close()

        if self.log_file:
            self.log_file.close()

        return False  


# Exemple d'utilisation




try:
    with BatchProcessor("operations.csv") as batch:
        batch.traiter()
except Exception as e:
    print("Erreur capturée dans le programme principal :", e)
