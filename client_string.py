import socket
#String client version
# 1. Opret forbindelse til serveren
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 12345))

# 2. Send kommando (f.eks. "Add", "Subtract", "Random")
client.send(b"Add")

# 3. Modtag besked fra serveren (f.eks. "Input numbers")
print(client.recv(1024).decode())

# 4. Send to tal som én string, adskilt af mellemrum
client.send(b"3 8")

# 5. Modtag og udskriv resultat
print("Resultat:", client.recv(1024).decode())

# 6. Luk forbindelsen
client.close()
