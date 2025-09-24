# Observations et conseils - Dataset Wine

## 1️⃣ Histogramme de l’alcool
![Histogramme Alcool](histogram_alcohol.png)

- La majorité des vins ont un taux d’alcool compris entre 12 et 14.  
- Quelques vins ont un alcool plus faible (<12) ou plus élevé (>14), ce qui peut influencer les modèles si on ne normalise pas les données.  

**Conseil** : Normaliser ou standardiser la variable `Alcohol` avant l’analyse ou le clustering.

---

## 2️⃣ Boxplot de l’intensité de couleur
![Boxplot Intensité Couleur](boxplot_color.png)

- La médiane est autour de 5–6, mais quelques vins présentent une intensité très élevée → valeurs extrêmes.  

**Conseil** : Vérifier si ces outliers sont des erreurs ou apportent une information intéressante. Ils peuvent affecter les algorithmes sensibles aux valeurs extrêmes.

---

## 3️⃣ Scatter plot "Alcohol vs Malic_acid"
![Scatter Alcohol vs Malic_acid](scatter_alcohol_malic.png)

- Certains vins avec un taux d’alcool élevé ont une acidité malique plus faible.  
- Cela peut indiquer une relation inverse partielle entre ces deux variables.  

**Conseil** : Cette corrélation peut être utilisée pour sélectionner les variables avant un modèle de classification ou pour mieux comprendre la composition chimique.

---

## 4️⃣ Moyenne d’alcool par classe
![Bar chart Moyenne Alcool par Classe](bar_alcohol_class.png)

- La Classe 1 semble avoir un alcool légèrement plus faible que la Classe 2 et 3.  

**Conseil** : La variable `Alcohol` peut aider à distinguer certaines classes de vin. Elle peut être priorisée dans un modèle de classification.

---

## 5️⃣ Conseils généraux pour l’exploration
- Toujours visualiser chaque variable avant de lancer un modèle.  
- Repérer les outliers et décider s’ils doivent être conservés ou non.  
- Vérifier les corrélations entre variables pour guider le choix des features.  
- Documenter tes observations dans le repo Git avec **captures d’écran des graphiques + interprétation**.
