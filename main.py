import time
import os
import builtins

# Simpan original print function
_original_print = builtins.print

def clear_screen():
    """Membersihkan layar terminal"""
    os.system("clear" if os.name != "nt" else "cls")

def garis(panjang=60):
    """Menampilkan garis pemisah"""
    print_text("✨" + "═" * (panjang - 2) + "✨")

def title(text):
    """Menampilkan judul dengan styling"""
    print_text("\n" + "🌟" * 30)
    print_text(f"  {text}")
    print_text("🌟" * 30 + "\n")

def jeda():
    """Memberi jeda untuk membaca"""
    time.sleep(0.5)

def print_text(*args, **kwargs):
    """Print dengan jeda otomatis 0.5 detik untuk efek dramatis"""
    _original_print(*args, **kwargs)
    time.sleep(0.5)

def intro():
    """Membuka cerita"""
    clear_screen()
    garis()
    title("🎭 PETUALANGAN KOTA TELADAN 🎭")
    
    print_text("🌧️  HUJAN TURUN PELAN DI KOTA TUA")
    jeda()
    print_text("\n📚 Kamu berdiri di depan perpustakaan yang sudah lama ditutup.")
    print_text("   Di tanganmu ada sebuah BUKU TULI yang tidak pernah kamu pinjam.\n")
    jeda()
    
    print_text("   Halaman pertamanya berbisik sesuatu...")
    print_text("   ⚠️  \"JANGAN IKUTI PETA INI JIKA KAU INGIN PULANG.\"")
    jeda()
    
    garis()
    nama = input("📝 Siapa namamu, Penjelajah? > ")
    pilihan_intro(nama)

def pilihan_intro(nama):
    """Pilihan pertama pemain"""
    garis()
    print_text("\n⚡ Apa yang akan kamu lakukan?")
    print_text("   1️⃣  Membuka buku dan melihat peta")
    print_text("   2️⃣  Menutup buku dan pergi dari sini")
    
    pilihan = input("\n> Pilihan mu: ")
    
    if pilihan == "1":
        buka_peta(nama)
    elif pilihan == "2":
        pergi_pulang()
    else:
        print_text("❌ Pilihan tidak dikenal!")
        jeda()
        pilihan_intro(nama)

def pergi_pulang():
    """Ending pertama - pemain memilih pergi"""
    garis()
    print_text("\n🚶 Kamu memutuskan untuk pergi dari tempat itu.")
    jeda()
    print_text("👤 Namun bayanganmu tetap berdiri di tempat semula...")
    jeda()
    print_text("😈 Ia menoleh ke belakang... dan tersenyum.")
    jeda()
    garis()
    print_text("\n❌ ENDING: ANDA TIDAK PERNAH BENAR-BENAR PERGI")
    print_text("   Bayangan itu pun menjadi dirimu sekarang.\n")
    garis()
    tamat()

def buka_peta(nama):
    """Membuka peta dalam buku"""
    garis()
    print_text("\n📖 Peta di dalam buku bergerak, tintanya hidup!")
    jeda()
    print_text("   Garis-garis melintir membentuk rute...")
    jeda()
    print_text("   Sebuah alamat tertulis dengan cahaya aneh:\n")
    print_text("   🔮 KOTA TELADAN — TIDAK ADA DI PETA APAPUN")
    jeda()
    print_text(f"\n   Dalam sekejap, {nama}... dunia menjadi gelap.")
    jeda()
    garis()
    jeda()
    kota_teladan(nama)

def kota_teladan(nama):
    """Pemain memasuki Kota Teladan"""
    clear_screen()
    title("⚡ KOTA TELADAN ⚡")
    
    print_text("💫 Saat mata kamu terbuka, segalanya berubah.")
    jeda()
    print_text("   Kamu terjatuh ke dalam sebuah dunia yang asing,")
    print_text("   tempat waktu berjalan mundur dan cahaya berwarna ungu.\n")
    jeda()
    
    print_text("👸 Seorang gadis bermantel abu-abu muncul dari kabut.")
    jeda()
    print_text('   \"Akhirnya kamu datang, ' + nama + ',\" bisiknya lembut.')
    jeda()
    print_text('   \"Peta itu memilihmu.\"')
    jeda()
    
    garis()
    print_text("\n🗺️  Gadis itu menunjuk ke tiga jalan berbeda:\n")
    print_text("   🎭 PASAR BISIK SERANGAN (tempat semua kebohongan terdengar)")
    print_text("   🏢 MENARA ROOFTOP USWAH (lantainya berubah saat kau berkedip)")
    print_text("   🪞 LORONG CERMIN (menunjukkan masa depan, bukan bayangan)\n")
    jeda()
    
    print_text("   \"Buku yang kau cari ada di ujung Lorong Cermin,\"")
    print_text("   \"di pojok yang paling gelap.\"")
    jeda()
    
    garis()
    pilihan_rute(nama)

