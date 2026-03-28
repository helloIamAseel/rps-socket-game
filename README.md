#  Multiplayer Rock-Paper-Scissors (Python Sockets)

A terminal-based multiplayer Rock-Paper-Scissors game built using Python socket programming.
This project demonstrates real-time communication between two clients using a client-server architecture.

## 🚀 Features

- Two-player real-time gameplay
- Client-server architecture using TCP sockets
- Continuous game loop until a player exits
- Input validation for moves (rock, paper, scissors)
- Graceful game termination using a "close" command

## 🛠️ Technologies

- Python
- Socket Programming (TCP)
- Networking Concepts

## How It Works

1- The server waits for two players to connect.
2- Once connected, both players are notified that the game has started.
3- Each player sends their move to the server.

** The server:

1- Receives both moves
2- Determines the winner
3- Sends the result back to both players
4- The game continues until one player enters "close".

## How to Run

1. Start the Server
python server.py
2. Start Two Clients (in separate terminals)
python client.py
3. Play the Game

Enter one of the following:

rock

paper

scissors
Or type:

close → to exit the game


## Notes

This project was developed as part of a Distributed Programming course.

The focus is on networking and communication logic rather than graphical interface.

The server currently supports exactly two players.
