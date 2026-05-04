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
import threading

# ==================== RANGLAR ====================
R = '\033[91m'      # Qizil
G = '\033[92m'      # Yashil
Y = '\033[93m'      # Sariq
B = '\033[94m'      # Ko'k
C = '\033[96m'      # Havorang
P = '\033[95m'      # Binafsha
W = '\033[97m'      # Oq
X = '\033[0m'       # Bekor
BL = '\033[1m'      # Qalin
D = '\033[2m'       # Xira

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

def titra(narsa):
    """Ekran tozalash"""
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

def kutish(soniya):
    time.sleep(soniya)

def tekshir_adb():
    """ADB o'rnatilganligini tekshirish"""
    try:
        subprocess.run(["adb", "version"], capture_output=True, check=True)
        return True
    except:
        return False

def ip_ol():
    """Kompyuter IP manzilini olish"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "192.168.1.1"

def qurilma_ulangan():
    """Qurilma ulanganligini tekshirish"""
    natija = subprocess.run(["adb", "devices"], capture_output=True, text=True).stdout
    return "device" in natija and "unauthorized" not in natija

def adb_buyruq(buyruq):
    """ADB buyrug'ini bajarish"""
    try:
        return subprocess.run(f"adb {buyruq}", shell=True, capture_output=True, text=True).stdout
    except:
        return ""

# ==================== UI MENYULAR ====================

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
    {G}[{Y}88{G}]{X} ℹ️ Readmi / Yordam    {G}[{Y}99{G}]{X} Ekran Tozalash    {G}[{Y}00{G}]{X} Chiqish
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
    {G}[{Y}2{G}]{X} YouTube video qidirish
    {G}[{Y}3{G}]{X} Trending videolar
    {G}[{Y}4{G}]{X} Ovozni boshqarish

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
    {G}[{Y}3{G}]{X} Dasturni o'chirish
    {G}[{Y}4{G}]{X} APK faylni chiqarib olish
    {G}[{Y}5{G}]{X} Dasturni ishga tushirish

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
    {G}[{Y}4{G}]{X} Qurilmani qayta ishga tushirish
    {G}[{Y}5{G}]{X} Qurilmani o'chirish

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
    {G}[{Y}3{G}]{X} Dastur haqida ma'lumot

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
    Razor Phone - Android qurilmalarni boshqarish uchun mo'ljallangan vosita.
    Wi-Fi orqali ulanish, skrinshot, ekran yozish, messenger klonlash va boshqa
    ko'plab funksiyalarni o'z ichiga oladi.

{G}🔧 QANDAY ISHLATILADI:{X}

    {Y}1.{X} BIRINCHI MARTA:
       - Telefonda Developer Options → USB debugging ni YOQING
       - USB kabel orqali telefonga ulaning
       - Termainalda: {C}adb tcpip 5555{X} yozing

    {Y}2.{X} WI-FI ORQALI ULANISH:
       - Telefon IP manzilini bilib oling
       - Dasturda {C}1 → 1{X} ni bosing va IP manzilni yozing

    {Y}3.{X} AVTOMATIK ULANISH:
       - {C}1 → 4{X} ni bosing, dastur avtomatik topadi va ulanadi

{G}⚡ ASOSIY BUYRUQLAR:{X}
    {C}1{X} → Ulanish menyusi      {C}2{X} → Media menyusi
    {C}3{X} → YouTube menyusi      {C}4{X} → Klonlash menyusi
    {C}5{X} → Dastur menyusi       {C}6{X} → Tizim menyusi
    {C}88{X} → Bu yordam oynasi     {C}99{X} → Ekran tozalash
    {C}00{X} → Dasturdan chiqish

{G}⚠️ MUHIM ESGA OLISH:{X}
    ✓ Dastur faqat ruxsat etilgan qurilmalarda ishlatilsin
    ✓ Mualliflik huquqi: Mohd Azeem
    ✓ Litsenziya: GNU GPL v3

{C}═══════════════════════════════════════════════════════════════════════════════════{X}
""")
    sorov("Asosiy menyuga qaytish uchun Enter bosing...")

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
{G}Til:{X}            O'zbekcha / English

{G}Xususiyatlari:{X}
    • Wi-Fi orqali avtomatik ulanish
    • Skrinshot va ekran yozib olish
    • YouTube musiqa va video
    • Telegram, WhatsApp, Instagram klonlash
    • APK o'rnatish va chiqarib olish
    • Qurilma ma'lumotlari va batareya holati

{C}═══════════════════════════════════════════════════════════════════════════════════{X}
""")
    sorov("Asosiy menyuga qaytish uchun Enter bosing...")

# ==================== FUNKSIONAL MODULLAR ====================

