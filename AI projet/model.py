# Importation des bibliothèques nécessaires
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score
from sklearn import tree
import matplotlib.pyplot as plt
import joblib

# Charger le dataset
df = pd.read_csv("dataset.csv")

# Convertir les labels texte en valeurs numériques
df["Resultat"] = df["Resultat"].map({"Reussi": 1, "Echoue": 0})

#Séparer features et labels
X = df.drop("Resultat", axis=1)
y = df["Resultat"]

#Division en jeu d’entraînement / test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# Créer et entraîner le modèle
clf = DecisionTreeClassifier()
clf.fit(X_train, y_train)

# Prédictions
y_pred = clf.predict(X_test)

# Exactitude
accuracy = accuracy_score(y_test, y_pred)
print(f"Exactitude du modèle : {accuracy * 100:.2f}%")

# Affichage de l'arbre de décision
plt.figure(figsize=(20, 10))
tree.plot_tree(
    clf,
    feature_names=X.columns,
    class_names=["Echoue", "Reussi"],
    filled=True
)
plt.show()

# Sauvegarde du modèle
joblib.dump(clf, "model.pkl")
