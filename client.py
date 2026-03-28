import socket

# Create a client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Server details
server_ip = "127.0.0.1"  
server_port = 8000  

# Connect to the server
client.connect((server_ip, server_port))

# Receive game start message from server
start_message = client.recv(1024).decode("utf-8")
print(start_message)

while True:
    # Get player's move
    move = input("Enter your move (rock/paper/scissors) or 'close' to exit: ").strip().lower()
    
    # Send move to the server
    client.send(move.encode("utf-8"))

    # Receive result from the server
    result = client.recv(1024).decode("utf-8")
    print(f"Result: {result}")

    # If the server says the game is closed, break the loop
    if result.lower() == "game closed.":
        break

# Close the client socket
client.close()
print("Connection to server closed.")


