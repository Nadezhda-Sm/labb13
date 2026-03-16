import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

message = b"hello udp"
print(f"Sending: {message.decode()}")

sock.sendto(message, ('localhost', 9091))

data, server = sock.recvfrom(1024)
print(f"Echo from {server}: {data.decode()}")

sock.close()
