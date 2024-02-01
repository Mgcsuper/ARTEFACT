from http.server import BaseHTTPRequestHandler, HTTPServer
import time
import urllib.request
import threading
import time

import cv2
import time

from modules.bibMoteur import MotorDriver
from modules.Traitement_image import *
from modules.lib import getDistance, avancer_au_milieu, run_to_balise


#Ajouter les imports necessaires

class Client:

    def __init__(self, server, robot):
        if server.endswith('/'):
            server = server[:-1]
        self.server = server
        self.robot = robot

    def _req(self, command):
        with urllib.request.urlopen(f"{self.server}/{command}/{self.robot}") as req:
            return f"{req.status} {req.reason}"

    def start(self):
        """Return True if this is my turn to start"""
        return self._req("START") == "204 OK"

    def ended(self):
        """Indicate that I have ended my turn. Return an exception
        if this was not my turn."""
        return self._req("ENDED")

    def ping(self):
        """Ping (not very useful, use start() instead)"""
        return self._req("PING")

alive = {}
start = 0

class HTTPRequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        global start
        req = self.path[1:].split('/')
        robot = int(req[1])
        alive[robot] = time.time()
        if robot < 0 or robot > 4:
            self.send_response(303, "Permission denied: bad robot number")
        if req[0] == "PING":
            self.send_response(204, "Ok")
        elif req[0] == "ENDED" and robot == start:
            if start < 4:
                start = robot + 1
                self.send_response(204, f"Next robot {start}")
            else:
                self.send_response(204, "No robot to start")
        elif req[0] == "ENDED":
            self.send_response(301, "This is not your turn")
        elif req[0] == "START":
            self.send_response(204, "OK" if robot == start else "NOT OK")
        elif req[0] == "RESET":
            start = robot
            self.send_response(204, f"Next robot {robot}")
        else:
            self.send_response(404, "Command not found")
        self.end_headers()
        
if __name__ == '__main__':
    import sys

    my_id = 0 #/!\ ici chaque équipe doit mettre son numero de robot !!! (C:0, A:1, B:2, E:3, D:4)

    try:
        #Update the server in another thread
        if my_id == 2:
            server = HTTPServer(('', 8080), HTTPRequestHandler)
            threading.Thread(target=server.serve_forever).start()
            print('Server started.')
            print('Server ip:', urllib.request.urlopen('https://ident.me').read().decode('utf8'))   
    except KeyboardInterrupt:
        pass


    myself = Client("http://137.194.173.20:8080/", my_id)

    print('Waiting for my turn to start')

    # Wait for my turn to start
    while not myself.start(): #Only for the 2nd robot (Equipe B)
        print('Not my turn yet')
        # Not my turn yet, ask half a second before asking again
        time.sleep(0.5)
        
    print('This is my turn. Starting in 4 seconds.')
    time.sleep(4)

        # I can start now.
        
    cap = cv2.VideoCapture(0)
    M = MotorDriver()
    Liste_Balise = [4,6,2]

    rayon = 230     # rayon du cercle en cm


    tmp = time.time()
    while time.time() - tmp < 3 :
        M.run(50, 1.5)
    M.Stop()


    time.sleep(0.1)


    run_to_balise(cap, 10, rayon)
    time.sleep(0.2)
    print("Ok")

    for i in range(len(Liste_Balise)):
        run_to_balise(cap, Liste_Balise[i], 25)
        print("end", i)
        time.sleep(0.2)


        tmp = time.time()
        while time.time() - tmp < 3 :
            M.run(-50, -1.2)
        M.Stop()

        time.sleep(0.2)
    
    run_to_balise(cap, 9, 25)
    print("end", 9)
    time.sleep(0.2)



    print('\n\nParcours fini.')

    # Indicate that I have ended my turn
    myself.ended()

    #Server is not shut down, but it is not useful anymore