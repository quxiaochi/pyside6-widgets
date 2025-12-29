#! /usr/bin/env python3

"""
圆环进度条
"""

from PySide6.QtCore import Qt, QPoint, QRectF
from PySide6.QtGui import QPainter, QBrush, QPaintEvent, QColor, QConicalGradient
from PySide6.QtWidgets import QWidget


class SampleRingProgressBar(QWidget):
    """
    简单的圆环进度条, 默认圆环的宽度为当前控件大小自动调整, 可通过ring_width自定义
    默认文字格式为"{}%", 输出类似: 10%， 可通过format自定义
    """

    def __init__(self, parent=None, min_value=0, max_value=100):
        """
        :param parent: 父对象
        :param min_value: 最小值，默认为0
        :param max_value: 最大值， 默认为100
        """
        super().__init__(parent=parent)
        self._ring_width = 0
        self.min_value = min_value
        self.max_value = max_value
        # 当前值
        self.curr_value = 0
        # 格式
        self._curr_format = "{}%"
        # 渐变颜色配置
        self.gradient_colors = [
            (0.0, QColor(255, 0, 0)),  # 红色
            (0.33, QColor(255, 255, 0)),  # 黄色
            (0.66, QColor(0, 0, 255)),  # 蓝色
            (1.0, QColor(0, 255, 0)),  # 绿色
        ]

    def set_value(self, value: int):
        """
        设置当前值，最最小和最大值之间有效
        :param value: 当前值
        :return: None
        """
        if value < self.min_value or value > self.max_value:
            return
        self.curr_value = value
        self.update()

    @property
    def format(self) -> str:
        return self._curr_format

    @format.setter
    def format(self, fmt: str):
        """
        设置格式符, 默认为"{}%"
        :param fmt:
        :return:
        """
        if fmt == self._curr_format:
            return
        self._curr_format = fmt
        self.update()

    @property
    def ring_width(self) -> int:
        if self._ring_width:
            return self._ring_width
        return min(self.size().width(), self.size().height()) * 9 // 100

    @ring_width.setter
    def ring_width(self, width: int):
        if width == self._ring_width:
            return
        self._ring_width = width
        self.update()

    def paintEvent(self, event: QPaintEvent):
        with QPainter(self) as painter:
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            brush = QBrush(Qt.GlobalColor.gray)  # 浅蓝色
            painter.setBrush(brush)
            center = QPoint(self.width() // 2, self.height() // 2)
            diameter = min(self.width(), self.height()) // 2 - 9
            painter.drawEllipse(center, diameter, diameter)
            # brush = QBrush(Qt.GlobalColor.blue)  # 浅蓝色
            # 2. 绘制渐变色圆环
            # 创建圆锥渐变（沿着圆周方向）
            conical_gradient = QConicalGradient(center, 90)  # 90度是起始角度（12点钟方向）
            # 设置渐变颜色停止点
            for pos, color in self.gradient_colors:
                conical_gradient.setColorAt(pos, color)
            painter.setBrush(QBrush(conical_gradient))
            rect = QRectF(center.x() - diameter, center.y() - diameter, diameter * 2, diameter * 2)
            span_angle = (-16 * (self.curr_value - self.min_value) * 360 // (self.max_value - self.min_value))
            painter.drawPie(rect, 90 * 16, span_angle)
            diameter -= self.ring_width
            painter.setBrush(Qt.GlobalColor.white)
            painter.drawEllipse(center, diameter, diameter)
            text = self._curr_format.format((self.curr_value - self.min_value) * 100
                                           // (self.max_value - self.min_value))
            painter.setPen(Qt.GlobalColor.black)
            text_rect = QRectF(
                center.x() - diameter * 0.8,
                center.y() - diameter * 0.4,
                diameter * 1.6,
                diameter * 0.8
            )
            painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, text)
