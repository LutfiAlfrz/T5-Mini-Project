class ValidationResult:
    def __init__(self, valid: bool, message: str = ""):
        self.valid = valid
        self.message = message

def validate_kode(kode: str) -> ValidationResult:
    kode = kode.strip()
    if not kode:
        return ValidationResult(False, "Kode Buku wajib diisi!")
    if len(kode) < 4:
        return ValidationResult(False, "Kode Buku minimal 4 karakter!")
    if len(kode) > 20:
        return ValidationResult(False, "Kode Buku maksimal 20 karakter!")
    return ValidationResult(True)

def validate_judul(judul: str) -> ValidationResult:
    judul = judul.strip()
    if not judul:
        return ValidationResult(False, "Judul Buku wajib diisi!")
    if len(judul) < 2:
        return ValidationResult(False, "Judul Buku minimal 2 karakter!")
    if len(judul) > 200:
        return ValidationResult(False, "Judul Buku maksimal 200 karakter!")
    return ValidationResult(True)

def validate_pengarang(pengarang: str) -> ValidationResult:
    pengarang = pengarang.strip()
    if not pengarang:
        return ValidationResult(False, "Nama Pengarang wajib diisi!")
    if len(pengarang) < 2:
        return ValidationResult(False, "Nama Pengarang minimal 2 karakter!")
    if len(pengarang) > 100:
        return ValidationResult(False, "Nama Pengarang maksimal 100 karakter!")
    return ValidationResult(True)

def validate_penerbit(penerbit: str) -> ValidationResult:
    penerbit = penerbit.strip()
    if not penerbit:
        return ValidationResult(False, "Nama Penerbit wajib diisi!")
    if len(penerbit) < 2:
        return ValidationResult(False, "Nama Penerbit minimal 2 karakter!")
    if len(penerbit) > 100:
        return ValidationResult(False, "Nama Penerbit maksimal 100 karakter!")
    return ValidationResult(True)

def validate_kategori(kategori: str) -> ValidationResult:
    if not kategori or not kategori.strip():
        return ValidationResult(False, "Kategori wajib dipilih!")
    return ValidationResult(True)

def validate_all(kode: str, judul: str, pengarang: str, penerbit: str, kategori: str) -> ValidationResult:
    for fn in (
        lambda: validate_kode(kode),
        lambda: validate_judul(judul),
        lambda: validate_pengarang(pengarang),
        lambda: validate_penerbit(penerbit),
        lambda: validate_kategori(kategori),
    ):
        result = fn()
        if not result.valid:
            return result
    return ValidationResult(True)