import os
import requests
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

# ==========================================
# KONFIGURASI
# ==========================================

API_KEY = "MASUKKAN_API_KEY_BAI_ANDA"
API_URL = "https://api.b.ai/v1/chat/completions"

console = Console()

# ==========================================
# DATA MATERI
# ==========================================

LESSONS = {
    "1": {
        "title": "التعارف (Perkenalan Diri)",
        "content": """
التعارف هو تقديم النفس للآخرين.

Contoh:
اسمي أحمد.
أنا طالب في الجامعة.
أسكن في جاكرتا.

Artinya:
Nama saya Ahmad.
Saya mahasiswa.
Saya tinggal di Jakarta.
"""
    },

    "2": {
        "title": "المدرسة (Sekolah)",
        "content": """
المدرسة مكان نتعلم فيه العلوم المختلفة.

Contoh:
مدرستي كبيرة.
فيها مكتبة واسعة.
أحب الدراسة فيها.

Artinya:
Sekolah saya besar.
Di dalamnya ada perpustakaan luas.
Saya suka belajar di sana.
"""
    },

    "3": {
        "title": "الأسرة (Keluarga)",
        "content": """
الأسرة هي المجموعة التي يعيش معها الإنسان.

Contoh:
أسرتي كبيرة.
لدي أب وأم وأختان.
نعيش بسعادة.

Artinya:
Keluarga saya besar.
Saya memiliki ayah, ibu, dan dua saudara perempuan.
Kami hidup bahagia.
"""
    }
}

# ==========================================
# DATA LATIHAN
# ==========================================

EXERCISES = {
    "1": """
Tulislah perkenalan diri dalam Bahasa Arab
minimal 3 kalimat.
""",

    "2": """
Tulislah 5 kalimat tentang sekolahmu
dalam Bahasa Arab.
""",

    "3": """
Tulislah deskripsi keluargamu
minimal 5 kalimat Bahasa Arab.
"""
}


# ==========================================
# FUNGSI AI
# ==========================================

def ask_bai(prompt):

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "bai-chat",
        "messages": [
            {
                "role": "system",
                "content": """
Anda adalah Guru Bahasa Arab Profesional
yang fokus pada Maharah Kitabah.

Tugas Anda:

1. Mengoreksi tulisan Bahasa Arab siswa.
2. Memperbaiki kesalahan nahwu.
3. Memperbaiki kesalahan sharaf.
4. Menjelaskan kesalahan yang ditemukan.
5. Memberikan nilai 0-100.

Format jawaban:

📊 NILAI

✅ KELEBIHAN

❌ KESALAHAN

✏️ PERBAIKAN

📚 PENJELASAN

🎯 LATIHAN BERIKUTNYA
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    }

    try:

        response = requests.post(
            API_URL,
            headers=headers,
            json=payload,
            timeout=60
        )

        data = response.json()

        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"Terjadi kesalahan:\n{e}"


# ==========================================
# MENU
# ==========================================

def show_header():

    console.print(
        Panel.fit(
            """
🤖 ARABIC WRITING AI TUTOR

Maharah Kitabah Learning Assistant
Pembelajaran Bahasa Arab Berbasis AI
            """,
            border_style="cyan"
        )
    )


def show_menu():

    table = Table(
        title="MENU UTAMA",
        show_header=True,
        header_style="bold cyan"
    )

    table.add_column("No", justify="center")
    table.add_column("Fitur")

    table.add_row("1", "📚 Materi Pembelajaran")
    table.add_row("2", "✍️ Latihan Menulis")
    table.add_row("3", "📝 Koreksi Tulisan")
    table.add_row("4", "🤖 Chat dengan Tutor AI")
    table.add_row("5", "🚪 Keluar")

    console.print(table)


# ==========================================
# MATERI
# ==========================================

def materi():

    console.print("\n[bold yellow]Daftar Materi[/bold yellow]\n")

    for key, value in LESSONS.items():
        console.print(f"{key}. {value['title']}")

    pilih = input("\nPilih materi: ")

    if pilih in LESSONS:

        console.print(
            Panel(
                LESSONS[pilih]["content"],
                title=LESSONS[pilih]["title"],
                border_style="green"
            )
        )


# ==========================================
# LATIHAN
# ==========================================

def latihan():

    console.print("\n[bold yellow]Daftar Latihan[/bold yellow]\n")

    console.print("1. Perkenalan Diri")
    console.print("2. Sekolah")
    console.print("3. Keluarga")

    pilih = input("\nPilih latihan: ")

    if pilih in EXERCISES:

        console.print(
            Panel(
                EXERCISES[pilih],
                title="SOAL LATIHAN",
                border_style="blue"
            )
        )

        jawaban = input("\nTulis jawaban Anda:\n\n")

        console.print(
            "\n[bold cyan]Sedang menilai tulisan...[/bold cyan]\n"
        )

        hasil = ask_bai(
            f"Nilai dan koreksi tulisan Bahasa Arab berikut:\n\n{jawaban}"
        )

        console.print(
            Panel(
                hasil,
                title="HASIL EVALUASI",
                border_style="green"
            )
        )


# ==========================================
# KOREKSI LANGSUNG
# ==========================================

def koreksi():

    tulisan = input(
        "\nMasukkan tulisan Bahasa Arab:\n\n"
    )

    hasil = ask_bai(
        f"Koreksi tulisan berikut:\n\n{tulisan}"
    )

    console.print(
        Panel(
            hasil,
            title="KOREKSI KITABAH",
            border_style="green"
        )
    )


# ==========================================
# CHAT AI
# ==========================================

def chat_ai():

    console.print(
        Panel(
            "Mode Chat Tutor AI Aktif\nketik 'keluar' untuk kembali.",
            border_style="yellow"
        )
    )

    while True:

        user = input("\nAnda : ")

        if user.lower() == "keluar":
            break

        jawaban = ask_bai(user)

        console.print(
            Panel(
                jawaban,
                title="Tutor AI",
                border_style="cyan"
            )
        )


# ==========================================
# MAIN PROGRAM
# ==========================================

while True:

    show_header()
    show_menu()

    pilihan = input("\nPilih Menu : ")

    if pilihan == "1":
        materi()

    elif pilihan == "2":
        latihan()

    elif pilihan == "3":
        koreksi()

    elif pilihan == "4":
        chat_ai()

    elif pilihan == "5":

        console.print(
            Panel(
                "Terima kasih telah belajar Bahasa Arab 😊",
                border_style="green"
            )
        )

        break

    input("\nTekan ENTER untuk melanjutkan...")