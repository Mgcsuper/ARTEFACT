from ArtefactServeur.bottle import *
#from Moteur.bibMoteur import *
import json


#Moteur = MotorDriver()
mot_de_passe = "drivingd"

@get('/hello')
def hello():
    return static_file("index.html", root='ArtefactServeur/')

@get('/favicon.ico')
def icone():
    return None

@get('/login')
def login():
    return static_file("page_login.html", root='ArtefactServeur/')

@post('/login')
def login_post():
    try:
        playload = json.load(request.body)
        psw = playload["password"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
    
    if psw != mot_de_passe :
        print("Mauvais mot de passe.")
        return

@get('/data/<path:path>')
def envoyerFichierDonnee(path):
    return static_file(path, root="ArtefactServeur/data/")

@get('/action')
def action():
    try:
        action = request.query["action"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
    
    print("Action réalisée")

    temps = 0
    
    # # if action == "up" :
    # #     Moteur.Avancer(100, temps)
    # # elif action == "down" :
    # #     Moteur.Reculer(100, temps)
    # # elif action == "left" :
    # #     Moteur.Tourner(0, temps)
    # # elif action == "right" :
    # #     Moteur.Tourner(1, temps)
    # # if action == "stop" :
    # #     Moteur.Stop()
         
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
    
    # if action == "up" :
    #     Moteur.Avancer(100, temps)
    # elif action == "down" :
    #     Moteur.Reculer(100, temps)
    # elif action == "left" :
    #     Moteur.Tourner(0, temps)
    # elif action == "right" :
    #     Moteur.Tourner(1, temps)
    # if action == "stop" :
    #     Moteur.Stop()
         
    response.add_header("Access-Control-Allow-Origin", "*")
    print("Requête POST\taction="+action+"")

@error(404)
def error404(error):
    return "Unable to find the page. Try <a href='/hello'>here</a>"

run(host='localhost', port=8080, debug=True)