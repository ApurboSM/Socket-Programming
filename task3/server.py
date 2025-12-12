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
print(f"########## Multi-threaded Server listening on {SERVER_IP}:{PORT} ##########")
print(f"########## Server can handle multiple clients simultaneously ##########\n")

def count_vowels(message):
    vowels = "aeiouAEIOU"
    count = 0
    for char in message:
        if char in vowels:
            count += 1
    return count

def thread_routine(conn, client_addr):
    thread_id = threading.get_ident()
    print(f"[Thread {thread_id}] Connected to client {client_addr}")
    
    # Receive message from client
    len_encoded_msg = conn.recv(FIRST_CONTACT_DATA_LENGTH).decode()
    if len_encoded_msg:
        msg_from_client = conn.recv(int(len_encoded_msg)).decode()
        print(f"[Thread {thread_id}] Message from {client_addr}: {msg_from_client}")
        
        # Count vowels
        vowel_count = count_vowels(msg_from_client)
        print(f"[Thread {thread_id}] Vowel count: {vowel_count}")
        
        # Determine response based on vowel count
        if vowel_count == 0:
            response = "Not enough vowels"
        elif vowel_count <= 2:
            response = "Enough vowels I guess"
        else:
            response = "Too many vowels"
        
        print(f"[Thread {thread_id}] Sending response to {client_addr}: {response}\n")
        
        # Send response to client
        encoded_response = response.encode(EXCHANGE_FORMAT)
        len_encoded_response = len(encoded_response)
        str_for_client = str(len_encoded_response) + " " * (FIRST_CONTACT_DATA_LENGTH - len(str(len_encoded_response)))
        conn.send(str_for_client.encode(EXCHANGE_FORMAT))
        conn.send(encoded_response)
    
    conn.close()
    print(f"[Thread {thread_id}] Connection closed with {client_addr}\n")

while True:
    conn, client_addr = server.accept()
    # Create a new thread for each client - allows multiple simultaneous connections
    thread = threading.Thread(target=thread_routine, args=(conn, client_addr))
    thread.start()
    print(f"########## Active threads: {threading.active_count() - 1} ##########\n")
