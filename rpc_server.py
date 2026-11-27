import socket 
import json 

def add(a , b ):
    return a+b

def multiplay(a,b):
    return a * b

def substract(a,b):
    return a - b

ip = "0.0.0.0"
port = 5050

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((ip, port))

server.listen(1)

print("Client bekleniyor..")

# --- 5. SONSUZ DÖNGÜ (mutfak kapanmaz, sürekli müşteri bekler) ---
while True:

    # Biri bağlanana kadar program BURADA BEKLER.
    # conn = o client ile konuşma hattı, addr = client'ın adresi (IP, port)
    conn, addr = server.accept()
    print("Bağlanan client:", addr)

    # --- 6. SİPARİŞİ OKUMA ---
    data = conn.recv(1024)              # Client'tan gelen ham baytları al (en fazla 1024 bayt)
    request = json.loads(data.decode()) # Baytları metne, metni de Python sözlüğüne çevir
                                        # Örnek: {"func": "add", "a": 5, "b": 3}

    # --- 7. HANGİ İŞLEM İSTENMİŞ? ---
    if request["func"] == "add":
        # Sözlükten a ve b'yi alıp add fonksiyonuna veriyoruz
        result = add(request["a"], request["b"])

    elif request["func"] == "multiply":
        result = multiply(request["a"], request["b"])

    elif request["func"] == "subtract":
        result = subtract(request["a"], request["b"])

    else:
        # Bilinmeyen bir işlem istenirse hata mesajı döneriz
        result = "Geçersiz işlem"

    # --- 8. CEVABI GÖNDERME ---
    response = json.dumps({"result": result})   # Sonucu JSON metnine çevir: {"result": 8}
    conn.send(response.encode())                # Metni baytlara çevirip client'a gönder

    conn.close()    # Bu client ile hattı kapat; döngü başa döner, yeni müşteri beklenir