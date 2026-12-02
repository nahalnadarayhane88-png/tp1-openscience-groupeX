import pandas as pd
import matplotlib.pyplot as plt

# 1. Charger les données
fichier = "data/croissance_bacterienne.csv"
df = pd.read_csv(fichier)

# 2. Afficher les données
print("Données de croissance bactérienne :")
print(df)

# 3. Vérifier les données
print("\nInformations sur les données :")
print(df.info())

# 4. Tracer la courbe de croissance
plt.figure(figsize=(8, 5))
plt.plot(df["Temps_h"], df["DO600"],
         marker="o", label="Croissance bactérienne")

plt.xlabel("Temps (heures)")
plt.ylabel("Densité optique (DO600)")
plt.title("Courbe de croissance bactérienne")
plt.legend()
plt.grid(True)

# 5. Afficher le graphique
plt.savefig("courbe_croissance.png")
plt.show()
