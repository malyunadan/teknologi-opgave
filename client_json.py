import socket
import json
#JSON client version
# 1. Opret forbindelse til serveren
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 12346))

# 2. Lav en JSON-pakke med metode og tal
request = {
    "method": "Add",     # Du kan også bruge "Subtract" eller "Random"
    "Tal1": 3,
    "Tal2": 8
}

# 3. Send JSON-pakken til serveren
json_data = json.dumps(request)
client.send(json_data.encode())

# 4. Modtag svar fra serveren
response_data = client.recv(1024).decode()
response = json.loads(response_data)

# 5. Udskriv resultatet
print("Resultat:", response["result"])



