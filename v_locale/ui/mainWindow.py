# ----- Importation des modules -----
# Modules généraux
from PySide6.QtWidgets import (
    QWidget, QLabel, QPushButton, QStackedWidget,
    QHBoxLayout, QVBoxLayout
)
from PySide6.QtCore import Qt, QTimer, QDateTime
from PySide6.QtGui import QPixmap, QGuiApplication
# Modules persos
from ui.selectWindow import SelectFile
# ----- Fin d'importation des modules -----


class MainWindow(QWidget):
    '''
    Classe contenant la page principale
    '''
    def __init__(self):
        '''
        Constructeur de la classe
        '''
        super().__init__()
        # Titre de la page
        self.setWindowTitle("MRLIW-DataViewer")
        self.setStyleSheet("font-size: 14px; background-color: #1e114e;")
        # Récupération de la taille de l'écran (zone utile)
        screen = QGuiApplication.primaryScreen
        self.resolution = screen.availableGeometry()
        # ----- Header de la page -----
        # Logo
        logo = QLabel()
        pixmap = QPixmap("ui/img/logo_simplifie.png")
        logo.setPixmap(pixmap)
        logo.resize(pixmap.width(), pixmap.height())
        # Titre
        title = QLabel("DataViewer")
        title.setStyleSheet("font-size: 36px; color: blue;")
        title.setAlignment(Qt.AlignCenter)
        # Séparateur (header)
        self.header_separator = QLabel("")
        self.header_separator.setStyleSheet("border: 2px solid black;")
        # Mise en page du header
        title_layout = QHBoxLayout()
        title_layout.addWidget(logo)
        title_layout.addWidget(title)
        title_layout.addWidget(QLabel(""))
        header_layout = QVBoxLayout()
        header_layout.addLayout(title_layout)
        header_layout.addWidget(self.header_separator,
                                alignment=Qt.AlignCenter)
        # ----- Fin du header -----
        # ----- Zone centrale (pages) -----
        # Initialisation des pages
        self.pages = QStackedWidget()
        self.select_page = SelectFile(self)
        self.pages.addWidget(self.select_page)
        # ----- Fin de la zone centrale -----
        # ----- Footer de la page -----
        # Style des boutons
        btn_style = """
                    QPushButton {
                        font-size: 18px;
                        font-family: Arial;
                        color: black;
                        background-color: #dedede;
                    }
                    QPushButton:hover{
                        background-color: #c4c4c4;
                    }
                    """
        # Séparateur (footer)
        self.footer_separator = QLabel("")
        self.footer_separator.setStyleSheet("border: 2px solid black;")
        # Date et heure
        self.label_datetime = QLabel()
        self.update_datetime()
        self.label_datetime.setStyleSheet("font-size: 18px;")
        timer = QTimer(self)
        timer.timeout.connect(self.update_datetime)
        timer.start(1000)
        # Bouton quitter
        quit_btn = QPushButton("Quitter")
        quit_btn.setFixedSize(120, 50)
        quit_btn.setStyleSheet(btn_style)
        quit_btn.clicked.connect(self.close)
        # Mise en page du footer
        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.label_datetime)
        btn_layout.addWidget(quit_btn)
        footer_layout = QVBoxLayout()
        footer_layout.addWidget(self.footer_separator,
                                alignment=Qt.AlignCenter)
        footer_layout.addLayout(btn_layout)
        # ----- Fin du footer -----
        # ----- Layout général -----
        main_layout = QVBoxLayout(self)
        main_layout.addLayout(header_layout)
        main_layout.addWidget(self.pages, stretch=1)
        main_layout.addLayout(footer_layout)
        # ----- Fin du layout général -----

    def update_datetime(self):
        '''
        Fonction de maj de date et heure
        '''
        now = QDateTime.currentDateTime()
        self.label_datetime.setText(now.toString("dd/MM/yyyy - HH:mm:ss"))

    def resizeEvent(self, event):
        '''
        Méthode au redimensionnement de la fenêtre
        '''
        super().resizeEvent(event)
        # Maj de la taille des séparateurs
        width = round(self.width() * 0.8)
        self.header_separator.setFixedSize(width, 2)
        self.footer_separator.setFixedSize(width, 2)

    def showEvent(self, event):
        '''
        Méthode à l'affichage de la fenêtre
        '''
        super().showEvent(event)
        # Maj de la taille des séparateurs
        width = round(self.width() * 0.8)
        self.header_separator.setFixedSize(width, 2)
        self.footer_separator.setFixedSize(width, 2)

    def adapt_width(self, width: int) -> int:
        """
        Renvoi une largeur adaptée à celle passée en paramètre en fonction
        de la largeur de l'écran
        :param width: largeur à adapter en pixel
        :return new_width: largeur adaptée en pixel
        """
        new_width = round(width * self.resolution.width() / 1440)
        return new_width

    def adapt_height(self, height: int) -> int:
        """
        Renvoi une hauteur adaptée à celle passée en paramètre en fonction
        de la hauteur de l'écran
        :param height: hauteur à adapter en pixel
        :return new_height: hauteur adaptée en pixel
        """
        new_height = round(height * self.resolution.height() / 1024)
        return new_height

    def adapt_size(self, size: int) -> int:
        """
        Renvoi une taille adaptée à celle passée en paramètre en fonction
        de la taille de l'écran
        Cette taille est calculée en fonction du coeff minimum entre
        la largeur et la hauteur de l'écran
        :param size: Taille à adapter en pixel
        :return new_size: taille adaptée en pixel
        """
        coeff_height = self.resolution.height() / 1024
        coeff_width = self.resolution.width() / 1440
        if coeff_height < coeff_width:
            new_size = round(size * coeff_height)
        else:
            new_size = round(size * coeff_width)
        return new_size
