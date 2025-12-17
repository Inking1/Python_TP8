from datetime import datetime
from contextlib import ExitStack


# =========================
# Partie 1 — Gestionnaire de contexte : Connexion simulée


class ConnectionManager:
    def __init__(self, service_name):
        self.service_name = service_name
        self.connected = False

    def __enter__(self):
        self.connected = True
        print(f"[{datetime.now()}] Connexion à {self.service_name} établie.")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.connected = False
        print(f"[{datetime.now()}] Déconnexion de {self.service_name}.")
        if exc_type:
            print(f"[ERREUR] {exc_type.__name__} — {exc_value}")
        return False  # ne masque pas l'exception



# Partie 2 — Composition avec ExitStack


def executer_tache(service_name, message, provoquer_erreur=False):
    with ExitStack() as stack:
        log = stack.enter_context(open("log.txt", "a", encoding="utf-8"))
        conn = stack.enter_context(ConnectionManager(service_name))

        log_entry = f"[{datetime.now()}] {message} sur {conn.service_name}\n"
        log.write(log_entry)
        print("Log écrit dans le fichier.")

        if provoquer_erreur:
            raise RuntimeError("Erreur de traitement simulée")

        print("Tâche exécutée avec succès.")



# Partie 3 — Exemple d'utilisation


print("\n=== Cas normal ===")
try:
    executer_tache("Serveur X", "Traitement effectue")
except Exception as e:
    print("Exception capturee :", e)

print("\n=== Cas avec erreur ===")
try:
    executer_tache("Base Y", "Operation critique", provoquer_erreur=True)
except Exception as e:
    print("Exception capturee :", e)
