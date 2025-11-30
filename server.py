import zmq
import random
from rpg_npcs import *

# Initialize context and socket
context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5558")


while True:
    # Receive and extract service key from requesting client
    request = socket.recv_json()
    print(f"Received request: {request}")
    service_key = request.get("service_key")
    data = request.get("data", {})
    response = {}

    # Error handling for missing service key
    if not service_key:
        response = {"error": "Missing service_key"}

    # RPG NPC service routing, grabs random enemy from requested biome
    elif service_key == 'rpg':
        biome = data['biome']
        possibilities = [enemy for enemy in rpg_enemies if enemy['biome'] == biome]
        enemy = random.choice(possibilities)
        response = enemy

    print(f"Sending response: {response}")
    socket.send_json(response)
