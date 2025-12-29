#! /usr/bin/env python3

"""
圆环进度条
"""
from PySide6.QtCore import Qt, QPoint, QRectF
from PySide6.QtGui import QPainter, QBrush, QPaintEvent
from PySide6.QtWidgets import QWidget


class SampleRingProgressBar(QWidget):
    """
    简单的圆环进度条
    """

    def __init__(self, parent=None, min_value=0, max_value=100):
        super().__init__(parent=parent)
        self.ring_width = 13
        self.min_value = min_value
        self.max_value = max_value
        # 当前值
        self.curr_value = 40
        # 格式
        self.curr_format = "{}%"

    def set_value(self, value: int):
        if value < self.min_value or value > self.max_value:
            return
        self.curr_value = value
        self.update()

    def set_format(self, fmt: str):
        self.curr_format = fmt
        self.update()

    def set_ring_width(self, width: int):
        self.ring_width = width
        self.update()

    def paintEvent(self, event: QPaintEvent):
        with QPainter(self) as painter:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            brush = QBrush(Qt.GlobalColor.gray)  # 浅蓝色
            painter.setBrush(brush)
            origin_point = QPoint(self.width() // 2, self.height() // 2)
            diameter = min(self.width(), self.height()) // 2 - 9
            painter.drawEllipse(origin_point, diameter, diameter)
            brush = QBrush(Qt.GlobalColor.blue)  # 浅蓝色
            painter.setBrush(brush)
            rect = QRectF(origin_point.x() - diameter, origin_point.y() - diameter, diameter * 2, diameter * 2)
            span_angle = (-16 * (self.curr_value - self.min_value) * 360 // (self.max_value - self.min_value))
            painter.drawPie(rect, 90 * 16, span_angle)
            diameter -= self.ring_width
            painter.setBrush(Qt.GlobalColor.white)
            painter.drawEllipse(origin_point, diameter, diameter)
            text = self.curr_format.format((self.curr_value - self.min_value) * 100
                                           // (self.max_value - self.min_value))
            painter.setPen(Qt.GlobalColor.black)
            text_rect = QRectF(
                origin_point.x() - diameter * 0.8,
                origin_point.y() - diameter * 0.4,
                diameter * 1.6,
                diameter * 0.8
            )
            painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, text)
