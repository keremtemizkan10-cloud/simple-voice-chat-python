import socket
import threading

HOST = '127.0.0.1'
PORT = 12000

clients = []

def broadcast(audio_data, sender_sock):
    for client in clients:
        if client != sender_sock:
            try:
                client.sendall(audio_data)
            except Exception:
                client.close()
                if client in clients:
                    clients.remove(client)

def handle_client(client_socket, address):
    print(f"[VOICE CONNECTION] {address} connected.")
    clients.append(client_socket)
    try:
        while True:
            audio_data = client_socket.recv(4096)
            if not audio_data:
                break
            broadcast(audio_data, client_socket)
    finally:
        print(f"[DISCONNECTED] {address} disconnected.")
        if client_socket in clients:
            clients.remove(client_socket)
        client_socket.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[VOICE SERVER] Listening for voice connections on {HOST}:{PORT}")
    try:
        while True:
            client_socket, address = server.accept()
            thread = threading.Thread(target=handle_client, args=(client_socket, address), daemon=True)
            thread.start()
    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Voice server is shutting down.")
    finally:
        server.close()

if __name__ == "__main__":
    start_server()