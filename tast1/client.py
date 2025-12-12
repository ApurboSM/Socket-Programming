import socket

PORT = 5173
DEVICE_NAME = socket.gethostname()
SERVER_IP = socket.gethostbyname(DEVICE_NAME)  # localhost
SOCKET_ADDR = (SERVER_IP, PORT)
EXCHANGE_FORMAT = "utf-8"
FIRST_CONTACT_DATA_LENGTH = 10

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(SOCKET_ADDR)

# Get client's IP and device name
client_ip = client.getsockname()[0]
client_device_name = DEVICE_NAME

# Prepare the message with client information
message = f"Client Device Name: {client_device_name}\nClient IP Address: {client_ip}"

# Send the message to server
encoded_msg = message.encode(EXCHANGE_FORMAT)
len_encoded_msg = len(encoded_msg)
str_for_server = str(len_encoded_msg) + " " * (FIRST_CONTACT_DATA_LENGTH - len(str(len_encoded_msg)))
client.send(str_for_server.encode(EXCHANGE_FORMAT))
client.send(encoded_msg)

print(f"Sent information to server:")
print(f"  Device Name: {client_device_name}")
print(f"  IP Address: {client_ip}")

client.close()
