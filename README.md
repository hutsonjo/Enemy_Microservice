# NPC Microservice

A Python-based microservice capable of receiving requests for an "NPC" object of a specific category.

### How It Works

server.py runs as a server using a ZeroMQ REP socket.

   * It listens for incoming requests via a TCP server connection.
   * It sends back a random NPC dict depending on the `biome` indicated in the request.
   * Requests musts be made in valid JSON format.

### Service keys

`rpg`: Will search for npc dicts in rpg_npcs.py

### Request formats
To use the NPC Microservice, a client must send a JSON-formatted request which includes the following:

1. `service_key` (string) - identifies which service to use.
2. `data` (dict) - Contains the parameters for npc retrieval
   * `biome` (string) - Will be used to filter the list of npc dicts from which to randomly pull.

### Making a Request

1. Establish a ZeroMQ context object
2. Create a socket w/ the context & establish connection on the host and port with 'socket = context.socket(zmq.REQ)'
   * connection is currently set to target "tcp://localhost:5558"
3. Create a valid JSON in the format listed in the section above.
4. Send the JSON via 'socket.send_json()'

#### Example Request
```python
import zmq

context = zmq.Context()

print("Connecting to server")
socket = context.socket(zmq.REQ)
socket.connect("tcp://localhost:55555")

request = {
   "service_key": "rpg",
   "data": {
      "biome": "fields"}
}
socket.send_json(request)
```
### Receiving a Response

After having sent the data, assign a variable equal to 'socket.recv()'

### Response Format

```python
response = {
   'name': 'Goblin',
   'health': 10,
   'attack': 3,
   'defense': 5,
   'biome': 'fields'
}
```

#### Example of Receiving
```python
response = socket.recv_json()
```

## Tech Stack

Python 3.13

ZeroMQ (pyzmq) — Microservice communication

JSON — Data serialization for requests and responses

### Author

Joshua Hutson

#### Author Note

Currently, there is only one viable service key. Service key format was implemented to allow for modularity and future
improvements/additions.