def pilihan_rute(nama):
    """Pemain memilih rute perjalanan"""
    print_text("\n⚡ Rute manakah yang akan kamu ambil terlebih dahulu?\n")
    print_text("   1️⃣  Pasar Bisik Serangan (mencari petunjuk)")
    print_text("   2️⃣  Menara Rooftop Uswah (mencari keberanian)")
    print_text("   3️⃣  Lorong Cermin (langsung menuju ujung)")
    
    pilihan = input("\n> Pilihan mu: ")
    
    if pilihan == "1":
        pasar_bisik(nama)
    elif pilihan == "2":
        menara_rooftop(nama)
    elif pilihan == "3":
        lanjut_perjalanan(nama, "langsung")
    else:
        print_text("❌ Pilihan tidak dikenal!")
        jeda()
        pilihan_rute(nama)

def pasar_bisik(nama):
    """Pasar Bisik Serangan - tempat kebohongan"""
    clear_screen()
    title("🎭 PASAR BISIK SERANGAN 🎭")
    
    print_text("🎪 Kamu memasuki sebuah pasar yang penuh dengan suara,")
    print_text("   bisikan dari ribuan penjual dan pembeli.")
    jeda()
    print_text("\n   Tetapi ada yang aneh...")
    print_text("   Semua orang berbicara KEBALIKAN dari apa yang mereka maksudkan!")
    jeda()
    
    print_text("\n👹 Seorang pedagang dengan mata beribu-ribu menatapmu.")
    print_text('   \"Wahai penjelajah, aku akan berbohong kepadamu!\"')
    jeda()
    print_text('   \"Aku akan bilang: Buku yang dicari ada di UTARA.\"')
    jeda()
    print_text('   \"Tetapi SEBENARNYA... buku itu ada di SELATAN!\"')
    jeda()
    
    garis()
    print_text("\n⚠️  Pedagang itu tersenyum jahat dan hilang dalam kerumunan.\n")
    print_text("   Kamu mendapat petunjuk: Buku ada di SELATAN.")
    jeda()
    
    garis()
    lanjut_perjalanan(nama, "pasar")

def menara_rooftop(nama):
    """Menara Rooftop Uswah - lantai yang berubah"""
    clear_screen()
    title("🏢 MENARA ROOFTOP USWAH 🏢")
    
    print_text("🌳 Kamu memasuki sebuah menara yang sangat tinggi.")
    jeda()
    print_text("   Setiap kali kau BERKEDIP, lantai berubah!")
    jeda()
    
    print_text("\n👴 Seorang penjaga tua duduk di tengah menara.")
    print_text('   \"Selamat datang, ' + nama + '. Kabar saya...\"')
    jeda()
    print_text('   \"Jika kau ingin mencapai buku,\"')
    print_text('   \"kau harus sampai ke lantai paling ATAS tanpa berkedip!\"')
    jeda()
    
    garis()
    print_text("\n🎯 Tantangan: Naiklah ke atas menara!\n")
    
    hasil = uji_ketepatan()
    
    if hasil:
        print_text("✅ BERHASIL! Kamu mencapai puncak menara!")
        jeda()
        print_text("   Di sana, kau menemukan PEDANG TERANG yang bersinar.")
        jeda()
        print_text("   Pedang ini akan melindungimu di perjalanan berikutnya.")
        jeda()
        lanjut_perjalanan(nama, "menara")
    else:
        print_text("❌ JATUH! Kau jatuh dari menara!")
        jeda()
        print_text("   Tetapi kamu tersadar kembali di bawah pohon yang besar.")
        jeda()
        print_text("   Hanya membawa luka dan keraguan dalam hatimu.")
        jeda()
        lanjut_perjalanan(nama, "menara_gagal")

