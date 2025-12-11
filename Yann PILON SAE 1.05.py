import tkinter as tk
from tkinter import filedialog
def choisir_fichier():
    # Ouvre une boîte de dialogue pour sélectionner un fichier
    chemin_fichier = filedialog.askopenfilename(title="Sélectionner un fichier")
    
    # Affiche le chemin du fichier sélectionné
    if chemin_fichier:
        label_chemin.config(text=f"Fichier sélectionné : {chemin_fichier}")
    else:
        label_chemin.config(text="Aucun fichier sélectionné")

    with open(f"{chemin_fichier}","r", encoding="utf-8") as f:
        lignes=f.read().splitlines()
        début=lignes[2].split(":")[1]
        fin=lignes[3].split(":")[1]
        séance=lignes[4].split(":")[1]
        localisation=lignes[5].split(":")[1]
        description=lignes[6].split(":", 1)[1]
        options={
            "séance": séance,
            "début": début,
            "fin": fin,
            "localisation": localisation,
            "description": description
        }

    print("Que veux-tu afficher? :(séance,début,fin,localisation,description)")
    choix=input("rep: ")
    a=choix.split(",")
    resultat=" ".join([f"{a}:{options[a]}" for a in a])
    print(resultat)
    f = open('monFichier.csv', 'w')
    f.write(resultat)

    f.close()
    
def quitter():
    # Ferme la fenêtre principale proprement
    fenetre.destroy()

# Création de la fenêtre principale
fenetre = tk.Tk()
fenetre.title("Sélectionner un fichier")
fenetre.geometry("400x200")

# Ajout d'un bouton pour ouvrir le dialogue de sélection de fichier
btn_choisir_fichier = tk.Button(fenetre, text="Choisir un fichier", command=choisir_fichier)
btn_choisir_fichier.pack(pady=20)

# Label pour afficher le chemin du fichier
label_chemin = tk.Label(fenetre, text="Aucun fichier sélectionné")
label_chemin.pack(pady=20)

# Ajout du bouton "Quitter"
btn_quitter = tk.Button(fenetre, text="Quitter", command=quitter)
btn_quitter.pack(pady=20)

# Lancer l'interface graphique
fenetre.mainloop()
