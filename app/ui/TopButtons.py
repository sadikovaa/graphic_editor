from PyQt5.QtCore import QSize
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import QPushButton, QFileDialog, QHBoxLayout, QWidget, QLabel, QCheckBox

from app.logic.FileWriter import FileWriter
from app.logic.FileReader import FileReader
from app.ui.AlertDialog import AlertDialog
from app.ui.ColorDimList import ColorDimList


class TopButtons(QWidget):
    """Контейнер, содержащий кнопки открыть и сохранить файл"""

    def __init__(self, label: QLabel):
        super().__init__()
        self.color_dimensions_list = ColorDimList()
        self.current_dim = 'RGB'
        self.file_info = None
        self.label = label
        self.buttons_layout = QHBoxLayout()

        open_file_button = QPushButton("Open file")
        save_file_button = QPushButton("Save file")
        self.buttons_layout.addWidget(open_file_button, 3)
        self.buttons_layout.addWidget(save_file_button, 3)

        self.init_color_dims()
        open_file_button.clicked.connect(self.open_file)
        save_file_button.clicked.connect(self.save_file)
        self.channel_layout = QHBoxLayout()
        self.color_dim_activated('RGB')
        self.color_dimensions_list.channelChanged.connect(self.channel_changed)

    def open_file(self):
        # получение полного пути, для последующего чтения
        file_path, mime_type = QFileDialog.getOpenFileName(self, 'Open File', './', "All files (*.*)")
        if file_path:
            try:
                self.file_info = FileReader(file_path)
                self.redraw_picture()
            except Exception as e:
                AlertDialog(str(e)).show()
        else:
            AlertDialog('Файл не выбран').show()

    def save_file(self):
        if self.file_info:
            try:
                name, _ = QFileDialog.getSaveFileName(self, 'Save File', './', "PNM (*.pnm)")
                file_saver = FileWriter(
                    name, self.file_info.file_type, self.file_info.width, self.file_info.height,
                    self.file_info.max_color_value,
                    self.label.pixmap().toImage()
                )
            except Exception as e:
                AlertDialog(str(e)).show()
        else:
            AlertDialog('Нет содержимого доступного для созранения').show()

    def redraw_picture(self):
        image = QImage(QSize(self.file_info.width, self.file_info.height), QImage.Format_RGB32)

        for x in range(self.file_info.width):
            for y in range(self.file_info.height):
                image.setPixelColor(x, y, self.file_info.matrix[y][x].get_qcolor(self.current_dim))
        self.label.setPixmap(QPixmap.fromImage(image))
        self.label.update()

    def init_color_dims(self):
        self.color_dimensions_list.init_list()
        self.buttons_layout.addWidget(self.color_dimensions_list, 1)
        self.color_dimensions_list.activated[str].connect(self.color_dim_activated)

    def color_dim_activated(self, text):
        self.current_dim = text

        self.color_dimensions_list.change_channels_layout(text, self.channel_layout)
        if self.file_info:
            self.redraw_picture()
        print(text)

    def channel_changed(self):
        print('TODO: add channel support')
