from bottle import *
from hashlib import sha256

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
        prenom = request.query["user"]
        psw    = request.query["password"]
        ll = request.query["llevel"]
        rl = request.query["rlevel"]
    except:
        print("Serveur : Une requête non conforme a été envoyée au serveur.")
        return
        
    
    
    if psw == "jmdm":
        print("Serveur : Bonjour, {} !".format(prenom))
        with open("history.log", 'a') as f:
            f.write("Requête\tuser="+prenom+"\taction=("+ll+","+rl+")\n")

        
    else:
        print("Serveur : Mot de passe incorrect")

@error(404)
def error404(error):
    return "Unable to find the page. Try <a href='/hello'>here</a>"

run(host='localhost', port=8080, debug=True)