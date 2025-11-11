from PyQt5.QtCore import Qt, QSize
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtWidgets import QVBoxLayout, QWidget, QLabel

from app.ui.TopButtons import TopButtons


class MainWindow(QWidget):
    """Класс, отвечающий за отображение главного окна"""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Кодовое имя \"Невыспыши\"")
        self.setGeometry(300, 300, 600, 400)
        main_layout = QVBoxLayout()

        # создание контейнера для картинки
        self.label = QLabel()
        self.label.setPixmap(QPixmap())
        ###

        # кнопки открыть и сохранить
        self.buttons = TopButtons(self.label)

        main_layout.addLayout(self.buttons.buttons_layout)
        main_layout.addLayout(self.buttons.channel_layout)
        main_layout.addWidget(self.label, 1)
        self.label.setAlignment(Qt.AlignHCenter)
        self.setLayout(main_layout)
