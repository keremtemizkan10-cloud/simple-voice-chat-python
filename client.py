import socket
import threading
import pyaudio

HOST = '127.0.0.1'
PORT = 12000
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 16000

def audio_send(sock, stream):
    try:
        while True:
            data = stream.read(CHUNK, exception_on_overflow=False)
            sock.sendall(data)
    except Exception:
        pass

def audio_receive(sock, stream):
    def recvall(sock, n):
        data = b''
        while len(data) < n:
            packet = sock.recv(n - len(data))
            if not packet:
                return None
            data += packet
        return data
    try:
        while True:
            data = recvall(sock, CHUNK * 2)  # 2 bytes per sample (int16)
            if not data:
                break
            stream.write(data)
    except Exception:
        pass

if __name__ == "__main__":
    pa = pyaudio.PyAudio()
    out_stream = pa.open(format=FORMAT, channels=CHANNELS, rate=RATE,
                        output=True, frames_per_buffer=CHUNK)
    in_stream = pa.open(format=FORMAT, channels=CHANNELS, rate=RATE,
                        input=True, frames_per_buffer=CHUNK)

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect((HOST, PORT))

    sender = threading.Thread(target=audio_send, args=(sock, in_stream), daemon=True)
    receiver = threading.Thread(target=audio_receive, args=(sock, out_stream), daemon=True)
    sender.start()
    receiver.start()

    print("Voice chat client running. Press Ctrl+C to exit.")
    try:
        while True:
            pass
    except KeyboardInterrupt:
        pass

    sock.close()
    in_stream.stop_stream()
    in_stream.close()
    out_stream.stop_stream()
    out_stream.close()
    pa.terminate()