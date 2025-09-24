import pandas as pd
import matplotlib.pyplot as plt

#Définition des noms des colonnes
columns = ["Class", "Alcohol", "Malic_acid", "Ash", "Alcalinity_of_ash", "Magnesium",
    "Total_phenols", "Flavanoids", "Nonflavanoid_phenols", "Proanthocyanins",
    "Color_intensity", "Hue", "OD280/OD315_of_diluted_wines", "Proline"]

#Chargement du dataset
df = pd.read_csv("wine.data", header=None, names=columns)

#Histogramme (distribution d'une variable)
plt.hist(df["Alcohol"], bins=20, color="skyblue", edgecolor="black")
plt.title("Répartition de l'Alcool")
plt.xlabel("Taux d'Alcool")
plt.ylabel("Fréquence")
# Sauvegarder le graphique dans le dossier du projet
plt.savefig("histogram_alcohol.png")  # nom du fichier
plt.show()

#Boxplot (détecter les valeurs extrêmes)
plt.boxplot(df["Color_intensity"])
plt.title("Distribution de l'intensité de la couleur")
plt.ylabel("Intensité de couleur")
plt.savefig("boxplot_color.png")
plt.show()

#Nuage de points (corrélation entre 2 variables)
plt.scatter(df["Alcohol"], df["Malic_acid"], alpha=0.6, color="red")
plt.title("Alcool vs Acidité Malique")
plt.xlabel("Taux d'Alcool")
plt.ylabel("Acidité Malique")
plt.savefig("scatter_alcohol_malic.png")
plt.show()

#Moyenne de l'alcool par classe de vin
df.groupby("Class")["Alcohol"].mean().plot(kind="bar", color=["blue","green","orange"])
plt.title("Moyenne de l'Alcool par Classe de vin")
plt.xlabel("Classe")
plt.ylabel("Taux moyen d'Alcool")
plt.savefig("bar_alcohol_class.png")
plt.show()