from typing import BinaryIO

from PyQt5.QtGui import QImage, QColor
from PyQt5.QtWidgets import QMessageBox

from app.ui.AlertDialog import AlertDialog


class FileWriter:
    """Запись PNM файлов"""

    def __init__(self, file_name: str, header_type: str, header_width: str, header_height: str, header_max_val: str,
                 image: QImage):
        file = open(file_name, 'wb')
        self.header_type = header_type
        self.header_width = header_width
        self.header_height = header_height
        self.header_max_val = header_max_val
        self.image = image
        self.write_header(file)
        if self.header_type == 'P5':
            self.write_gray_content(file)
        elif self.header_type == 'P6':
            self.write_rgb_content(file)

        file.close()
        AlertDialog(text='Файл успешно сохранен', information_text=file_name, window_title='Операция завершена',
                    icon=QMessageBox.Information).show()

    def write_header(self, f: BinaryIO):
        # запись типа файла
        if self.header_type == 'P5':
            f.write('P5'.encode("ascii"))
        elif self.header_type == 'P6':
            f.write('P6'.encode("ascii"))
        else:
            raise Exception('Неизвестный формат')

        self.write_separator(f)

        f.write(str(self.header_width).encode("ascii"))
        self.write_separator(f)
        f.write(str(self.header_height).encode("ascii"))
        self.write_separator(f)
        f.write(str(self.header_max_val).encode("ascii"))
        self.write_separator(f)

    def write_rgb_content(self, f: BinaryIO):
        for y in range(0, int(self.header_height)):
            for x in range(0, int(self.header_width)):
                c = self.image.pixel(x, y)
                colors = [color.to_bytes(1, 'big') for color in QColor(c).getRgb()]
                f.write(colors[0])
                f.write(colors[1])
                f.write(colors[2])

    def write_gray_content(self, f: BinaryIO):
        for y in range(0, int(self.header_height)):
            for x in range(0, int(self.header_width)):
                c = self.image.pixel(x, y)
                colors = [color.to_bytes(1, 'big') for color in QColor(c).getRgb()]
                f.write(colors[0])

    def write_separator(self, f: BinaryIO):
        f.write(b' ')
