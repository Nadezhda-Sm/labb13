import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(('', 9091))
print("UDP server is listening on port 9091")

while True:
    try:
        data, addr = sock.recvfrom(1024)
        print(f"Received from {addr}: {data.decode()}")
        sock.sendto(data, addr)
        print(f"Echoed back to {addr}")
    except KeyboardInterrupt:
        print("\nUDP server stopping")
        break

sock.close()
