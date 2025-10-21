# ----- Importation des modules -----
# Modules généraux
from PySide6.QtWidgets import QWidget, QLabel, QVBoxLayout
from PySide6.QtCore import Qt
# Modules persos
# ----- Fin d'importation des modules -----


class SelectFile(QWidget):
    '''
    Page de sélection du fichier de données à traiter
    '''

    def __init__(self, main_window):
        '''
        Constructeur de la classe
        '''
        super().__init__()
        self.main_windoww = main_window
        # Création du label
        label = QLabel("Sélection du fichier à traiter")
        # Layout
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel(""))
        layout.addWidget(label, alignment=Qt.AlignCenter)
