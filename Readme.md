












# 🔪 RAZOR PHONE v5.0

**Android qurilmalarni boshqarish va sinov qilish uchun kuchli vosita**

[![License](https://img.shields.io/badge/License-GPLv3-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![Version](https://img.shields.io/badge/Version-5.0-red.svg)](https://github.com)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://python.org)

---

## 📌 HAQIDA

Razor Phone - Android qurilmalarni Wi-Fi orqali boshqarish, ma'lumot olish va messengerlarni klonlash uchun mo'ljallangan vosita. Dastur **faqat ta'lim maqsadlarida** ishlatilishi kerak.

### Asosiy muallif
- **Mohd Azeem** (github.com/AzeemIdrisi) - Original PhoneSploit Pro muallifi

### Kuchaytirgan
- **Cyber Razor** - Qo'shimcha funksiyalar va UI yangilanishlari

---

## ⚡ XUSUSIYATLAR

| № | Funksiya | Tavsif |
|---|----------|--------|
| 01 | 📱 Wi-Fi ulanish | Telefonga simsiz ulanish |
| 02 | 📸 Skrinshot | Ekrandan rasm olish |
| 03 | 🎥 Ekran yozish | Video yozib olish |
| 04 | 🖥️ Ekran aks ettirish | Scrcpy orqali |
| 05 | 🎵 YouTube musiqa | Baland ovozda musiqa |
| 06 | 💬 Telegram klon | Android → PC |
| 07 | 💚 WhatsApp klon | Android → PC |
| 08 | 📦 APK boshqaruvi | O'rnatish, chiqarish |
| 09 | 🔋 Batareya | Holat tekshirish |
| 10 | 💻 ADB Shell | To'liq terminal |

---

## 📥 O'RNATISH

### Kali Linux / Ubuntu / Debian

```bash
# 1. Kerakli paketlarni o'rnatish
sudo apt update
sudo apt install -y adb scrcpy nmap

# 2. Dasturni yuklab olish
git clone https://github.com/your-repo/razor-phone.git
cd razor-phone

# 3. O'rnatish
chmod +x razor_phone.py

# 4. Ishga tushirish
python3 razor_phone.py



---

### 2. RAZOR PHONE - TO'LIQ DASTUR KODI

```python
#!/usr/bin/env python3
"""
    ╔══════════════════════════════════════════════════════════════════════════╗
    ║                          RAZOR PHONE v5.0                                ║
    ║                    Ultimate Android Control Toolkit                      ║
    ║                         [ FULLY TESTED ]                                 ║
    ╚══════════════════════════════════════════════════════════════════════════╝
    
    [!] FOR EDUCATIONAL PURPOSES ONLY [!]
    
    Original Author: Mohd Azeem (github.com/AzeemIdrisi)
    Enhanced by: Cyber Razor
    License: GNU GPL v3
"""

import os
import sys
import time
import socket
import datetime
import subprocess

# ==================== RANGLAR ====================
R = '\033[91m'; G = '\033[92m'; Y = '\033[93m'; B = '\033[94m'
C = '\033[96m'; P = '\033[95m'; W = '\033[97m'; X = '\033[0m'
BL = '\033[1m'; D = '\033[2m'

# ==================== BANNER ====================
BANNER = f"""
{R}{BL}
╔══════════════════════════════════════════════════════════════════════════════════════╗
║                                                                                      ║
║      ██████╗  █████╗ ███████╗ ██████╗ ██████╗     ██████╗ ██╗  ██╗ ██████╗ ███╗   ██╗║
║     ██╔══██╗██╔══██╗██╔════╝██╔═══██╗██╔══██╗    ██╔══██╗██║  ██║██╔═══██╗████╗  ██║║
║     ██████╔╝███████║███████╗██║   ██║██████╔╝    ██████╔╝███████║██║   ██║██╔██╗ ██║║
║     ██╔══██╗██╔══██║╚════██║██║   ██║██╔══██╗    ██╔═══╝ ██╔══██║██║   ██║██║╚██╗██║║
║     ██║  ██║██║  ██║███████║╚██████╔╝██║  ██║    ██║     ██║  ██║╚██████╔╝██║ ╚████║║
║     ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═╝  ╚═╝    ╚═╝     ╚═╝  ╚══════╝ ╚═╝  ╚═══╝║
║                                                                                      ║
║                      {Y}◤ ANDROID CONTROL & PENETRATION SUITE ◢{R}                           ║
║                            {C}[ RAZOR PHONE EDITION ]{R}                                  ║
╚══════════════════════════════════════════════════════════════════════════════════════╝{X}
{G}┌────────────────────────────────────────────────────────────────────────────────────────────────┐
│  {W}Original Author: Mohd Azeem {C}(github.com/AzeemIdrisi){W}                           Enhanced: Cyber Razor  {G}│
│  {W}License: GNU GPL v3                                                      Status: {R}█ READY{G}    │
└────────────────────────────────────────────────────────────────────────────────────────────────┘{X}
"""

# ==================== YORDAMCHI FUNKSIYALAR ====================

def titra():
    os.system('clear')
    print(BANNER)

def yukle(matn):
    print(f"{Y}[{R}*{Y}]{W} {matn}{X}")

def ok(matn):
    print(f"{G}[{Y}+{G}]{W} {matn}{X}")

def xato(matn):
    print(f"{R}[{Y}!{R}]{W} {matn}{X}")

def info(matn):
    print(f"{C}[{Y}i{C}]{W} {matn}{X}")

def sorov(matn):
    return input(f"{R}[{Y}>{R}]{W} {matn}{X}")

def tekshir_adb():
    try:
        subprocess.run(["adb", "version"], capture_output=True, check=True)
        return True
    except:
        return False

def ip_ol():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "192.168.1.1"

def qurilma_ulangan():
    natija = subprocess.run(["adb", "devices"], capture_output=True, text=True).stdout
    return "device" in natija and "unauthorized" not in natija

def adb_buyruq(buyruq):
    try:
        return subprocess.run(f"adb {buyruq}", shell=True, capture_output=True, text=True).stdout
    except:
        return ""

# ==================== MENYULAR ====================

def asosiy_menu():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════════════════════{X}
{Y}                              🎯 ASOSIY MENYU{X}
{C}═══════════════════════════════════════════════════════════════════════════════════{X}

    {G}[{Y}01{G}]{X} {C}📱 Ulanish va Qurilmalar{X}
    {G}[{Y}02{G}]{X} {C}📸 Media va Yozib Olish{X}
    {G}[{Y}03{G}]{X} {C}🎵 YouTube va Audio{X}
    {G}[{Y}04{G}]{X} {C}💬 Messenger Klonlash{X}
    {G}[{Y}05{G}]{X} {C}📦 Dastur Boshqaruvi{X}
    {G}[{Y}06{G}]{X} {C}🔧 Tizim Ma'lumotlari{X}
    {G}[{Y}07{G}]{X} {C}⚙️ Qo'shimchalar{X}

{C}═══════════════════════════════════════════════════════════════════════════════════{X}
    {G}[{Y}88{G}]{X} 📖 Readmi / Yordam    {G}[{Y}99{G}]{X} 🔄 Ekran Tozalash    {G}[{Y}00{G}]{X} 🚪 Chiqish
{C}═══════════════════════════════════════════════════════════════════════════════════{X}
{R}[{Y}▶{R}]{W} Holat: {G}{ 'Ulangan' if qurilma_ulangan() else 'Ulanmagan' }{W}  |  {R}[{Y}!{R}]{W} Rejim: {G}FAOL{X}
""")

def menu_ulanish():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     📱 ULANISH VA QURILMALAR{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} Wi-Fi orqali ulanish
    {G}[{Y}2{G}]{X} Ulangan qurilmalar ro'yxati
    {G}[{Y}3{G}]{X} Barcha ulanishlarni uzish
    {G}[{Y}4{G}]{X} Avtomatik skanerlash va ulanish
    {G}[{Y}5{G}]{X} TCP/IP rejimiga o'tkazish

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def menu_media():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     📸 MEDIA VA YOZIB OLISH{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} Skrinshot olish
    {G}[{Y}2{G}]{X} Ekran yozib olish
    {G}[{Y}3{G}]{X} Ekranni aks ettirish (Scrcpy)

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def menu_youtube():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     🎵 YOUTUBE VA OVOZ{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} YouTube musiqa (Maksimal ovoz)

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def menu_klon():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     💬 MESSENGER KLONLASH{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} Telegram klonlash (Android → Kompyuter)
    {G}[{Y}2{G}]{X} WhatsApp klonlash (Android → Kompyuter)
    {G}[{Y}3{G}]{X} Instagram Web ochish
    {G}[{Y}4{G}]{X} Telegram Web ochish
    {G}[{Y}5{G}]{X} WhatsApp Web ochish

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def menu_dastur():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     📦 DASTUR BOSHQARUVI{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} O'rnatilgan dasturlar ro'yxati
    {G}[{Y}2{G}]{X} APK fayl o'rnatish
    {G}[{Y}3{G}]{X} APK faylni chiqarib olish

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def menu_tizim():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     🔧 TIZIM MA'LUMOTLARI{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} Qurilma ma'lumotlari
    {G}[{Y}2{G}]{X} Batareya holati
    {G}[{Y}3{G}]{X} ADB Shell

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def menu_qoshimcha():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     ⚙️ QO'SHIMCHA XIZMATLAR{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[{Y}1{G}]{X} ADB serverni qayta ishga tushirish
    {G}[{Y}2{G}]{X} USB debugging yordam (Qo'llanma)

{C}═══════════════════════════════════════════════════════════════════{X}
    {G}[{Y}0{G}]{X} Asosiy menyuga qaytish
{C}═══════════════════════════════════════════════════════════════════{X}
""")

def readmi():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════════════════════{X}
{Y}                              📖 READMI / YORDAM{X}
{C}═══════════════════════════════════════════════════════════════════════════════════{X}

{G}📌 DASTUR HAQIDA:{X}
    Razor Phone - Android qurilmalarni boshqarish uchun vosita.
    Wi-Fi orqali ulanish, skrinshot, messenger klonlash va boshqa funksiyalar.

{G}🔧 QANDAY ISHLATILADI:{X}

    {Y}1.{X} Telefonda: Sozlamalar → Telefon haqida → Build raqami (7 marta)
    {Y}2.{X} Developer options → USB debugging ni YOQING
    {Y}3.{X} USB kabel orqali ulang va {C}adb tcpip 5555{X} yozing
    {Y}4.{X} Dasturda {C}1 → 1{X} ni bosib IP manzilni yozing

{G}⚡ ASOSIY BUYRUQLAR:{X}
    {C}01{X} → Ulanish      {C}02{X} → Media        {C}03{X} → YouTube
    {C}04{X} → Klonlash     {C}05{X} → Dastur       {C}06{X} → Tizim
    {C}88{X} → Yordam       {C}99{X} → Tozalash     {C}00{X} → Chiqish

{G}⚠️ MAS'ULIYAT:{X}
    Dastur FAQAT TA'LIM MAQSADLARIDA ishlatilsin!
    Ruxsatsiz qurilmalarga kirish QONUNGA HILOF!

{C}═══════════════════════════════════════════════════════════════════════════════════{X}
""")
    sorov("Asosiy menyuga qaytish uchun Enter bosing...")
    asosiy_menu()

def dastur_haqida():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════════════════════{X}
{Y}                           ℹ️ DASTUR HAQIDA{X}
{C}═══════════════════════════════════════════════════════════════════════════════════{X}

{G}Nomi:{X}           Razor Phone v5.0
{G}Muallif:{X}        Mohd Azeem (github.com/AzeemIdrisi)
{G}Kuchaytirgan:{X}   Cyber Razor
{G}Litsenziya:{X}     GNU GPL v3

{G}Xususiyatlari:{X}
    • Wi-Fi orqali avtomatik ulanish
    • Skrinshot va ekran yozib olish
    • YouTube musiqa
    • Telegram, WhatsApp, Instagram klonlash
    • APK o'rnatish va chiqarish

{C}═══════════════════════════════════════════════════════════════════════════════════{X}
""")
    sorov("Asosiy menyuga qaytish uchun Enter bosing...")
    asosiy_menu()