def wifi_ulanish():
    if not qurilma_ulangan():
        info("Wi-Fi orqali ulanish uchun avval USB orqali bir marta ulanish kerak")
        info("USB kabel orqali ulang va 'adb tcpip 5555' ni bajaring")
    
    ip = sorov("Qurilma IP manzilini kiriting (masalan: 192.168.1.100): ")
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
            info("Telefonda USB debugging yoqilganligini tekshiring")

def qurilmalar_royxati():
    print()
    ok("Ulangan qurilmalar:")
    print("-" * 50)
    subprocess.run("adb devices -l", shell=True)
    print("-" * 50)

def uzish():
    subprocess.run("adb disconnect", shell=True)
    ok("Barcha ulanishlar uzildi")

def avtoskanner():
    yukle("Tarmoq skanerlanmoqda...")
    my_ip = ip_ol()
    tarmoq = my_ip.rsplit('.', 1)[0]
    topilgan = []
    
    info(f"Tarmoq: {tarmoq}.0/24")
    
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
        info("Telefonda USB debugging yoqilganligini tekshiring")
        return
    
    info(f"{len(topilgan)} ta qurilma topildi")
    for ip in topilgan:
        yukle(f"{ip} ga ulanish...")
        natija = subprocess.run(f"adb connect {ip}:5555", shell=True, capture_output=True, text=True).stdout
        if "connected" in natija:
            ok(f"{ip} ga ulandi!")
            return
    xato("Ulanish muvaffaqiyatsiz!")

def tcpip_rejimi():
    yukle("TCP/IP rejimiga o'tkazilmoqda...")
    natija = subprocess.run("adb tcpip 5555", shell=True, capture_output=True, text=True).stdout
    if "restarting" in natija:
        ok("TCP/IP rejimiga o'tkazildi (port: 5555)")
        info("Endi USB kabelni uzib, Wi-Fi orqali ulaning")
    else:
        xato("TCP/IP rejimiga o'tkazish muvaffaqiyatsiz!")
        info("USB kabel orqali ulanganligingizni tekshiring")

def skrinshot():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    nom = f"skrinshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    yukle("Skrinshot olinmoqda...")
    
    subprocess.run(f"adb shell screencap -p /sdcard/{nom}", shell=True, capture_output=True)
    subprocess.run(f"adb pull /sdcard/{nom} ./", shell=True, capture_output=True)
    subprocess.run(f"adb shell rm /sdcard/{nom}", shell=True, capture_output=True)
    
    if os.path.exists(nom):
        ok(f"Skrinshot saqlandi: {nom}")
    else:
        xato("Skrinshot olinmadi!")

def ekran_yozish():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    vaqt = sorov("Yozish davomiyligi (soniya): ")
    if not vaqt.isdigit():
        xato("Son kiriting!")
        return
    
    nom = f"video_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
    yukle(f"{vaqt} soniya yozilmoqda...")
    
    subprocess.run(f"adb shell screenrecord --time-limit {vaqt} /sdcard/{nom}", shell=True, capture_output=True)
    subprocess.run(f"adb pull /sdcard/{nom} ./", shell=True, capture_output=True)
    subprocess.run(f"adb shell rm /sdcard/{nom}", shell=True, capture_output=True)
    
    if os.path.exists(nom):
        ok(f"Video saqlandi: {nom}")
    else:
        xato("Video yozib olinmadi!")

def ekran_aks():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    # Scrcpy ni tekshirish
    if subprocess.run("which scrcpy", shell=True, capture_output=True).returncode != 0:
        xato("Scrcpy o'rnatilmagan!")
        info("O'rnatish: sudo apt install scrcpy")
        return
    
    yukle("Ekran aks ettirilmoqda...")
    info("Chiqish uchun Ctrl+C ni bosing")
    subprocess.run("scrcpy", shell=True)

def ovoz_max():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    for i in range(25):
        subprocess.run("adb shell input keyevent 24", shell=True, capture_output=True)
    ok("Ovoz maksimal qilindi!")

def youtube_musiqa():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    print(f"""
{C}═══════════════════════════════════════════════════════════════════{X}
{Y}🎵 YOUTUBE MUSIQA — MAKSIMAL OVOZDA!{X}
{C}═══════════════════════════════════════════════════════════════════{X}

    {G}[1]{X} Global Top musiqa
    {G}[2]{X} O'zbek Top musiqa
    {G}[3]{X} Rus Top musiqa
    {G}[4]{X} Qo'shiq nomi bilan qidirish
    {G}[5]{X} YouTube URL qo'yish
""")
    
    tanlov = sorov("Tanlov: ")
    
    ovoz_max()
    
    urls = {
        "1": "https://www.youtube.com/results?search_query=top+music+2024",
        "2": "https://www.youtube.com/results?search_query=uzbek+music+2024",
        "3": "https://www.youtube.com/results?search_query=russian+music+2024"
    }
    
    if tanlov in urls:
        subprocess.run(f"adb shell am start -a android.intent.action.VIEW -d '{urls[tanlov]}'", shell=True)
        ok("Musiqa boshlanmoqda...")
    elif tanlov == "4":
        qoshiq = sorov("Qo'shiq nomi: ")
        url = f"https://www.youtube.com/results?search_query={qoshiq.replace(' ', '+')}+music"
        subprocess.run(f"adb shell am start -a android.intent.action.VIEW -d '{url}'", shell=True)
        ok("Qidiruv boshlanmoqda...")
    elif tanlov == "5":
        url = sorov("YouTube URL: ")
        subprocess.run(f"adb shell am start -a android.intent.action.VIEW -d '{url}'", shell=True)
        ok("Video ochilmoqda...")

