from PySide6.QtCore import QObject, Signal


class SearchEngine(QObject):
    results_updated = Signal(list, int)
    def __init__(self):
        super().__init__()
        self._text: str = ''
        self._matches: list[tuple[int, int]] = []
        self._current_index: int = -1


    def set_text(self, text: str):
        self._text = text
        self._matches = []
        self._current_index = -1
        self.results_updated.emit(self._matches, self._current_index)

    def search(self, query: str):
        self._matches = []
        self._current_index = -1
        if not query or not self._text:
            self.results_updated.emit(self._matches, self._current_index)
            return
        start = 0
        text_lower = self._text.lower()
        query_lower = query.lower()
        idx = text_lower.find(query_lower, start)
        while idx != -1:
            self._matches.append((idx, idx + len(query)))
            start = idx + len(query)
            idx = text_lower.find(query_lower, start)
        if self._matches:
            self._current_index = 0
        else:
            self._current_index = -1
        self.results_updated.emit(self._matches, self._current_index)

    def next_match(self):
        if not self._matches: return
        self._current_index = (self._current_index+1)%len(self._matches)
        self.results_updated.emit(self._matches, self._current_index)

    def previous_match(self):
        if not self._matches: return
        self._current_index = (self._current_index - 1) % len(self._matches)
        self.results_updated.emit(self._matches, self._current_index)