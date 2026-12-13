import asyncio
import edge_tts
import playsound
import os
import time

SUARA_SAAT_INI = "id-ID-GadisNeural"
volume_sekarang = 80
nama_user = ""
panggilan = ""

def ngomong(teks):
    print(f"INCE: {teks}")
    async def bikin():
        tts = edge_tts.Communicate(teks, SUARA_SAAT_INI, rate="+5%")
        await tts.save("ince_suara.mp3")
    asyncio.run(bikin())
    playsound.playsound("ince_suara.mp3")
    try:
        os.remove("ince_suara.mp3")
    except:
        pass

def ganti_suara(pilihan):
    global SUARA_SAAT_INI
    if pilihan == 'laki':
        SUARA_SAAT_INI = "id-ID-ArdiNeural"
    else:
        SUARA_SAAT_INI = "id-ID-GadisNeural"

print("==========================================")
print("   INCE VOICE V.1 - PERTAMA KALI INSTALL  ")
print("==========================================")
ngomong("Halo! Kenalin, aku Ince Voice! Asisten suara pribadi kamu!")

nama_user = input("INCE: Kamu namanya siapa? Ketik di sini: ")
panggilan = input(f"INCE: Oke {nama_user}, kamu mau aku panggil apa? : ")

print("\n1. Laki-laki (Ardi)")
print("2. Perempuan (Gadis)")
pilih = input("Ketik 1 atau 2: ")
if pilih == "1":
    ganti_suara('laki')
    suara_pilihan = "laki-laki"
else:
    ganti_suara('perempuan')
    suara_pilihan = "perempuan"

ngomong(f"Siap {panggilan} {nama_user}! Mulai sekarang aku pake suara {suara_pilihan} dan manggil kamu {panggilan} {nama_user}!")

print("\n[NOTIFIKASI: WA MASUK DARI BU LILIS!]")
ngomong(f"{panggilan} {nama_user}, ada WA masuk dari Bu Lilis, katanya: Besok rapat jam 9, datang ya! Mau aku balesin gak?")

print("\n--- CONTOH PERINTAH ---")
print("- bales: siap Bu, besok saya datang")
print("- gedein volume / kecilin volume")
print("- ganti suara laki / ganti suara perempuan")
print("- keluar")

while True:
    perintah = input(f"\n{panggilan} {nama_user} ngomong apa? : ")
    if perintah.lower() == "keluar":
        ngomong(f"Siap {panggilan}, Ince istirahat dulu ya!")
        break
    elif "bales" in perintah.lower() or "kirim" in perintah.lower():
        pesan = perintah.replace("bales", "").replace("kirim", "").strip()
        ngomong(f"Siap {panggilan}, udah aku kirim ke Bu Lilis, pesannya: {pesan}")
        print(f"[INCE MENGIRIM WA KE BU LILIS]: {pesan}")
    elif "gedein" in perintah.lower() or "keras" in perintah.lower():
        volume_sekarang += 20
        if volume_sekarang > 100:
            volume_sekarang = 100
        ngomong(f"Siap {panggilan}, udah aku gedein! Sekarang volume {volume_sekarang} persen!")
    elif "kecilin" in perintah.lower() or "pelan" in perintah.lower():
        volume_sekarang -= 20
        if volume_sekarang < 0:
            volume_sekarang = 0
        ngomong(f"Siap {panggilan}, udah aku kecilin! Sekarang volume {volume_sekarang} persen!")
    elif "suara laki" in perintah.lower():
        ganti_suara('laki')
        ngomong(f"Siap {panggilan}, sekarang aku pake suara laki-laki! Gimana, gagah kan?")
    elif "suara perempuan" in perintah.lower():
        ganti_suara('perempuan')
        ngomong(f"Siap {panggilan}, sekarang aku pake suara perempuan! Gimana, lembut kan?")
    else:
        ngomong(f"{panggilan}, Bos bilang {perintah}, mau aku kirim ke Bu Lilis? Ketik bales titik dua, terus pesannya!")