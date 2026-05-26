Simple Voice Chat in Python

A basic real-time voice chat application built with Python using sockets, threading, and PyAudio.

Features
Real-time voice communication
Multi-client support
TCP socket networking
Audio streaming using PyAudio
Lightweight and simple architecture
Technologies Used
Python
socket
threading
PyAudio
How It Works

The server listens for incoming client connections and broadcasts received audio packets to all connected users.

Each client:

captures microphone audio
sends audio to the server
receives audio from other connected clients
plays received audio through speakers/headphones
Installation

Install dependencies:

pip install -r requirements.txt

Running the Server:
python server.py 

Running the Client:
python client.py 

Notes: Multiple clients are required for full voice chat testing. Headphones are recommended to avoid audio feedback. For LAN usage, replace 127.0.0.1 with the server machine's local IP address.

Project Topic

Simple Voice Chat in Python

Developed for Computer Networks coursework.
