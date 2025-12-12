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

def thread_routine(conn, client_addr):
    # Receive client information
    len_encoded_msg = conn.recv(FIRST_CONTACT_DATA_LENGTH).decode()
    if len_encoded_msg:
        client_info = conn.recv(int(len_encoded_msg)).decode()
        print(f"\n########## New Client Connected ##########")
        print(client_info)
        print("##########################################\n")
    
    conn.close()

while True:
    conn, client_addr = server.accept()
    # Create a new thread for each client
    thread = threading.Thread(target=thread_routine, args=(conn, client_addr))
    thread.start()
