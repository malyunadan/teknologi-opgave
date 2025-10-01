import socket 
import threading
import random 

#String server version
# Funktion der håndterer én klient ad gangen
def handle_client(client_socket):
    try:
        # Step 1: Modtag kommando
        command = client_socket.recv(1024).decode().strip()
        print(f"[RECEIVED COMMAND] {command}")

        # Step 2: Send "Input numbers"
        client_socket.send("Input numbers".encode())
        

        # Step 3: Modtag to tal
        numbers = client_socket.recv(1024).decode().strip()
        talstringarray = (numbers.split(" "))
        tal1 = int(talstringarray[0])
        tal2 = int(talstringarray[1])
      

        # Step 4: Beregn resultat
        if command == "Add":
            result = tal1 + tal2
        
        elif command == "Subtract":
            result = tal1 - tal2
        elif command == "Random":
            result = random.randint(tal1, tal2)
        else:
            result = "Unknown command"
        print(f"[RESULT] {result}")

        # Step 5: Send resultat
        client_socket.send(str(result).encode())
    finally:
        client_socket.close()

#Funktion der starter serveren og accepterer klienter
def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("localhost", 12345))
    server.listen()
    print("[SERVER] listening on port 12345")
        

    
    while True:
        client_socket, addr = server.accept()
        print(f"[CONNECTED] {addr} connected.")
        # Start en ny tråd for hver klient
        client_handler = threading.Thread(target=handle_client, args=(client_socket,))
        client_handler.start()
        print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")

# Start serveren
start_server()