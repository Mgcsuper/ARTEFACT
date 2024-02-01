"""
Simple example of usage of the module request to send a message
"""

import requests

def _sendEveryone(data : dict, senderNum):
    """Envoie un message à tous les autres robots."""
    robotList = ['137.194.173.16', '137.194.173.17', '137.194.173.18', '137.194.173.19', '137.194.173.20']
    #Remove the sender from the list
    robotList.remove(robotList[senderNum - 1])
    print("send to everyone")

    # Send a POST request to the server with the appropriate JSON message
    response = []
    for robot in robotList:
        try:
            response.append(requests.post(f'http://{robot}:8080/endpoint', json=data).status_code)
        except:
            pass
        #   print(f'Failed to reach robot {robot[-2:]}')

    # Check the response status code
    for i in range(len(response)):
        if response[i] != 200:
            #print(f'Failed to reach robot {robotList[i][-2:]}')

def _sendEveryoneMap(data : dict, senderNum):
    """Envoie la carte à tous les autres robots et retourne un bool qui dit si tout le monde l'a reçu."""
    robotList = ['137.194.173.16', '137.194.173.17', '137.194.173.18', '137.194.173.19', '137.194.173.20']
    # Remove the sender from the list
    robotList.remove(robotList[senderNum - 1])
    print("send to everyone")

    # Send a POST request to the server with the appropriate JSON message
    response = []
    for robot in robotList:
        try:
            response.append(requests.post(f'http://{robot}:8080/mapendpoint', json=data).status_code)
        except:
            print(f'Failed to reach robot {robot[-2:]}')

    all_received = True
    # Check the response status code
    for i in range(len(response)):
        if response[i] != 200:
            all_received = False
            print(f'Failed to reach robot {robotList[i][-2:]}')
    return all_received
    

# if __name__ == '__main__':
    # message = 'Salut a tous!'
    # messagebis = '2eme Message !'

    # sendEveryone({'message1': message, "message2":messagebis, "sender":20}, 20)
