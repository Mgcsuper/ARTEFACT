from ArtefactServeur.bottle import *
import Moteur.bibMoteur as Engine
import json
import multiprocessing
import OpenCv_Camera.CameraFinal.main as cam


Moteur = Engine.MotorDriver()

mot_de_passe = "drivingd"

@get('/hello')
def hello():
    if request.cookies.get('mdp', 'UNDEFINED') != mot_de_passe:
        redirect('/login')
    return static_file("index.html", root='ArtefactServeur/')

@get('/favicon.ico')
def icone():
    return None

@get('/login')
def login():
    if request.cookies.get('mdp', 'UNDEFINED') == mot_de_passe:
        redirect('/hello')
    return static_file("page_login.html", root='ArtefactServeur/')

@post('/postlogin')
def login_post():
    try:
        playload = json.load(request.body)
        psw = playload["password"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
    
    if psw != mot_de_passe :
        print("Mauvais mot de passe.")
        return "Mauvais mot de passe"
    else:
        print("Log")
        response.set_cookie('mdp', mot_de_passe,  secure=False, samesite="Lax")
        return "Bon mot de passe"

@get('/data/<path:path>')
def envoyerFichierDonnee(path):
    return static_file(path, root="ArtefactServeur/data/")

# @get('/action')
# def action():
#     try:
#         action = request.query["action"]
#     except:
#         print("Serveur : Une requête non conforme a été envoyée au serveur.")
#         return
    
#     print("Action réalisée")

#     temps = 0
    
#     if action == "up" :
#         Moteur.Avancer(100, temps)
#     elif action == "down" :
#         Moteur.Reculer(100, temps)
#     elif action == "left" :
#         Moteur.Tourner(0, temps)
#     elif action == "right" :
#         Moteur.Tourner(1, temps)
#     if action == "stop" :
#         Moteur.Stop()
         
#     response.add_header("Access-Control-Allow-Origin", "*")
#     print("Requête  GET\taction="+action+"")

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

    if action == "auto" :
        Moteur.Stop()
        Moteur.Tourner(1, 3)
        Moteur.Stop()
        child = multiprocessing.Process(target=cam.lancer_mode_auto(), args=(), daemon=True)
        child.start()

    elif action == "notauto" :
        Moteur.Stop()
        Moteur.Tourner(1, 3)
        Moteur.Stop()
        cam.sortir_mode_auto()


         
    response.add_header("Access-Control-Allow-Origin", "*")
    print("Requête POST\taction="+action+"")

@error(404)
def error404(error):
    return "Unable to find the page. Try <a href='/login'>here</a>"


run(host='robotpi-18.enst.fr', port=8080, debug=True)