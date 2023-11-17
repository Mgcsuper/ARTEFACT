from bottle import *


import sys
sys.path.append("../Moteur/")
from bibMoteur import *


Moteur = MotorDriver()


@get('/hello')
def hello():
    return static_file("index.html", root='')

@get('/favicon.ico')
def icone():
    return None

@get('/data/<path:path>')
def envoyerFichierDonnee(path):
    return static_file(path, root="data/")

@get('/action')
def action():
    try:
        action = request.query["action"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
    
    print("Action réalisée")
    
    if action == "up" :
        Moteur.Avancer(100, 0.1)
    elif action == "down" :
        Moteur.Reculer(100, 0.1)
    elif action == "left" :
        Moteur.Tourner(0, 0.1)
    elif action == "right" :
        Moteur.Tourner(1, 0.1)
    elif action == "stop" :
        Moteur.Stop()
         
    response.add_header("Access-Control-Allow-Origin", "*")
    print("Requête\taction="+action+"")
    with open("history.log", 'a') as f:
        f.write("Requête\taction="+action+"\n")

@error(404)
def error404(error):
    return "Unable to find the page. Try <a href='/hello'>here</a>"

run(host='robotpi-18.enst.fr', port=8080, debug=True)