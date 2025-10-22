from PySide6.QtWidgets import QApplication
from .ui import MainWindow

def start_app():
    app = QApplication([])
    win = MainWindow()
    win.show()
    app.exec()
