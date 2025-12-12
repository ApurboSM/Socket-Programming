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
print(f"########## Salary Calculator Server listening on {SERVER_IP}:{PORT} ##########\n")

def calculate_salary(hours):
    if hours <= 40:
        salary = hours * 200
    else:
        salary = 8000 + (hours - 40) * 300
    return salary

def thread_routine(conn, client_addr):
    print(f"########## Connected to client {client_addr} ##########")
    
    # Receive hours worked from client
    len_encoded_msg = conn.recv(FIRST_CONTACT_DATA_LENGTH).decode()
    if len_encoded_msg:
        hours_str = conn.recv(int(len_encoded_msg)).decode()
        
        try:
            hours = float(hours_str)
            print(f"Hours worked received: {hours}")
            
            # Calculate salary
            salary = calculate_salary(hours)
            print(f"Calculated salary: Tk {salary}")
            
            response = f"Tk {salary}"
            
        except ValueError:
            response = "Invalid input. Please provide a valid number of hours."
            print(f"Invalid input received: {hours_str}")
        
        # Send response to client
        encoded_response = response.encode(EXCHANGE_FORMAT)
        len_encoded_response = len(encoded_response)
        str_for_client = str(len_encoded_response) + " " * (FIRST_CONTACT_DATA_LENGTH - len(str(len_encoded_response)))
        conn.send(str_for_client.encode(EXCHANGE_FORMAT))
        conn.send(encoded_response)
        
        print(f"Response sent to client: {response}\n")
    
    conn.close()

while True:
    conn, client_addr = server.accept()
    # Create a new thread for each client
    thread = threading.Thread(target=thread_routine, args=(conn, client_addr))
    thread.start()
