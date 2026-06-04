import sys

from PyQt6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


def main():
    app = QApplication.instance() or QApplication(sys.argv)
    window = QWidget()
    window.setWindowTitle("Git Oolho")

    layout = QVBoxLayout()
    layout.addWidget(QLabel("Hello, World!"))
    window.setLayout(layout)

    window.show()
    app.exec()
