import sys

from PyQt5 import QtWidgets

from app.ui.MainWindow import MainWindow

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    # запуск приложения
    app.exec_()
