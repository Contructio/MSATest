import pathlib
import sys
from bisect import bisect_left, bisect_right

from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon, QTextCharFormat, QColor, QTextCursor
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QFileDialog, QMessageBox, QTextEdit

from SearchEngine import SearchEngine
from main_window_ui import Ui_MainWindow
from search_widget import Ui_Form


class SearchOverlay(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        self.ui = Ui_Form()
        self.ui.setupUi(self)


class MainWindow(QMainWindow):
    _current_index = -1

    def __init__(self):
        super(MainWindow, self).__init__()
        _matches = []
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.searchWidget = SearchOverlay(parent=self.ui.codeField)
        self.searchWidget.hide()
        self.ui.lineNumberArea.set_editor(self.ui.codeField)
        self.ui.filterShow.toggled.connect(self.searchWidget.setVisible)
        self.ui.fileBrowse.clicked.connect(self.open_file)
        self.ui.codeField.updateRequest.connect(lambda rect, dy: self.highlight_matches() if dy != 0 else None)
        self.ui.fileBrowse.setIcon(QIcon('assets/icons/folder.svg'))
        self.ui.filterShow.setIcon(QIcon('assets/icons/filter.svg'))
        self.searchWidget.ui.arrowLeft.setIcon(QIcon('assets/icons/arrowLeft.svg'))
        self.searchWidget.ui.arrowRight.setIcon(QIcon('assets/icons/arrowRight.svg'))
        self.se = SearchEngine()
        self.se.results_updated.connect(self.on_search_updated)
        self.searchWidget.ui.searchLine.returnPressed.connect(self.on_search_submitted)
        self.searchWidget.ui.arrowLeft.clicked.connect(self.se.previous_match)
        self.searchWidget.ui.arrowRight.clicked.connect(self.se.next_match)
        self.update_search_position()

    def resizeEvent(self, event, /):
        super().resizeEvent(event)
        self.update_search_position()

    def showEvent(self, event, /):
        super().showEvent(event)
        self.update_search_position()

    def update_search_position(self):
        x = self.ui.codeField.viewport().width() - self.searchWidget.width() - 8
        y = 0
        self.searchWidget.move(x, y)

    def open_file(self):
        file_path, _ = QFileDialog.getOpenFileName(self, 'Открыть файл', '', 'G-code files (*.ngc)')
        if not file_path: return
        try:
            file = open(file_path, 'r', encoding='utf-8', errors='replace')
            content = file.read()
            file.close()
        except OSError as e:
            QMessageBox.warning(self, 'Ошибка', 'Файл не удалось прочитать.')
            return
        self.se.set_text(content)
        self.ui.fileBrowse.setText(file_path)
        self.ui.codeField.setPlainText(content)
        self.resize_line_number_area()
        self.update_search_position()

    def on_search_submitted(self):
        self.se.search(self.searchWidget.ui.searchLine.text())

    def on_search_updated(self, matches, current_index):
        self._matches = []
        self._current_index = -1
        if not matches:
            self.searchWidget.ui.searchCount.setText('0 из 0')
            self.searchWidget.ui.arrowLeft.setDisabled(True)
            self.searchWidget.ui.arrowRight.setDisabled(True)
        else:
            if current_index < 998:
                show_index = str(current_index + 1)
            else:
                show_index = '999+'
            if len(matches) < 999:
                show_matches = str(len(matches))
            else:
                show_matches = '999+'
            self.searchWidget.ui.searchCount.setText(f"{show_index} из {show_matches}")
            self.searchWidget.ui.arrowLeft.setEnabled(True)
            self.searchWidget.ui.arrowRight.setEnabled(True)
            self._matches = matches
            self._current_index = current_index
            if self._current_index >= 0:
                start, end = self._matches[self._current_index]
                cursor = self.ui.codeField.textCursor()
                cursor.setPosition(start)
                self.ui.codeField.setTextCursor(cursor)
                self.ui.codeField.centerCursor()
        self.highlight_matches()

    def highlight_matches(self):

        all_fmt = QTextCharFormat()
        all_fmt.setBackground(QColor('#CCE5FF'))
        active_fmt = QTextCharFormat()
        active_fmt.setBackground(QColor('#FF6B00'))
        active_fmt.setForeground(QColor('#FFFFFF'))
        first_block = self.ui.codeField.firstVisibleBlock()
        vis_start = first_block.position()
        vis_end = vis_start
        block = first_block
        last_block = first_block
        top = round(self.ui.codeField.blockBoundingGeometry(block).translated(
            self.ui.codeField.contentOffset()).top()) + self.ui.codeField.viewport().y()
        while block.isValid() and top <= self.ui.codeField.viewport().height():
            last_block = block
            vis_end = last_block.position() + last_block.length()
            top += round(self.ui.codeField.blockBoundingRect(block).height())
            block = block.next()
        selections = []
        start_idx = bisect_left(self._matches, vis_start, key=lambda m: m[0])
        end_idx = bisect_right(self._matches, vis_end, key=lambda m: m[0])
        end_idx = min(end_idx, start_idx + 200)
        doc = self.ui.codeField.document()
        c = QTextCursor(doc)
        for i in range(start_idx, end_idx):
            start, end = self._matches[i]
            sel = QTextEdit.ExtraSelection()
            if i == self._current_index:
                sel.format = active_fmt
            else:
                sel.format = all_fmt
            c.setPosition(start)
            c.setPosition(end, QTextCursor.MoveMode.KeepAnchor)
            sel.cursor = c
            selections.append(sel)
        self.ui.codeField.setExtraSelections(selections)

    def resize_line_number_area(self):
        digits_count = max(1, len(str(self.ui.codeField.blockCount())))
        one_digit_width = self.ui.lineNumberArea.fontMetrics().horizontalAdvance('1')
        self.ui.lineNumberArea.setFixedWidth(digits_count * one_digit_width + 16)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyleSheet(pathlib.Path('styles.qss').read_text())

    window = MainWindow()
    window.show()

    sys.exit(app.exec())
