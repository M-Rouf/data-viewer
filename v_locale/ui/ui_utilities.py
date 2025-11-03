# ----- Importation des modules -----
# Modules généraux
from PySide6.QtWidgets import (
    QWidget, QPushButton, QScrollArea, QFrame,
    QSizePolicy, QVBoxLayout
)
from PySide6.QtCore import Qt
# ----- Fin d'importation des modules -----


# ---- Classe contenant l'afficheur de la liste de données -----
class DataList(QWidget):

    def __init__(self,
                 main_window: QWidget,
                 width: int,
                 height: int,
                 multi_choice:
                 bool = False
                 ):
        """
        Constructeur de la classe
        Parameters:
        width -> Largeur du widget
        Height -> Hauteur du widget
        multi_choice -> Défini si plusieurs bouton peuvent être sélectionnés
        """
        super().__init__()
        # Récupération de la fenêtre principale
        self.main_window = main_window
        # Récupération du paramètre de choix multiple
        self.multi_choice = multi_choice
        # Taille fixe du widget
        self.setFixedSize(width, height)
        # Couleur de fond blanche et bord gris
        self.setStyleSheet("""
                           background-color: white;
                           border: 1px solid #848484;
                           """)
        # ----- Création des boutons -----
        # Hauteur des boutons
        self.btn_height = self.main_window.adapt_height(40)
        # Taille de police des boutons
        text_size = self.main_window.adapt_size(16)
        # Style par défaut des boutons
        self.default_style = "QPushButton {"
        self.default_style += "font-size: " + str(text_size) + ";"
        self.default_style += "font-family: Arial;"
        self.default_style += "color: black;"
        self.default_style += "background-color: white;"
        self.default_style += "border: 0px solid white;"
        self.default_style += "}"
        self.default_style += "QPushButton:hover{"
        self.default_style += "background-color: #efefef;"
        self.default_style += "}"
        # Style cliqué
        self.clicked_style = "QPushButton {"
        self.clicked_style += "font-size: " + str(text_size) + ";"
        self.clicked_style += "font-family: Arial;"
        self.clicked_style += "color: white;"
        self.clicked_style += "background-color: #004ab8;"
        self.clicked_style += "border: 0px solid #004ab8;"
        self.clicked_style += "}"
        self.clicked_style += "QPushButton:hover{"
        self.clicked_style += "background-color: #0066ff;"
        self.clicked_style += "}"
        # Tableau contenant l'état des boutons
        self.btn_state = []
        # Tableau contenant les boutons
        self.btn = []
        # Widget/layout contenant les boutons
        content = QWidget()
        content.setStyleSheet("""
                              background-color: white;
                              border: 0px solid white;
                              """)
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(1)
        # Création des boutons (30)
        for i in range(30):
            self.btn_state.append(False)
            self.btn.append(QPushButton(""))
            self.btn[i].setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
            self.btn[i].setFixedHeight(self.btn_height)
            self.btn[i].setVisible(False)
            self.btn[i].clicked.connect(lambda checked, i=i: self.on_click(i))
            content_layout.addWidget(self.btn[i])
        # On pousse le contenu vers le haut lorsque la hauteur est plus petite
        content_layout.addStretch()
        # Création du scroll
        scroll = QScrollArea(self)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setWidgetResizable(True)
        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setWidget(content)
        # Layout principal
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(6, 6, 6, 6)
        main_layout.setSpacing(4)
        # Ajout du scroll à la fenêtre principale
        main_layout.addWidget(scroll)

    def on_click(self, i):
        """
        Action au click du bouton
        :param i: numéro du bouton clické
        """
        # Cas ou on est pas sur un multichoix
        if not self.multi_choice:
            # On repasse les boutons clickés en normal
            for j in range(len(self.btn_state)):
                if self.btn_state[j]:
                    self.btn_state[j] = False
                    self.btn[j].setStyleSheet(self.default_style)
        # On passe ensuite le bouton clické en mode clické
        self.btn_state[i] = True
        self.btn[i].setSyleSheet(self.clicked_style)
