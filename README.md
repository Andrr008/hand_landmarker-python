# Hand Gesture Recognition with Sound Feedback

Proyek ini mendeteksi gestur tangan (jumlah jari) secara real-time menggunakan webcam, menampilkan teks yang rata tengah di bawah layar secara dinamis, dan memutar rekaman suara (.mp3) secara asinkron berdasarkan gestur yang terdeteksi.

## Fitur Utama

- **Real-time Hand Tracking**: Menggunakan MediaPipe untuk mendeteksi landmarks tangan secara mulus.
- **Deteksi Jumlah Jari yang Akurat**: Membedakan jempol kiri/kanan berdasarkan handedness dan menggunakan perbandingan posisi sendi jari (Tip vs MCP) yang stabil.
- **Teks Rata Tengah Dinamis**: Teks di bagian bawah layar otomatis berada di tengah menggunakan `cv2.getTextSize`.
- **Pemutaran Suara Asinkron**: Suara dimainkan menggunakan `pygame.mixer` lewat background thread sehingga kamera tidak membeku (*freeze*).

## Struktur Gestur & Suara

| Jumlah Jari | Teks Layar | Suara (.mp3) | Jeda Suara |
| :--- | :--- | :--- | :--- |
| **0 Jari** | "Hidup jokowi" | `hidup-jokowi.mp3` | 0.3 Detik |
| **1 Jari** | "akan saya lawan" | `jokowi-saya-akan-lawan.mp3` | 0.3 Detik |
| **5 Jari** | "Hey Antek Antek Asing" | `hey-antek-asing.mp3` | 0.3 Detik |

> [!NOTE]
> File `.mp3` di atas tidak disediakan langsung di repository ini. Anda perlu mengunduhnya sendiri.

## Sumber File MP3
Anda dapat mencari dan mengunduh efek suara atau rekaman suara mp3 yang sesuai melalui situs:
[Myinstants Indonesia](https://www.myinstants.com/en/index/id/)

## Cara Menjalankan Proyek

### 1. Prasyarat
Pastikan Anda sudah menginstal Python 3.10 ke atas pada sistem Anda.

### 2. Membuat Virtual Environment (Opsional tapi disarankan)
```bash
python -m venv venv
```
Aktifkan virtual environment:
- **Windows (CMD/PowerShell)**:
  ```powershell
  .\venv\Scripts\activate
  ```
- **macOS/Linux**:
  ```bash
  source venv/bin/activate
  ```

### 3. Menginstal Dependensi
```bash
pip install -r requirements.txt
```

### 4. Menyiapkan File Suara
Unduh file mp3 dari [Myinstants](https://www.myinstants.com/en/index/id/) dan simpan di direktori utama proyek dengan nama:
- `hidup-jokowi.mp3`
- `jokowi-saya-akan-lawan.mp3`
- `hey-antek-asing.mp3`

### 5. Menjalankan Program
```bash
python main.py
```
Tekan tombol **'c'** pada keyboard saat jendela kamera aktif untuk keluar dari program.
