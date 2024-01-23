import json

from web.bottle import *
import modules.bibMoteur as Engine
import modules.modeAuto as auto


Moteur = Engine.MotorDriver()
a = auto.Automatique(Moteur)
mot_de_passe = "drivingd"
root_ = "../resources/ArtefactServeur"
port = 8080

def controle_moteurs(action):
    
    if action == "up" :
        Moteur.Avancer(50)
    elif action == "down" :
        Moteur.Reculer(50)
    elif action == "left" :
        Moteur.Tourner(1)
    elif action == "right" :
        Moteur.Tourner(0)
    if action == "stop" :
        Moteur.Stop()
    if action == "auto" :
        a.modeAuto()
        

    elif action == "notauto" :
        a.modeManuel()


@get('/hello')
def hello():
    
    if request.get_cookie('mdp', default='UNDEFINED', secret='zsefjok.K*k hy kfifitfitfif') != mot_de_passe:
        redirect('/login')
    
    return static_file("index.html", root=root_)

@get('/favicon.ico')
def icone():
    return None

@get('/login')
def login():
    try:
        if request.get_cookie('mdp', default='UNDEFINED', secret='zsefjok.K*k hy kfifitfitfif') == mot_de_passe:
            redirect('/hello')
    except CookieError as ce:
        return f'Erreur de cookie : {ce}'
    except HTTPError as he:
        return f'Erreur HTTP : {he}'
    except:
        return "erreur"
    return static_file("page_login.html", root=root_)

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
        response.set_cookie('mdp', mot_de_passe,  secure=False, samesite="Lax", secret='zsefjok.K*k hy kfifitfitfif')
        return "Bon mot de passe"

@get('/data/<path:path>')
def envoyerFichierDonnee(path):
    return static_file(path, root = root_ + "/data/")

@post('/action')
def action():
    
    try:
        playload = json.load(request.body)
        action = playload["action"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
    
    mdp_envoye = request.get_cookie('mdp', default='UNDEFINED', secret='zsefjok.K*k hy kfifitfitfif')
    
    if mdp_envoye != mot_de_passe :
        print("Mauvais mot de passe.", mdp_envoye)
        return

    print("Bon mot de passe", mdp_envoye)

    controle_moteurs(action)

         
    response.add_header("Access-Control-Allow-Origin", "*")
    print("Requête POST\taction="+action+"")


@error(404)
def error404(error):
    return "Unable to find the page. Try <a href='/login'>here</a>"


run(host='robotpi-18.enst.fr', port=port, debug=True)