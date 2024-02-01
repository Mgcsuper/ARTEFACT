import socket
import struct

def create_sender_socket():
    multicast_group = ("238.255.255.255", 5000)

    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    # The socket binding here is done automatically

    # Time after which socket will close if no packets are received
    sock.settimeout(10)

    # Setting TTL (Time-to-Live) number of times a packet can be forwarded between subnetworks (1 means we are restricted to 1 subnet)
    ttl = struct.pack('b', 1)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

    return sock, multicast_group

def close_sender_socket(sendsock):
    print('Closing socket')
    sendsock.close()

def send_message(msg, sendsock, multgrp):
# Returns True if message was successfully sent
    sent = 0
    try:
        # Send data to the multicast group
        print('Sending "%s"' % msg)
        sent = sendsock.sendto(msg, multgrp)
    except:
        print("Failed to send message")
    return (sent > 0)
