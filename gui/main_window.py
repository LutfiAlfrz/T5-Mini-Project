from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QMessageBox, QPushButton,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

from gui.form_dialog import BukuFormDialog
from gui.table_widget import BukuTableWidget
from logic.controller import BukuController
from styles.style import load_stylesheet

NAMA = "Lutfi Alfarizi"
NIM  = "F1D02310121"

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self._selected_id: int | None = None
        self._selected_row_data: tuple | None = None
        self.controller = BukuController()

        self.setWindowTitle("Manajemen Buku")
        self.setMinimumSize(980, 640)

        self._build_menu()
        self._build_ui()
        self.setStyleSheet(load_stylesheet())
        self._build_status_bar()
        self._refresh_table()

    def _build_menu(self):
        menubar = self.menuBar()

        file_menu = menubar.addMenu("&File")
        act_exit = QAction("&Keluar", self)
        act_exit.setShortcut("Ctrl+Q")
        act_exit.triggered.connect(self.close)
        file_menu.addAction(act_exit)

        help_menu = menubar.addMenu("&Bantuan")
        act_about = QAction("&Tentang Aplikasi", self)
        act_about.triggered.connect(self._show_about)
        help_menu.addAction(act_about)

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setSpacing(12)
        root.setContentsMargins(16, 12, 16, 12)

        title = QLabel("Manajemen Buku")
        title.setObjectName("titleLabel")
        title.setAlignment(Qt.AlignCenter)
        root.addWidget(title)

        identitas = QLabel(f"Nama: {NAMA}   |   NIM: {NIM}")
        identitas.setObjectName("identitasLabel")
        identitas.setAlignment(Qt.AlignCenter)
        root.addWidget(identitas)

        root.addLayout(self._build_action_row())

        tbl_header = QLabel("Daftar Buku")
        tbl_header.setObjectName("tblHeader")
        root.addWidget(tbl_header)

        self.table = BukuTableWidget()
        self.table.row_selected.connect(self._on_row_selected)
        root.addWidget(self.table)

    def _build_action_row(self) -> QHBoxLayout:
        row = QHBoxLayout()
        row.setSpacing(8)

        self.btn_tambah = QPushButton("＋  Tambah Buku")
        self.btn_tambah.setObjectName("btnTambah")
        self.btn_tambah.clicked.connect(self._action_tambah)

        self.btn_edit = QPushButton("✎  Edit Buku")
        self.btn_edit.setObjectName("btnEdit")
        self.btn_edit.clicked.connect(self._action_edit)

        self.btn_hapus = QPushButton("✕  Hapus Buku")
        self.btn_hapus.setObjectName("btnHapus")
        self.btn_hapus.clicked.connect(self._action_hapus)

        row.addWidget(self.btn_tambah)
        row.addWidget(self.btn_edit)
        row.addWidget(self.btn_hapus)
        row.addStretch()
        return row

    def _build_status_bar(self):
        sb = self.statusBar()
        sb.setObjectName("statusBar")
        sb.showMessage(f"Nama: {NAMA}   |   NIM: {NIM}   |   Siap")

    def _action_tambah(self):
        dialog = BukuFormDialog(self, mode="tambah")
        if dialog.exec():
            kode, judul, pengarang, penerbit, kategori = dialog.get_values()
            ok, msg = self.controller.simpan(None, kode, judul, pengarang, penerbit, kategori)
            if not ok:
                self._warn(msg)
            else:
                self._info(msg)
                self._refresh_table()

    def _action_edit(self):
        if self._selected_id is None:
            self._warn("Pilih baris data yang ingin diedit terlebih dahulu!")
            return

        dialog = BukuFormDialog(self, mode="edit")
        if self._selected_row_data:
            _, kode, judul, pengarang, penerbit, kategori = self._selected_row_data
            dialog.set_values(kode, judul, pengarang, penerbit, kategori)

        if dialog.exec():
            kode, judul, pengarang, penerbit, kategori = dialog.get_values()
            ok, msg = self.controller.simpan(
                self._selected_id, kode, judul, pengarang, penerbit, kategori
            )
            if not ok:
                self._warn(msg)
            else:
                self._info(msg)
                self._selected_id = None
                self._selected_row_data = None
                self._refresh_table()

    def _action_hapus(self):
        if self._selected_id is None:
            self._warn("Pilih baris data yang ingin dihapus terlebih dahulu!")
            return

        reply = QMessageBox.question(
            self,
            "Konfirmasi Hapus",
            "Yakin ingin menghapus data buku yang dipilih?\n"
            "Tindakan ini tidak dapat dibatalkan.",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            return

        ok, msg = self.controller.hapus(self._selected_id)
        if not ok:
            self._warn(msg)
        else:
            self._info(msg)
            self._selected_id = None
            self._selected_row_data = None
            self.table.clearSelection()
            self._refresh_table()

    def _on_row_selected(self, id_buku: int, kode: str, judul: str, pengarang: str, penerbit: str, kategori: str):
        self._selected_id = id_buku
        self._selected_row_data = (id_buku, kode, judul, pengarang, penerbit, kategori)
        self.statusBar().showMessage(
            f"Dipilih: [{kode}] {judul}   |   Nama: {NAMA}   |   NIM: {NIM}"
        )

    def _refresh_table(self):
        self.table.populate(self.controller.get_all())

    def _show_about(self):
        """Tentang Aplikasi — memuat nama app, deskripsi, nama mahasiswa, NIM."""
        QMessageBox.information(
            self,
            "Tentang Aplikasi",
            f"<h3>{"Manajemen Buku"}</h3>"
            f"<p>Aplikasi manajemen koleksi buku perpustakaan sederhana "
            f"berbasis desktop menggunakan <b>PySide6</b> dan <b>SQLite</b>.</p>"
            f"<hr>"
            f"<b>Nama :</b> {NAMA}<br>"
            f"<b>NIM  :</b> {NIM}",
        )

    def _warn(self, msg: str):
        QMessageBox.warning(self, "Peringatan", msg)

    def _info(self, msg: str):
        QMessageBox.information(self, "Informasi", msg)