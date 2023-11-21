from bottle import *
import json


import sys
sys.path.append("../Moteur/")
from bibMoteur import *


Moteur = MotorDriver()

mot_de_passe = "drivingd"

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

    temps = 0
    
    if action == "up" :
        Moteur.Avancer(100, temps)
    elif action == "down" :
        Moteur.Reculer(100, temps)
    elif action == "left" :
        Moteur.Tourner(0, temps)
    elif action == "right" :
        Moteur.Tourner(1, temps)
    if action == "stop" :
        Moteur.Stop()
         
    response.add_header("Access-Control-Allow-Origin", "*")
    print("Requête  GET\taction="+action+"")

@post('/action')
def action():
    try:
        playload = json.load(request.body)
        action = playload["action"]
        psw = playload["password"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
    
    if psw != mot_de_passe :
        print("Mauvais mot de passe.")
        return

    temps = 0
    
    if action == "up" :
        Moteur.Avancer(100, temps)
    elif action == "down" :
        Moteur.Reculer(100, temps)
    elif action == "left" :
        Moteur.Tourner(0, temps)
    elif action == "right" :
        Moteur.Tourner(1, temps)
    if action == "stop" :
        Moteur.Stop()
         
    response.add_header("Access-Control-Allow-Origin", "*")
    print("Requête POST\taction="+action+"")

@error(404)
def error404(error):
    return "Unable to find the page. Try <a href='/hello'>here</a>"

run(host='localhost', port=8080, debug=True)