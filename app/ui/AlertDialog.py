from PyQt5.QtWidgets import QMessageBox


class AlertDialog:
    def __init__(self, text: str, information_text: str = '', window_title="Ошибка", icon=QMessageBox.Critical):
        self.dialog = QMessageBox()
        self.dialog.setIcon(icon)
        self.dialog.setText(text)
        self.dialog.setInformativeText(information_text)
        self.dialog.setWindowTitle(window_title)

    def show(self):
        self.dialog.exec_()
