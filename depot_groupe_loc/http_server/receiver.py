import socket
import struct

def create_receiver_socket():
    multicast_group = '238.255.255.255'
    server_address = ('', 5000)
    # A custom ip adress for each robot will be needed (normally)

    # Create the socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # Bind to the server address
    sock.bind(server_address)

    # Tell the operating system to add the socket to the multicast group
    # on all interfaces.
    group = socket.inet_aton(multicast_group)
    mreq = struct.pack('4sL', group, socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)
    
    return sock, multicast_group

def close_receiver_socket(recsock):
    print('Closing socket')
    recsock.close()

# Receive/respond loop
def receive_message(recsock):
    print('\nWaiting to receive message')
    data, address = recsock.recvfrom(1024)
    
    print('Received %s bytes from %s' % (len(data), address))
    print(data)
    return data

