#! /usr/bin/env python3
import sys

from PySide6.QtWidgets import QApplication
from widgest.splitter_demo import SplitterDemo


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ui = SplitterDemo()
    ui.show()
    app.exec()