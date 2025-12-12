import socket

PORT = 5173
DEVICE_NAME = socket.gethostname()
SERVER_IP = socket.gethostbyname(DEVICE_NAME)  # localhost
SOCKET_ADDR = (SERVER_IP, PORT)
EXCHANGE_FORMAT = "utf-8"
FIRST_CONTACT_DATA_LENGTH = 10

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(SOCKET_ADDR)

# Get hours worked from user
hours_worked = input("Enter the number of hours worked: ")

# Send hours to server
encoded_msg = hours_worked.encode(EXCHANGE_FORMAT)
len_encoded_msg = len(encoded_msg)
str_for_server = str(len_encoded_msg) + " " * (FIRST_CONTACT_DATA_LENGTH - len(str(len_encoded_msg)))
client.send(str_for_server.encode(EXCHANGE_FORMAT))
client.send(encoded_msg)

print(f"\nSent to server: {hours_worked} hours")

# Receive salary from server
len_response = client.recv(FIRST_CONTACT_DATA_LENGTH).decode()
if len_response:
    salary = client.recv(int(len_response)).decode()
    print(f"\nCalculated salary: {salary}\n")

client.close()
