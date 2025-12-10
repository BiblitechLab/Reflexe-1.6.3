import os

path = r"C:\Users\caelan\Desktop\jeu REFLEXE\musi"

files = [f for f in os.listdir(path) if f.lower().endswith((".wav", ".mp4", "mp3"))]

print("Fichiers trouvés :")
for f in files:
    print(" -", f)
