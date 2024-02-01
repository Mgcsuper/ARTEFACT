"""
Server for handling the reception of http messages
"""

from flask import Flask, request



def create_server(update, update_map):

    app = Flask(__name__)

    robotList_addr = ['137.194.173.16', '137.194.173.17', '137.194.173.18', '137.194.173.19', '137.194.173.20']

    @app.route('/endpoint', methods=['POST'])
    def receive_message():
        client_ip = request.remote_addr
        #print("received from", client_ip)
        if client_ip in robotList_addr:
            if not update(request.get_json()):
                return 'Bad request', 400
            return 'Message received',200
        else:
            return 'Unauthorized', 401
    
    @app.route("/mapendpoint")
    def receive_map():
        client_ip = request.remote_addr
        #print("received from", client_ip)
        if client_ip in robotList_addr:
            if not update_map(request.get_json()):
                return 'Bad request', 400
            return 'Message received', 200
        else:
            return 'Unauthorized', 401
    return app

def _start_server(update, update_map):
    app = create_server(update, update_map)
    app.run(host='0.0.0.0', port=8080)

#if __name__ == '__main__':
    #app.run(host='0.0.0.0', port=8080)
