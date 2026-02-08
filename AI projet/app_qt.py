import sys
import joblib
import pandas as pd
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_interface import Ui_Resultatscolaire

# Charger le modèle entraîné
model = joblib.load("model.pkl")


class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Resultatscolaire()
        self.ui.setupUi(self)

        # Connecter Bouton 
        self.ui.pushButton.clicked.connect(self.on_predict)

    def on_predict(self):
        try:
            # Lire les entrées directement
            math = float(self.ui.lineEdit_math.text())
            info = float(self.ui.lineEdit_informatique.text())
            ang  = float(self.ui.lineEdit_anglais.text())
            sci  = float(self.ui.lineEdit_science.text())
            ar   = float(self.ui.lineEdit_arabe.text())

            # Valider les valeurs 0–20
            for val in (math, info, ang, sci, ar):
                if val < 0 or val > 20:
                    self.show_result("Les notes doivent être entre 0 et 20", "orange")
                    return

            # Préparer les entrées pour le modèle
            df = pd.DataFrame(
                [[math, info, ang, sci, ar]],
                columns=["Math", "Informatique", "Anglais", "Science", "Arabe"]
            )

            result = model.predict(df)[0]
            print("DEBUG:", result)

            # Interpréter le résultat
            if str(result).lower() in ("1", "reussi", "réussi"):
                self.show_result("Félicitations! Réussi!", "#2e7d32")
            else:
                self.show_result("Échoué, bonne chance la prochaine fois.", "#c62828")

        except ValueError:
            self.show_result("⚠️ Entrez des nombres valides (0–20)", "orange")

    def show_result(self, text, color):
        self.ui.label_result.setText(text)
        self.ui.label_result.setStyleSheet(f"color: {color}; font-weight: bold;")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())



