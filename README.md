# 🎭 PETUALANGAN KOTA TELADAN 🎭
## Game Cerita Interaktif Berbasis Teks dalam Python

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Game Type](https://img.shields.io/badge/Type-Interactive%20Text%20Adventure-success)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📖 Sinopsis Cerita

Kamu adalah **Penjelajah** yang menemukan sebuah buku misterius di depan perpustakaan tua. Buku itu membawamu ke **KOTA TELADAN** — sebuah dunia supernatural di mana waktu berjalan mundur dan aturan fisika berbeda.

Dalam perjalananmu, kamu akan menghadapi **tiga lokasi legendaris**:

### 🎭 **Pasar Bisik Serangan**
- 🎪 Tempat di mana semua orang berbicara KEBALIKAN dari apa maksud mereka
- 💬 Pengunjung berbohong demi berbohong, tapi ada kebenaran tersembunyi
- 🔍 Temukan petunjuk untuk menemukan arah yang tepat

### 🏢 **Menara Rooftop Uswah**
- 🌳 Menara setinggi awan dengan lantai yang berubah saat kamu berkedip
- 🎯 Tantangan: naiklah ke puncak tanpa pernah menutup mata
- ⚔️ Dapatkan Pedang Terang untuk melindungimu

### 🪞 **Lorong Cermin**
- 👻 Cermin yang tidak menunjukkan bayangan, tapi MASA DEPAN
- 🔮 Pilih cermin yang benar atau terjebak selamanya
- 📖 Di ujung lorong, di pojok paling gelap, ada **BUKU NASIB**

---

## 🎮 Cara Bermain

### Persyaratan
- Python 3.8 atau lebih tinggi
- Terminal/Command Prompt

### Menjalankan Game

```bash
python main.py
```

### Gameplay Mechanics

1. **Pilihan Penting**: Setiap pilihan yang kamu buat akan menentukan nasibmu
2. **Petunjuk Tersembunyi**: Dengarkan yang dikatakan karakter untuk menemukan jalan
3. **Mini Games**: Beberapa lokasi memiliki tantangan khusus
4. **Multiple Endings**: Ada berbagai ending tergantung pilihan kamu

---

## 🎯 Fitur Game

✨ **Fitur-fitur Menarik:**
- 🎨 Tampilan rapi dengan emoji yang menarik
- ⏱️ Jeda dramatis untuk menciptakan tension
- 🎯 Multiple branching paths yang menghasilkan ending berbeda
- 🎮 Mini game interaktif di Menara Rooftop
- 📖 Cerita yang immersive dengan deskripsi detail
- 🔄 Replayability tinggi dengan berbagai pilihan

---

## 🎭 Ending yang Mungkin

### ✨ Ending: Penjelajah yang Beruntung
📖 **Kondisi**: Memilih cermin yang benar
- Kamu berhasil mendapatkan Buku Nasib
- Terbebas dari Kota Teladan
- Masa depan ada di tanganmu

### ❌ Ending: Terjebak dalam Waktu
💀 **Kondisi**: Memilih cermin yang salah
- Kamu terjebak selamanya di Lorong Cermin
- Hanya bayangan yang tertinggal di dunia nyata
- Tidak ada jalan keluar

### 👤 Ending: Tidak Pernah Benar-Benar Pergi
😈 **Kondisi**: Memilih untuk tidak membuka buku
- Kamu pergi dari perpustakaan
- Tapi bayangan mu malah menjadi dirimu sekarang

---

## 🔧 Struktur Kode

```
main.py
├── clear_screen()          # Bersihkan layar terminal
├── garis()                 # Tampilkan pemisah visual
├── title()                 # Tampilkan judul chapter
├── intro()                 # Scene pembuka
├── pilihan_intro()         # Pilihan pertama
├── buka_peta()             # Buka peta misterius
├── kota_teladan()          # Memasuki kota
├── pilihan_rute()          # Memilih rute
├── pasar_bisik()           # Scene Pasar Bisik Serangan
├── menara_rooftop()        # Scene Menara Rooftop Uswah
├── uji_ketepatan()         # Mini game menara
├── lorong_cermin()         # Scene Lorong Cermin
├── pilihan_cermin()        # Memilih cermin
├── pojok_buku()            # Scene final
├── ending_selamat()        # Good ending
├── ending_trapped()        # Bad ending
└── tamat()                 # Credits
```

---

## 💻 Contoh Gameplay

```
✨════════════════════════════════════════════════════════════╨✨
  🎭 PETUALANGAN KOTA TELADAN 🎭
✨════════════════════════════════════════════════════════════╨✨

🌧️  HUJAN TURUN PELAN DI KOTA TUA

📚 Kamu berdiri di depan perpustakaan yang sudah lama ditutup.
   Di tanganmu ada sebuah BUKU TULI yang tidak pernah kamu pinjam.

   Halaman pertamanya berbisik sesuatu...
   ⚠️  "JANGAN IKUTI PETA INI JIKA KAU INGIN PULANG."

✨════════════════════════════════════════════════════════════╨✨

📝 Siapa namamu, Penjelajah? > [Your Name]
```

---

## 🎨 Emoji Reference

| Emoji | Makna |
|-------|-------|
| 🎭 | Cerita / Drama |
| 📖 | Buku / Membaca |
| 🪞 | Cermin / Refleksi |
| 🏢 | Menara / Bangunan |
| 🎪 | Pasar / Carnival |
| 💫 | Magic / Supernatural |
| ⚡ | Pilihan / Kejutan |
| 🔮 | Misteri / Masa Depan |
| ✨ | Keajaiban / Emphasis |

---

## 🚀 Cara Bermain Optimal

### Tips untuk Get Good Ending:
1. **Pasar Bisik Serangan**: Dengarkan pedagang dengan seksama. Dia akan berbohong!
2. **Menara Rooftop Uswah**: Jawab pertanyaan dengan logis dan cepat
3. **Lorong Cermin**: Pilih cermin yang menunjukkan dirimu yang tersenyum dengan buku

### Tips Cerita:
- Baca dengan pelan untuk merasakan atmosphere
- Dengarkan apa yang dikatakan karakter
- Setiap pilihan memiliki konsekuensi

---

## 📝 Requirements

- Python 3.8+
- Terminal with Unicode support (untuk emoji)
- ~5 menit untuk bermain 1 playthrough

---

## 🎓 Educational Value

Game ini mengajarkan:
- 🧠 **Critical Thinking**: Memahami logika dan cara kerja karakter
- 📖 **Storytelling**: Bagaimana cerita dirancang dengan pilihan
- 💻 **Programming**: Input/output, conditional statements, functions
- 🎮 **Game Design**: Branching narratives, player agency

---

## 🔄 Replayability

Dengan lebih dari **3 ending utama** dan berbagai path yang berbeda, kamu bisa bermain berkali-kali dan mendapatkan pengalaman cerita yang berbeda setiap kali!

---

## 📄 Lisensi

MIT License - Bebas digunakan untuk tujuan apapun

---

## 🙏 Terima Kasih

Terima kasih telah memainkan **KOTA TELADAN**!

*"Nasibmu ditentukan oleh pilihan-pilihanmu. Setiap jalan memiliki kebenaran yang berbeda."*

---

## 🎮 Siap Bermain?

Jalankan perintah ini untuk memulai petualangan:

```bash
python main.py
```

**Selamat Berpetualang, Penjelajah!** 🌟