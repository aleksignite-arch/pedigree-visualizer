import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import Mainwindow

def main() -> int:
    app = QApplication(sys.argv)
    app.setApplicationName("Визуализатор родословных")
    window = Mainwindow()
    window.show()
    return app.exec()

if __name__ == "__main__":
    sys.exit(main())