def telegram_klon():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    yukle("Telegram klonlanmoqda...")
    subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'https://web.telegram.org'", shell=True)
    kutish(1)
    subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'tg://login'", shell=True)
    ok("Telegram klon tayyor!")
    info("Kompyuteringizda web.telegram.org saytini oching")
    info("Telefonda QR kodni skanerlang")

def whatsapp_klon():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    yukle("WhatsApp klonlanmoqda...")
    subprocess.run("adb shell am start -a android.intent.action.VIEW -d 'https://web.whatsapp.com'", shell=True)
    ok("WhatsApp klon tayyor!")
    info("Kompyuteringizda web.whatsapp.com saytini oching")
    info("Telefonda WhatsApp → Connected Devices → Link a Device")

def qurilma_info():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    print(f"\n{G}[+]{W} Qurilma ma'lumotlari:{X}\n")
    print(f"{Y}Model:{X}           {adb_buyruq('shell getprop ro.product.model').strip()}")
    print(f"{Y}Ishlab chiqaruvchi:{X} {adb_buyruq('shell getprop ro.product.manufacturer').strip()}")
    print(f"{Y}Android versiya:{X} {adb_buyruq('shell getprop ro.build.version.release').strip()}")
    print(f"{Y}SDK versiya:{X}     {adb_buyruq('shell getprop ro.build.version.sdk').strip()}")

def batareya():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    print(f"\n{G}[+]{W} Batareya holati:{X}\n")
    bat = adb_buyruq("shell dumpsys battery")
    for line in bat.split('\n'):
        if any(x in line for x in ['level', 'status', 'temperature']):
            print(f"  {line.strip()}")

def adb_shell():
    if not qurilma_ulangan():
        xato("Qurilma ulanmagan! Avval ulaning")
        return
    
    print(f"\n{Y}[!]{W} ADB Shell. Chiqish: exit yozing{X}\n")
    subprocess.run("adb shell", shell=True)

def adb_restart():
    yukle("ADB server qayta ishga tushirilmoqda...")
    subprocess.run("adb kill-server", shell=True)
    kutish(1)
    subprocess.run("adb start-server", shell=True)
    ok("ADB server qayta ishga tushdi")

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
    titra()

# ==================== ASOSIY LOOP ====================

def main():
    """Asosiy dastur loopi"""
    # ADB tekshirish
    if not tekshir_adb():
        titra()
        xato("ADB o'rnatilmagan!")
        info("O'rnatish: sudo apt install adb")
        info("Yoki: sudo apt install android-tools-adb")
        sys.exit(1)
    
    # Asosiy menyu
    asosiy_menu()
    
    while True:
        try:
            tanlov = sorov("")
            
            # Chiqish
            if tanlov == "00" or tanlov == "0":
                print(f"\n{Y}[!]{W} Razor Phone dan chiqilmoqda...{X}")
                sys.exit(0)
            
            # Readmi
            elif tanlov == "88":
                readmi()
                asosiy_menu()
            
            # Ekran tozalash
            elif tanlov == "99":
                asosiy_menu()
            
            # MENU 1 - Ulanish
            elif tanlov == "1":
                menu_ulanish()
                sub = sorov("")
                if sub == "1":
                    wifi_ulanish()
                elif sub == "2":
                    qurilmalar_royxati()
                elif sub == "3":
                    uzish()
                elif sub == "4":
                    avtoskanner()
                elif sub == "5":
                    tcpip_rejimi()
                elif sub == "0":
                    asosiy_menu()
            
            # MENU 2 - Media
            elif tanlov == "2":
                menu_media()
                sub = sorov("")
                if sub == "1":
                    skrinshot()
                elif sub == "2":
                    ekran_yozish()
                elif sub == "3":
                    ekran_aks()
                elif sub == "0":
                    asosiy_menu()
            
            # MENU 3 - YouTube
            elif tanlov == "3":
                menu_youtube()
                sub = sorov("")
                if sub == "1":
                    youtube_musiqa()
                elif sub == "0":
                    asosiy_menu()
            
            # MENU 4 - Klonlash
            elif tanlov == "4":
                menu_klon()
               