import socket
import pickle

# Создаем словарь для отправки
my_dict = {"name": "alice", "n": 42, "city": "Moscow", "scores": [10, 9, 8]}
print(f"Original object: {my_dict}")

# Сериализуем в байты
data_bytes = pickle.dumps(my_dict)
print(f"Serialized {len(data_bytes)} bytes")

# Отправляем
sock = socket.socket()
sock.connect(('localhost', 9090))
sock.send(data_bytes)

# Получаем ответ
response = sock.recv(4096)
received_obj = pickle.loads(response)
print(f"Echo received: {received_obj}")

sock.close()
