# --- 1. KÜTÜPHANELER ---
import socket   # Server ile ağ üzerinden konuşmak için
import json     # Veriyi JSON formatına çevirmek için

# --- 2. SERVER'IN ADRESİ ---
ip = "127.0.0.1"    # Server'ın IP adresi. 127.0.0.1 = "bu bilgisayarın kendisi"
port = 5050         # Server'daki porttan aynı olmalı

# --- 3. SERVER'A BAĞLANMA ---
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)  # Telefon hattını oluştur (TCP)
client.connect((ip, port))                                  # Server'ı ara ve bağlan

# --- 4. MENÜ ---
print("İşlem seçiniz:")
print("1 - Toplama")
print("2 - Çarpma")
print("3 - Çıkarma")

choice = input("Seçiminiz: ")   # Kullanıcının yazdığını al (her zaman metin olarak gelir)

# --- 5. SEÇİMİ İŞLEM ADINA ÇEVİRME ---
if choice == "1":
    func = "add"            # Server'ın anladığı isim: add
elif choice == "2":
    func = "multiply"
elif choice == "3":
    func = "subtract"
else:
    print("Geçersiz seçim!")
    client.close()          # Bağlantıyı kapat
    exit()                  # Programı bitir

# --- 6. SAYILARI ALMA ---
a = int(input("Birinci sayıyı giriniz: "))   # input metin verir, int() ile tam sayıya çeviriyoruz
b = int(input("İkinci sayıyı giriniz: "))

# --- 7. SİPARİŞİ HAZIRLAMA ---
request = {
    "func": func,   # Hangi işlem?
    "a": a,         # Birinci sayı
    "b": b          # İkinci sayı
}

# --- 8. SİPARİŞİ GÖNDERME ---
client.send(json.dumps(request).encode())   # Sözlük -> JSON metni -> bayt, sonra server'a yolla

# --- 9. CEVABI ALMA ---
data = client.recv(1024)                    # Server'dan gelen baytları al
response = json.loads(data.decode())        # Bayt -> metin -> Python sözlüğü

print("Sonuç:", response["result"])         # Sonucu ekrana yaz

# --- 10. BAĞLANTIYI KAPATMA ---
client.close()