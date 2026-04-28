from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLabel, QLineEdit, QComboBox, QPushButton, QWidget,
    QDialogButtonBox,
)
from PySide6.QtCore import Qt

KATEGORI_LIST = ["Pemrograman", "Jaringan", "Desain", "Sains", "Sastra", "Bisnis", "Lainnya"]

class BukuFormDialog(QDialog):
    def __init__(self, parent: QWidget | None = None, mode: str = "tambah"):
        super().__init__(parent)
        self.mode = mode
        self.setWindowTitle("Tambah Buku" if mode == "tambah" else "Edit Buku")
        self.setMinimumWidth(460)
        self.setModal(True)
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setSpacing(14)
        root.setContentsMargins(20, 18, 20, 16)

        header_text = "Form Tambah Buku" if self.mode == "tambah" else "Form Edit Buku"
        header = QLabel(header_text)
        header.setObjectName("formHeader")
        root.addWidget(header)

        form = QFormLayout()
        form.setSpacing(10)
        form.setLabelAlignment(Qt.AlignRight)

        self.txt_kode = QLineEdit()
        self.txt_kode.setObjectName("inputField")
        self.txt_kode.setPlaceholderText("Masukkan kode buku")
        form.addRow("Kode Buku :", self.txt_kode)

        self.txt_judul = QLineEdit()
        self.txt_judul.setObjectName("inputField")
        self.txt_judul.setPlaceholderText("Masukkan judul buku...")
        form.addRow("Judul Buku :", self.txt_judul)

        self.txt_pengarang = QLineEdit()
        self.txt_pengarang.setObjectName("inputField")
        self.txt_pengarang.setPlaceholderText("Nama pengarang...")
        form.addRow("Pengarang :", self.txt_pengarang)

        self.txt_penerbit = QLineEdit()
        self.txt_penerbit.setObjectName("inputField")
        self.txt_penerbit.setPlaceholderText("Nama penerbit...")
        form.addRow("Penerbit :", self.txt_penerbit)

        self.cmb_kategori = QComboBox()
        self.cmb_kategori.setObjectName("kategoriCombo")
        self.cmb_kategori.addItems(KATEGORI_LIST)
        form.addRow("Kategori :", self.cmb_kategori)

        root.addLayout(form)

        btn_row = QHBoxLayout()
        btn_row.setSpacing(8)
        btn_row.addStretch()

        label = "Simpan" if self.mode == "tambah" else "Perbarui"
        self.btn_simpan = QPushButton(label)
        self.btn_simpan.setObjectName("btnSimpan")
        self.btn_simpan.clicked.connect(self.accept)

        self.btn_batal = QPushButton("Batal")
        self.btn_batal.setObjectName("btnBatal")
        self.btn_batal.clicked.connect(self.reject)

        btn_row.addWidget(self.btn_simpan)
        btn_row.addWidget(self.btn_batal)
        root.addLayout(btn_row)

    def get_values(self) -> tuple[str, str, str, str, str]:
        return (
            self.txt_kode.text().strip(),
            self.txt_judul.text().strip(),
            self.txt_pengarang.text().strip(),
            self.txt_penerbit.text().strip(),
            self.cmb_kategori.currentText(),
        )

    def set_values(self, kode: str, judul: str, pengarang: str, penerbit: str, kategori: str):
        self.txt_kode.setText(kode)
        self.txt_judul.setText(judul)
        self.txt_pengarang.setText(pengarang)
        self.txt_penerbit.setText(penerbit)
        idx = self.cmb_kategori.findText(kategori)
        if idx >= 0:
            self.cmb_kategori.setCurrentIndex(idx)