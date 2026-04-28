from db.connection import fetch_all, insert_buku, update_buku, delete_buku
from utils.validator import validate_all

class BukuController:
    def get_all(self) -> list[tuple]:
        return fetch_all()

    def simpan(
        self,
        selected_id: int | None,
        kode: str,
        judul: str,
        pengarang: str,
        penerbit: str,
        kategori: str,
    ) -> tuple[bool, str]:
        result = validate_all(
            kode.strip(), judul.strip(),
            pengarang.strip(), penerbit.strip(), kategori
        )
        if not result.valid:
            return False, result.message

        if selected_id is None:
            insert_buku(kode.strip(), judul.strip(), pengarang.strip(), penerbit.strip(), kategori)
            return True, "Data buku berhasil disimpan!"
        else:
            update_buku(selected_id, kode.strip(), judul.strip(), pengarang.strip(), penerbit.strip(), kategori)
            return True, "Data buku berhasil diperbarui!"

    def hapus(self, selected_id: int | None) -> tuple[bool, str]:
        if selected_id is None:
            return False, "Pilih baris data yang ingin dihapus terlebih dahulu!"
        delete_buku(selected_id)
        return True, "Data buku berhasil dihapus."