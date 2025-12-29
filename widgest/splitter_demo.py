#! /usr/bin/env python3

"""

"""

from PySide6.QtWidgets import QWidget
from ui.ui_splitter import Ui_Form
from widgest.ring_progress_bar import SampleRingProgressBar

class SplitterDemo(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self. init_ui()
        self.value = 1

    def init_ui(self):
        self.scpb = SampleRingProgressBar()
        self.ui.v_layout.addWidget(self.scpb)
        self.ui.pushButton.clicked.connect(self.on_show_pg)

    def on_show_pg(self):
        self.scpb.set_value(self.value)
        self.value += 1
        if self.value > 100:
            self.value =1