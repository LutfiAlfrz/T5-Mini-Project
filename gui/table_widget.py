from PySide6.QtWidgets import QTableWidget, QTableWidgetItem, QHeaderView
from PySide6.QtCore import Qt, Signal

class BukuTableWidget(QTableWidget):
    row_selected = Signal(int, str, str, str, str, str)

    HEADERS = ["ID", "Kode Buku", "Judul Buku", "Pengarang", "Penerbit", "Kategori"]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("mainTable")
        self._build()
        self.itemClicked.connect(self._on_item_clicked)

    def _build(self):
        self.setColumnCount(len(self.HEADERS))
        self.setHorizontalHeaderLabels(self.HEADERS)

        header = self.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.Fixed)          # ID
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)  # Kode
        header.setSectionResizeMode(2, QHeaderView.Stretch)           # Judul
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)  # Pengarang
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)  # Penerbit
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)  # Kategori
        self.setColumnWidth(0, 45)

        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setAlternatingRowColors(True)
        self.verticalHeader().setVisible(False)

    def populate(self, rows: list[tuple]):
        self.setRowCount(len(rows))
        for r, (id_buku, kode, judul, pengarang, penerbit, kategori) in enumerate(rows):
            values = [str(id_buku), kode, judul, pengarang, penerbit, kategori]
            for c, val in enumerate(values):
                item = QTableWidgetItem(val)
                if c == 0:
                    item.setTextAlignment(Qt.AlignCenter)
                self.setItem(r, c, item)

    def _on_item_clicked(self, item: QTableWidgetItem):
        row = item.row()
        self.row_selected.emit(
            int(self.item(row, 0).text()),
            self.item(row, 1).text(),
            self.item(row, 2).text(),
            self.item(row, 3).text(),
            self.item(row, 4).text(),
            self.item(row, 5).text(),
        )

    def get_selected_id(self) -> int | None:
        selected = self.selectedItems()
        if not selected:
            return None
        row = selected[0].row()
        return int(self.item(row, 0).text())