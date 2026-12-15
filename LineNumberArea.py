from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter, QColor
from PySide6.QtWidgets import QWidget


class LineNumberArea(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.setFixedWidth(45)

    def set_editor(self, editor):
        self.editor = editor
        self.editor.updateRequest.connect(lambda rect, dy: self.update())
        self.update()

    def paintEvent(self, event, /):
        super().paintEvent(event)
        painter = QPainter(self)
        block = self.editor.firstVisibleBlock()
        top = round(self.editor.blockBoundingGeometry(block).translated(
            self.editor.contentOffset()).top()) + self.editor.viewport().y()
        painter.setPen(QColor('#000000'))
        line_height = round(self.editor.fontMetrics().height())
        width = self.width() - 8
        line_number = block.blockNumber() + 1
        while block.isValid() and top <= self.height():
            height = round(self.editor.blockBoundingRect(block).height())
            number_text = str(line_number)
            if block.isVisible() and top <= self.height():
                painter.drawText(0, top, width, height, Qt.AlignRight | Qt.AlignVCenter, number_text)
            block = block.next()
            line_number += 1
            top += height
        while top <= self.height():
            painter.drawText(0, top, width, line_height, Qt.AlignRight | Qt.AlignVCenter, str(line_number))
            top += line_height
            line_number += 1
        painter.end()