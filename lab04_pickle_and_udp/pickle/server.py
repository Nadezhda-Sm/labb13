import socket
import pickle

sock = socket.socket()
sock.bind(('', 9090))
sock.listen(1)
print("Pickle server is listening on port 9090")

conn, addr = sock.accept()
print("Client connected from", addr)

data = conn.recv(4096)
print(f"Received {len(data)} bytes")

# Отправляем обратно те же данные
conn.send(data)

conn.close()
sock.close()
print("Pickle server finished")
