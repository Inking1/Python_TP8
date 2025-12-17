from pathlib import Path
from contextlib import contextmanager, ExitStack
from datetime import datetime



class TempFileWriter:
    def __enter__(self):
        self.filepath = Path("temp_manual.txt")
        print(f"[ENTER] Création du fichier {self.filepath}")
        self.f = self.filepath.open("w")
        return self.f

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("[EXIT] Fermeture du fichier")
        self.f.close()
        print("[EXIT] Suppression du fichier temporaire")
        self.filepath.unlink()

        if exc_type:
            print(f"[ERREUR] {exc_type.__name__} : {exc_val}")
        return False 




@contextmanager
def temp_file():
    path = Path("temp_contextlib.txt")
    print(f"[ENTER] Ouverture du fichier {path}")
    f = path.open("w")
    try:
        yield f
    except Exception as e:
        print(f"[ERREUR] {e}")
        raise
    finally:
        print("[EXIT] Fermeture et suppression du fichier")
        f.close()
        path.unlink()





def write_multiple_files(paths):
    with ExitStack() as stack:
        print("[ENTER] Ouverture de plusieurs fichiers")
        files = []
        for p in paths:
            f = stack.enter_context(open(p, "w"))
            print(f"  - Fichier ouvert : {p}")
            files.append(f)

        for f in files:
            f.write("Ligne de test\n")

        print("[EXIT] Tous les fichiers seront fermés automatiquement")






print("\n=== Partie 1 : __enter__ / __exit__ ===")
with TempFileWriter() as f:
    f.write("Contenu temporaire (manuel)\n")

print("\n=== Partie 2 : contextlib.contextmanager ===")
with temp_file() as f:
    f.write("Contenu temporaire (contextlib)\n")

print("\n=== Partie 3 : ExitStack ===")
paths = ["a.txt", "b.txt", "c.txt"]
write_multiple_files(paths)


for p in paths:
    Path(p).unlink()
