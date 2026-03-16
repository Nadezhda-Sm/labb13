import socket
import json

class Bank:
    def __init__(self):
        self.balance = 0
    
    def process_request(self, request_str):
        try:
            request = json.loads(request_str)
            action = request.get("action", "").lower()
            
            if action == "balance":
                return {"ok": True, "balance": self.balance}
            
            elif action == "deposit":
                amount = request.get("amount", 0)
                if amount <= 0:
                    return {"ok": False, "error": "Amount must be positive"}
                self.balance += amount
                return {"ok": True, "balance": self.balance}
            
            elif action == "withdraw":
                amount = request.get("amount", 0)
                if amount <= 0:
                    return {"ok": False, "error": "Amount must be positive"}
                if amount > self.balance:
                    return {"ok": False, "error": "Insufficient funds"}
                self.balance -= amount
                return {"ok": True, "balance": self.balance}
            
            else:
                return {"ok": False, "error": f"Unknown action: {action}"}
        
        except json.JSONDecodeError:
            return {"ok": False, "error": "Invalid JSON"}
        except Exception as e:
            return {"ok": False, "error": str(e)}

sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(('', 9092))
sock.listen(5)
print("Bank server listening on port 9092")

bank = Bank()

while True:
    try:
        conn, addr = sock.accept()
        print(f"Client connected from {addr}")
        
        data = conn.recv(1024).decode()
        print(f"Received: {data}")
        
        response = bank.process_request(data)
        response_str = json.dumps(response)
        
        conn.send(response_str.encode())
        print(f"Sent: {response_str}")
        
        conn.close()
        print(f"Client disconnected")
        
    except KeyboardInterrupt:
        print("\nServer stopping...")
        break
    except Exception as e:
        print(f"Error: {e}")

sock.close()
