from typing import BinaryIO

from app.logic.Color import Color


# http://netpbm.sourceforge.net/doc/ppm.html
# http://netpbm.sourceforge.net/doc/pgm.html
class FileReader:
    """Чтение PNM файлов"""

    def __init__(self, file_path: str):
        self.matrix: list = None
        self.file_type = None
        with open(file_path, "rb") as f:
            self.read_file_type(f.read(2).hex())
            if not self.file_type:
                return
            self.file_name = f.name
            self.width = self.read_decimal_from_file_header(f)
            self.height = self.read_decimal_from_file_header(f)
            # на первой лекции было упомянуто, что max_color_value = 255
            self.max_color_value = self.read_decimal_from_file_header(f)
            if self.file_type == 'P6':
                self.get_rgb_colors_matrix(f)
            if self.file_type == 'P5':
                self.get_gray_color_matrix(f)

    def read_file_type(self, file_type_ascii):
        """Первые два байта - тип файла, либо P5 (0x5035), либо P6 (0x5036)"""
        # 0x5036 - P6 в шестнадцатеричной сс
        if file_type_ascii == '5036':
            self.file_type = 'P6'
        # 0x5036 - P5 в шестнадцатеричной сс
        elif file_type_ascii == '5035':
            self.file_type = 'P5'
        else:
            raise Exception('Неверный формат файла.')

    def read_decimal_from_file_header(self, f: BinaryIO) -> int:
        """Гарантируется, что числа в заголовке отформатированны, как ASCII"""
        decimal = ''
        current_byte_ascii = f.read(1).decode('ascii')
        # если первый байт - разделитель
        while self.is_separator(current_byte_ascii):
            current_byte_ascii = f.read(1).decode('ascii')
        # читаем, пока не наткнемся на первый разделитль
        while not self.is_separator(current_byte_ascii):
            decimal += current_byte_ascii
            current_byte_ascii = f.read(1).decode('ascii')
        return int(decimal)

    def is_separator(self, ascii):
        return ascii == '\n' or ascii == ' ' or ascii == '\0' or ascii == '\t' or ascii == '\r' or ascii == '\r\n'

    def get_rgb_colors_matrix(self, f: BinaryIO):
        self.matrix = [[Color() for x in range(self.width)] for y in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                self.matrix[y][x] = self.read_one_rgb_color(f)

    def read_one_rgb_color(self, f: BinaryIO):
        # color = f.read(3).hex()
        r = int(f.read(1).hex(), 16)
        g = int(f.read(1).hex(), 16)
        b = int(f.read(1).hex(), 16)
        return Color(r, g, b)

    def get_gray_color_matrix(self, f: BinaryIO):
        self.matrix = [[Color() for x in range(self.width)] for y in range(self.height)]

        for y in range(self.height):
            for x in range(self.width):
                self.matrix[y][x] = self.read_one_gray_color(f)

    def read_one_gray_color(self, f: BinaryIO):
        color = int(f.read(1).hex(), 16)
        return Color(color, color, color)
