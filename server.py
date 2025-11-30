import zmq
import random
from rpg_enemies import *

context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5558")


while True:
    biome = socket.recv_string()
    possibilities = [enemy for enemy in enemies if enemy['biome'] == biome]
    enemy = random.choice(possibilities)
    socket.send_json(enemy)