def uji_ketepatan():
    """Mini game untuk menara - pemain harus memilih dengan waktu terbatas"""
    import random
    
    print_text("⏱️  Naiklah dengan cepat! Setiap ≈ detik adalah 1 lantai.\n")
    jeda()
    
    lantai = 0
    pertanyaan = [
        ("Apa warna langit di kota ini? (langit/tanah): ", "langit"),
        ("Berapa 2 + 2? (3/4): ", "4"),
        ("Apa lawan dari atas? (bawah/kanan): ", "bawah"),
        ("Apakah bayangan bisa hilang? (ya/tidak): ", "tidak"),
        ("Apa bahan menara? (batu/udara): ", "batu"),
    ]
    
    for soal, jawaban in pertanyaan:
        jawab = input(soal + "> ").strip().lower()
        if jawab == jawaban or jawab == jawaban[0]:
            lantai += 1
            print_text(f"✅ Benar! Lantai {lantai}\n")
        else:
            print_text(f"❌ Salah! Kau jatuh dari lantai {lantai}!\n")
            return False
        jeda()
    
    return lantai == 5

def lorong_cermin(nama):
    """Lorong Cermin - menunjukkan masa depan"""
    clear_screen()
    title("🪞 LORONG CERMIN 🪞")
    
    print_text("🌌 Kamu memasuki lorong yang panjang,")
    print_text("   dinding-dindingnya adalah cermin yang berkilau.")
    jeda()
    
    print_text("\n   Namun cermin-cermin itu TIDAK menunjukkan bayanganmu...")
    print_text("   Mereka menunjukkan APA YANG AKAN TERJADI PADAMU!")
    jeda()
    
    print_text("\n📸 Di salah satu cermin, kamu melihat dirimu dengan buku itu,")
    print_text("   tersenyum dengan tenang.")
    jeda()
    print_text("\n📸 Di cermin lain, kamu melihat dirimu jatuh,")
    print_text("   terjebak dalam lorong selamanya.")
    jeda()
    print_text("\n📸 Di cermin lain... KOSONG. Tidak ada siapa-siapa.")
    jeda()
    
    garis()
    print_text("\n⚠️  Cermin di depanmu memiliki tulisan:\n")
    print_text("   \"UNTUK MELEWATI, PILIH CERMIN YANG BENAR\"")
    print_text("   \"ATAU SELAMANYA TERJEBAK DI SINI\"\n")
    jeda()
    
    pilihan_cermin(nama)

def pilihan_cermin(nama):
    """Pemain memilih cermin mana yang harus diikuti"""
    print_text("   Cermin mana yang akan kamu pilih?")
    print_text("   1️⃣  Cermin yang menunjukkan dirimu dengan buku di tangan")
    print_text("   2️⃣  Cermin yang menunjukkan dirimu jatuh")
    print_text("   3️⃣  Cermin yang kosong (tidak ada apa-apa)")
    
    pilihan = input("\n> Pilihan mu: ")
    
    if pilihan == "1":
        cermin_benar(nama)
    elif pilihan == "2" or pilihan == "3":
        cermin_salah(nama)
    else:
        print_text("❌ Pilihan tidak dikenal!")
        jeda()
        pilihan_cermin(nama)

def cermin_benar(nama):
    """Pemain memilih cermin yang benar"""
    garis()
    print_text("\n✨ Cermin bersinar dengan cahaya emas!")
    jeda()
    print_text("   Kamu berjalan melaluinya, rasanya seperti melewati air.")
    jeda()
    print_text("\n   Lorong semakin gelap, semakin panjang...")
    jeda()
    print_text("   Sampai akhirnya kamu melihat POJOK GELAP.")
    jeda()
    
    garis()
    pojok_buku(nama, True)

def cermin_salah(nama):
    """Pemain memilih cermin yang salah"""
    garis()
    print_text("\n❌ Cermin itu berubah menjadi berita gelap!")
    jeda()
    print_text("   Serpihannya terbang ke mana-mana,")
    print_text("   merobek waktu dan ruang di sekitarmu!")
    jeda()
    print_text("\n   Kamu terjebak di antara masa depan dan masa lalu...")
    jeda()
    
    garis()
    pojok_buku(nama, False)