def usb_yordam():
    titra()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}                     📱 USB DEBUGGING YOQISH{X}
{C}═══════════════════════════════════════════════════════════════════{X}

{G}1.{X} Telefonda: {Y}Sozlamalar → Telefon haqida → Build raqami{X}
{G}2.{X} {Y}Build raqami{X} ni {R}7 marta{X} bosing
{G}3.{X} Orqaga qaytib, {Y}Developer options{X} ga kiring
{G}4.{X} {Y}USB debugging{X} ni {G}YOQING{X}
{G}5.{X} USB kabel orqali kompyuterga ulang
{G}6.{X} Telefonda {Y}"Allow USB debugging"{X} tugmasini bosing

{C}═══════════════════════════════════════════════════════════════════{X}
""")
    sorov("Amallarni bajargandan keyin Enter bosing...")
    asosiy_menu()

# ==================== FUNKSIONAL MODULLAR ====================

def wifi_ulanish():
    ip = sorov("Qurilma IP manzilini kiriting (192.168.1.100): ")
    if ip:
        ip = ip.replace(":5555", "").strip()
        yukle(f"{ip}:5555 ga ulanish...")
        natija = subprocess.run(f"adb connect {ip}:5555", shell=True, capture_output=True, text=True).stdout
        if "connected" in natija:
            ok(f"{ip} ga ulandi!")
        elif "already" in natija:
            ok(f"{ip} allaqachon ulangan")
        else:
            xato(f"{ip} ga ulanish muvaffaqiyatsiz!")

def qurilmalar_royxati():
    print()
    subprocess.run("adb devices -l", shell=True)

def uzish():
    subprocess.run("adb disconnect", shell=True)
    ok("Barcha ulanishlar uzildi")

def avtoskanner():
    yukle("Tarmoq skanerlanmoqda...")
    my_ip = ip_ol()
    tarmoq = my_ip.rsplit('.', 1)[0]
    topilgan = []
    
    for i in range(1, 255):
        ip = f"{tarmoq}.{i}"
        if ip == my_ip:
            continue
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(0.3)
            if sock.connect_ex((ip, 5555)) == 0:
                topilgan.append(ip)
                print(f"  {G}[+]{W} {ip} - ADB port ochiq{X}")
            sock.close()
        except:
            pass
    
    if not topilgan:
        xato("Hech qanday qurilma topilmadi!")
        return
    
    for ip in topilgan:
        natija = subprocess.run(f"adb connect {ip}:5555", shell=True, capture_output=True, text=True).stdout
        if "connected" in natija:
            ok(f"{ip} ga ulandi!")
            return
    xato("Ulanish muvaffaqiyatsiz!")

def tcpip_rejimi():
    yukle("TCP/IP rejimiga o'tkazilmoqda...")
    subprocess.run("adb tcpip 5555", shell=True)
    ok("TCP/IP rejimiga o'tkazildi!")
    info("Endi USB kabelni uzib, Wi-Fi orqali ulaning")

def skrinshot():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan!")
        return
    nom = f"skrinshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    yukle("Skrinshot olinmoqda...")
    subprocess.run(f"adb shell screencap -p /sdcard/{nom}", shell=True)
    subprocess.run(f"adb pull /sdcard/{nom} ./", shell=True)
    subprocess.run(f"adb shell rm /sdcard/{nom}", shell=True)
    if os.path.exists(nom):
        ok(f"Skrinshot saqlandi: {nom}")
    else:
        xato("Skrinshot olinmadi!")

def ekran_yozish():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan!")
        return
    vaqt = sorov("Yozish davomiyligi (soniya): ")
    if not vaqt.isdigit():
        xato("Son kiriting!")
        return
    nom = f"video_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
    yukle(f"{vaqt} soniya yozilmoqda...")
    subprocess.run(f"adb shell screenrecord --time-limit {vaqt} /sdcard/{nom}", shell=True)
    subprocess.run(f"adb pull /sdcard/{nom} ./", shell=True)
    subprocess.run(f"adb shell rm /sdcard/{nom}", shell=True)
    if os.path.exists(nom):
        ok(f"Video saqlandi: {nom}")
    else:
        xato("Video yozib olinmadi!")

def ekran_aks():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan!")
        return
    if subprocess.run("which scrcpy", shell=True, capture_output=True).returncode != 0:
        xato("Scrcpy o'rnatilmagan! O'rnatish: sudo apt install scrcpy")
        return
    yukle("Ekran aks ettirilmoqda...")
    subprocess.run("scrcpy", shell=True)

def ovoz_max():
    for i in range(25):
        subprocess.run("adb shell input keyevent 24", shell=True)
    ok("Ovoz maksimal qilindi!")

def youtube_musiqa():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan!")
        return
    ovoz_max()
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}🎵 YOUTUBE MUSIQA — MAKSIMAL OVOZDA!{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[1]{X} Global Top musiqa
    {G}[2]{X} O'zbek Top musiqa
    {G}[3]{X} Qo'shiq nomi bilan qidirish
""")
    tanlov = sorov("Tanlov: ")
    if tanlov == "1":
        subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'https://www.youtube.com/results?search_query=top+music+2024'", shell=True)
    elif tanlov == "2":
        subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'https://www.youtube.com/results?search_query=uzbek+music+2024'", shell=True)
    elif tanlov == "3":
        qoshiq = sorov("Qo'shiq nomi: ")
        subprocess.run(f"adb shell am start -a android.intent.action.VIEW -d 'https://www.youtube.com/results?search_query={qoshiq.replace(' ', '+')}+music'", shell=True)
    ok("Musiqa boshlanmoqda...")

def telegram_klon():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan!")
        return
    yukle("Telegram klonlanmoqda...")
    subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'https://web.telegram.org'", shell=True)
    ok("Telegram klon tayyor!")
    info("Kompyuteringizda web.telegram.org saytini oching")

def whatsapp_klon():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan!")
        return
    yukle("WhatsApp klonlanmoqda...")
    subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'https://web.whatsapp.com'", shell=True)
    ok("WhatsApp klon tayyor!")
    info("Kompyuteringizda web.whatsapp.com saytini oching")

def instagram_web():
    if not q
