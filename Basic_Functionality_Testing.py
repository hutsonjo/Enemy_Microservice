import zmq

# Establish socket and timeout settings
context = zmq.Context()
print("Connecting to server")
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:5558")
socket.setsockopt(zmq.RCVTIMEO, 1000)
socket.setsockopt(zmq.SNDTIMEO, 1000)

# Requesting a npc from the fields biome
request = {
   "service_key": "rpg",
   "data": {
      "biome": "fields"}
}
print(f"Sending request: {request}")
socket.send_json(request)

# Receive npc in response and print
npc = socket.recv_json()
print(f"Received response: {npc}")