def pojok_buku(nama, berhasil):
    """Pojok lorong - tempat buku disimpan"""
    clear_screen()
    title("🔮 POJOK GELAP 🔮")
    
    if berhasil:
        print_text("\n💫 Di pojok yang paling gelap, ada sesuatu yang bersinar!")
        jeda()
        print_text("   Sebuah BUKU EMAS yang memancarkan cahaya putih suci!")
        jeda()
        
        print_text("\n📖 Tulisan di sampulnya berbunyi:")
        print_text('   \"BUKU NASIB KOTA TELADAN\"')
        jeda()
        
        print_text("\n   Saat kau menyentuhnya, dunia berputar...")
        jeda()
        print_text("   Bayangan-bayangan memohon untuk tidak diambil...")
        jeda()
        print_text("   Tapi kau mengambilnya juga.")
        jeda()
        
        garis()
        ending_selamat(nama)
    else:
        print_text("\n👻 Kamu terjebak di pojok ini, bersama dirimu sendiri")
        print_text("   dari berbagai masa lalu, masa depan, dan sekarang.")
        jeda()
        print_text("   Mereka semua mengapit dan membisikkan hal-hal yang mengerikan...")
        jeda()
        print_text("\n   Kamu melihat buku itu jauh di depan,")
        print_text("   tetapi tidak pernah bisa mencapainya.")
        jeda()
        
        garis()
        ending_trapped(nama)

def recap_dan_persiapan(nama, sumber):
    """Recap ruang sebelumnya dan persiapan untuk Lorong Cermin"""
    garis()
    title("🧠 SEJENAK UNTUK MERESAPI 🧠")
    
    if sumber == "pasar":
        print_text("📖 Kamu baru saja meninggalkan PASAR BISIK SERANGAN...")
        jeda()
        print_text("\n🤔 Apa yang kamu pelajari di sana?\n")
        print_text("   Pedagang dengan mata beribu-ribu mengajarkan kepadamu:")
        print_text("   bahwa kebohongan bisa mengandung kebenaran,")
        print_text("   dan kebenaran bisa disembunyikan di balik kata-kata.")
        jeda()
        print_text("\n   Kamu belajar berpikir KRITIS dan MEMBALIK LOGIKA.")
        jeda()
        
    elif sumber == "menara":
        print_text("📖 Kamu baru saja MENAKLUKKAN MENARA ROOFTOP USWAH...")
        jeda()
        print_text("\n🏆 Kamu berhasil mencapai puncak!\n")
        print_text("   Setiap pertanyaan yang kamu jawab dengan benar")
        print_text("   adalah bukti bahwa PIKIRAN JERNIH bisa mengatasi tantangan.")
        jeda()
        print_text("\n   Di tangan tu meraih PEDANG TERANG yang bersinar,")
        jeda()
        print_text("   simbol dari ketahanan dan keberanian dirimu.")
        jeda()
        
    elif sumber == "menara_gagal":
        print_text("📖 Kamu baru saja JATUH dari MENARA ROOFTOP USWAH...")
        jeda()
        print_text("\n⚠️  Meski jatuh, kamu masih berdiri kembali...\n")
        print_text("   Kegagalan itu bukan akhir, tetapi pembelajaran.")
        print_text("   Kamu bangkit lebih kuat, lebih hati-hati, lebih bijak.")
        jeda()
        print_text("\n   Meski tanpa pedang, hatimu masih penuh harapan.")
        jeda()
    
    elif sumber == "langsung":
        print_text("📖 Kamu memilih untuk langsung menuju LORONG CERMIN...")
        jeda()
        print_text("\n⚡ Tanpa menghentikan diri di Pasar atau Menara,\n")
        print_text("   kamu langsung melangkah ke tantangan terakhir.")
        jeda()
        print_text("   Keputusan ini penuh dengan keberanian... dan ketakutan.")
        jeda()
        print_text("\n   Apa yang akan kamu temukan di lorong itu?")
        jeda()
    
    garis()
    print_text("\n🌌 Sekarang, perjalanan kamu mencapai TITIK KLIMAKS...")
    jeda()
    print_text("\n🪞 Di depanmu tampak:")
    print_text("   LORONG CERMIN — tempat masa depanmu menunggu.")
    jeda()
    
    garis()
    print_text("\n❓ Apakah kamu SIAP menghadapi masa depanmu sendiri?")
    print_text("   Pilih dengan bijak, karena ini keputusan terakhirmu.\n")
    print_text("   1️⃣  Ya, aku siap menghadapi takdirku")
    print_text("   2️⃣  Tunggu, biarkan aku mengingat-ingat sejenak")
    
    pilihan = input("\n> Pilihan mu: ")
    
    if pilihan == "1":
        garis()
        print_text("\n💫 Napasmu dalam-dalam...")
        jeda()
        print_text("   Kaki kamu melangkah menuju Lorong Cermin.")
        jeda()
        print_text("   Tidak ada jalan mundur lagi.")
        jeda()
        garis()
        jeda()
        lorong_cermin(nama)
    elif pilihan == "2":
        garis()
        print_text("\n🧠 Baiklah, mari kita recall apa yang terjadi...\n")
        jeda()
        print_text("   • Kamu menemukan BUKU TUA di perpustakaan")
        print_text("   • Peta membawamu ke KOTA TELADAN")
        print_text("   • Gadis abu-abu menunjukkan 3 jalan: Pasar, Menara, Lorong")
        jeda()
        
        if sumber == "pasar":
            print_text("   • Di Pasar, kamu belajar bahwa SEMUA BERBOHONG")
            print_text("     Tapi di sebalik bohong itu ada KEBENARAN")
            jeda()
        elif sumber == "menara":
            print_text("   • Di Menara, kamu menjawab 5 soal dan BERHASIL!")
            print_text("     Kamu raih PEDANG TERANG!")
            jeda()
        elif sumber == "menara_gagal":
            print_text("   • Di Menara, kamu menjawab soal tapi JATUH")
            print_text("     Tapi kamu bangkit dengan KEDEWASAAN baru")
            jeda()
        elif sumber == "langsung":
            print_text("   • Kamu langsung melompat ke Lorong Cermin")
            print_text("     tanpa berhenti di Pasar atau Menara")
            jeda()
        
        print_text("   • Sekarang kamu di LORONG CERMIN - tempat terakhir")
        print_text("   • Cermin menunjukkan bukan bayangan, tapi MASA DEPAN")
        jeda()
        
        garis()
        print_text("\n✨ Kamu sudah siap. Kamu PASTI bisa lakukan ini.\n")
        jeda()
        recap_dan_persiapan(nama, sumber)
    else:
        print_text("❌ Pilihan tidak dikenal!")
        jeda()
        recap_dan_persiapan(nama, sumber)

