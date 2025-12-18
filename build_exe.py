import os
import shutil
import subprocess
import sys

def clean_and_build():
    # 1. Alte Ordner löschen
    folders = ['build', 'dist', '__pycache__']
    for folder in folders:
        if os.path.exists(folder):
            print(f"Lösche {folder}...")
            shutil.rmtree(folder)
    
    # 2. Spec-Datei löschen
    if os.path.exists('main.spec'):
        os.remove('main.spec')

    print("--- System gereinigt ---")

    # 3. PyInstaller Befehl ausführen
    # Wir fügen alle Dateien explizit hinzu, damit nichts vergessen wird
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconsole",
        "--onefile",
        "--clean",
        "--name", "Pro_Global_Network_Tool",
        "main.py"
    ]
    
    print("Starte Build-Prozess (bitte warten)...")
    subprocess.run(cmd)
    print("\n✅ FERTIG! Deine neue EXE liegt im Ordner 'dist'.")

if __name__ == "__main__":
    clean_and_build()