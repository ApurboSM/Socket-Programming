import socket
import threading

PORT = 5173
DEVICE_NAME = socket.gethostname()
SERVER_IP = socket.gethostbyname(DEVICE_NAME)  # localhost
SOCKET_ADDR = (SERVER_IP, PORT)
EXCHANGE_FORMAT = "utf-8"
FIRST_CONTACT_DATA_LENGTH = 10

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(SOCKET_ADDR)
server.listen()
print(f"########## Server listening on {SERVER_IP}:{PORT} ##########")

def count_vowels(message):
    vowels = "aeiouAEIOU"
    count = 0
    for char in message:
        if char in vowels:
            count += 1
    return count

def thread_routine(conn, client_addr):
    print(f"########## Connected to client with address {client_addr} ##########")
    
    # Receive message from client
    len_encoded_msg = conn.recv(FIRST_CONTACT_DATA_LENGTH).decode()
    if len_encoded_msg:
        msg_from_client = conn.recv(int(len_encoded_msg)).decode()
        print(f"\n****** Message from client: {msg_from_client} ******")
        
        # Count vowels
        vowel_count = count_vowels(msg_from_client)
        print(f"****** Vowel count: {vowel_count} ******\n")
        
        # Determine response based on vowel count
        if vowel_count == 0:
            response = "Not enough vowels"
        elif vowel_count <= 2:
            response = "Enough vowels I guess"
        else:
            response = "Too many vowels"
        
        # Send response to client
        encoded_response = response.encode(EXCHANGE_FORMAT)
        len_encoded_response = len(encoded_response)
        str_for_client = str(len_encoded_response) + " " * (FIRST_CONTACT_DATA_LENGTH - len(str(len_encoded_response)))
        conn.send(str_for_client.encode(EXCHANGE_FORMAT))
        conn.send(encoded_response)
    
    conn.close()

while True:
    conn, client_addr = server.accept()
    # Create a new thread for each client
    thread = threading.Thread(target=thread_routine, args=(conn, client_addr))
    thread.start()
