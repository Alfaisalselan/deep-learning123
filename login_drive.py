from pydrive.auth import GoogleAuth
from pydrive.drive import GoogleDrive
import os

# Inisialisasi PyDrive
gauth = GoogleAuth()

# Coba load credentials yang sudah tersimpan
gauth.LoadCredentialsFile("credentials.json")

if gauth.credentials is None:
    # Pertama kali login → buka browser
    gauth.LocalWebserverAuth()
elif gauth.access_token_expired:
    # Token kadaluarsa → refresh
    gauth.Refresh()
else:
    # Token masih berlaku → siap digunakan
    gauth.Authorize()

# Simpan credentials agar bisa dipakai lain kali
gauth.SaveCredentialsFile("credentials.json")

# Buat objek Drive
drive = GoogleDrive(gauth)

# Folder dataset di Google Drive (ubah folder_id sesuai folder kamu)
FOLDER_ID = "ID_FOLDER_DATASET"  # <-- ganti dengan folder ID Drive

# Buat folder lokal untuk simpan file
LOCAL_FOLDER = "dataset"
os.makedirs(LOCAL_FOLDER, exist_ok=True)

# Ambil semua file di folder Drive
file_list = drive.ListFile({'q': f"'{FOLDER_ID}' in parents and trashed=false"}).GetList()

print(f"Menemukan {len(file_list)} file di folder dataset:")

for file in file_list:
    print(f"- {file['title']} (id: {file['id']})")
    # Download file ke folder lokal
    file.GetContentFile(os.path.join(LOCAL_FOLDER, file['title']))

print("Semua file berhasil didownload ke folder 'dataset'")