def lanjut_perjalanan(nama, sumber):
    """Menghubungkan antar lokasi"""
    print_text("\n🚶 Kamu melanjutkan perjalananmu menuju Lorong Cermin...")
    jeda()
    garis()
    jeda()
    
    recap_dan_persiapan(nama, sumber)

def ending_selamat(nama):
    """Ending bahagia - berhasil mendapatkan buku"""
    title("🎊 ENDING: PENJELAJAH YANG BERUNTUNG 🎊")
    
    print_text(f"🏆 {nama}, kamu telah meraih BUKU NASIB!")
    jeda()
    print_text("\n   Dengan buku itu di tangan, kota Teladan perlahan")
    print_text("   kehilangan daya cengkeramannya atas dirimu.")
    jeda()
    print_text("\n   Dunia mulai bersinar, terang, dan familiar.")
    jeda()
    print_text("\n   Kamu tersadar kembali di perpustakaan tua,")
    print_text("   dengan buku emas masih digenggam tanganmu.")
    jeda()
    
    print_text("\n   Sekarang, kau tahu kebenaran:")
    print_text("   Buku itu bukan milik kota Teladan, tetapi milikmu.")
    jeda()
    print_text("   Dan apapun yang tertulis di dalamnya... adalah masa depanmu.")
    jeda()
    
    garis()
    print_text("\n✨ SELAMAT! ANDA TELAH MENYELESAIKAN PETUALANGAN ✨\n")
    tamat()

def ending_trapped(nama):
    """Ending buruk - terjebak di lorong"""
    title("💀 ENDING: TERJEBAK DALAM WAKTU 💀")
    
    print_text(f"😈 {nama}, kamu terjebak selamanya di Lorong Cermin.")
    jeda()
    print_text("\n   Tidak ada jalan keluar, tidak ada masa depan.")
    jeda()
    print_text("   Hanya bayangan-bayangan masa lalu yang terus menghantui.")
    jeda()
    
    print_text("\n   Di dunia nyata, bayanganmu masih berdiri")
    print_text("   di hadapan perpustakaan tua itu,")
    print_text("   dengan tatapan kosong yang menatap nirvana.")
    jeda()
    
    garis()
    print_text("\n❌ BURUK! ANDA TERJEBAK SELAMANYA ❌\n")
    tamat()

def tamat():
    """Akhir permainan"""
    garis()
    print_text("\n🎮 TERIMA KASIH TELAH BERMAIN KOTA TELADAN! 🎮")
    print_text("    Nasibmu ditentukan oleh pilihan-pilihanmu.")
    print_text("    Setiap jalan memiliki kebenaran yang berbeda.\n")
    garis()

if __name__ == "__main__":
    intro()