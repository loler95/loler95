import socket
import threading

clients = []

def broadcast(msg, sender=None):
    for client in clients:
        if client != sender:
            try: client.send(msg.encode())
            except: clients.remove(client)

def handle_client(client, addr):
    try:
        client.send("Добро пожаловать! Введите имя:".encode())
        name = client.recv(1024).decode().strip()
        broadcast(f"{name} присоединился!", client)
        
        while True:
            msg = client.recv(1024).decode()
            if not msg or msg.lower() == '/quit': break
            broadcast(f"{name}: {msg}", client)
    finally:
        clients.remove(client) if client in clients else None
        broadcast(f"{name} вышел", client)
        client.close()

def start_server(host='localhost', port=12345):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(5)
    print(f"Сервер запущен на {host}:{port}")
    
    while True:
        client, addr = sock.accept()
        clients.append(client)
        threading.Thread(target=handle_client, args=(client, addr), daemon=True).start()

if __name__ == "__main__":
    start_server()
