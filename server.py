import socket

# Server setup
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_ip = "127.0.0.1"
port = 8000
server.bind((server_ip, port))
server.listen(2)  # Allow up to 2 players in queue
print(f"Waiting for two players on {server_ip}:{port}...")

# Accept two players connections
player1_socket, player1_address = server.accept()
print(f"Player 1 connected from {player1_address[0]}:{player1_address[1]}")

player2_socket, player2_address = server.accept()
print(f"Player 2 connected from {player2_address[0]}:{player2_address[1]}")


# Inform players the game is starting
player1_socket.send("Game started! You are Player 1.".encode("utf-8"))
player2_socket.send("Game started! You are Player 2.".encode("utf-8"))

# Game loop
while True:
    # Receive moves from both players
    move1 = player1_socket.recv(1024).decode("utf-8").strip().lower()
    move2 = player2_socket.recv(1024).decode("utf-8").strip().lower()

    print(f"Player 1 chose: {move1}")
    print(f"Player 2 chose: {move2}")

    # Check if either player wants to exit
    if move1 == "close" or move2 == "close":
        player1_socket.send("Game closed.".encode("utf-8"))
        player2_socket.send("Game closed.".encode("utf-8"))
        break  # Exit game loop

   # Determine winner
    valid_moves = {"rock", "paper", "scissors"}

    if move1 not in valid_moves or move2 not in valid_moves:
      result = "Invalid input! Please enter rock, paper, or scissors."
    elif move1 == move2:
      result = "It's a tie!"
    elif (move1 == "rock" and move2 == "scissors") or \
     (move1 == "paper" and move2 == "rock") or \
     (move1 == "scissors" and move2 == "paper"):
      result = "Player 1 wins!"
    else:
      result = "Player 2 wins!"

    # Send result back to both players
    player1_socket.send(result.encode("utf-8"))
    player2_socket.send(result.encode("utf-8"))

# Close connections
player1_socket.close()
player2_socket.close()
server.close()
print("Server shut down.")

