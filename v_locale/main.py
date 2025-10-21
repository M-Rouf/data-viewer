# ----- Importation des modules -----
# Modules généraux
import sys
from PySide6.QtWidgets import QApplication
# Modules persos
from ui.mainWindow import MainWindow
# ----- Fin d'importation des modules


class myApp:
    '''
    Classe contenant mon application MRLIW
    '''
    def __init__(self):
        # Création de l'app Qt
        app = QApplication(sys.argv)
        # Lancement de l'IHM
        root = MainWindow()
        # Affichage de l'IHM en plein écran
        root.showMaximized()
        # Attente de fermeture de l'IHM (fin du programme)
        sys.exit(app.exec_())


# ----- Programme principale -----
if __name__ == "__main__":
    # Lancement de l'application
    MRLIW_DataViewer = myApp()
