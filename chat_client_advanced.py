import socket
import threading
import sys

def receive_messages(sock, running):
    while running[0]:
        try:
            msg = sock.recv(1024).decode()
            if not msg: 
                print("\nСервер отключен"); break
            print(f"\r{msg}\n> ", end='')
        except: 
            print("\nОшибка соединения"); break

def start_client(host='localhost', port=12345):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((host, port))
    print(sock.recv(1024).decode())
    
    name = input().strip()
    sock.send(name.encode())
    
    running = [True]
    threading.Thread(target=receive_messages, args=(sock, running), daemon=True).start()
    
    print("\nКоманды:\n/quit - выход\n" + "-"*30)
    
    try:
        while running[0]:
            msg = input("> ")
            if msg.lower() == '/quit': 
                sock.send('/quit'.encode()); break
            sock.send(msg.encode())
    except (KeyboardInterrupt, EOFError):
        sock.send('/quit'.encode())
    finally:
        running[0] = False
        sock.close()
        sys.exit()

if __name__ == "__main__":
    start_client()
