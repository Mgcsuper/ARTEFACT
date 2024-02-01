#! /usr/bin/env python
#
# Usage: server.py port
#
# For example: python3 server.py 8000

from http.server import BaseHTTPRequestHandler, HTTPServer
import time
import urllib.request
import threading
import time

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
            for i in range(1, 5):
                r = (robot + i) % 5
                if r in alive and time.time() - alive[r] < 10:
                    start = r
                    self.send_response(204, f"Next robot {r}")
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
    my_id = 0 #ROBOT ID
    try:
        #Update the server in another thread
        if my_id == 4:
            server = HTTPServer(('', 8000), HTTPRequestHandler)
            threading.Thread(target=server.serve_forever).start()
    except KeyboardInterrupt:
        pass

    myself = Client("http://137.194.173.20:8000/", my_id)  # I am robot 3

    # Wait for my turn to start
    while not myself.start():
        # Not my turn yet, ask half a second before asking again
        time.sleep(0.5)
        
    print('This is the race')
    time.sleep(4)
    print('\n\nParcours fini.')

    # Indicate that I have ended my turn
    myself.ended()


