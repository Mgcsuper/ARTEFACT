import json

def encoder_message(num_rasp, balise_actu, balise_suiv, etat, date, distance):
    date = int(date * 10)
    data = {"date":date, "id":num_rasp, "current":balise_actu,"next":balise_suiv,"state":etat, "distance":distance}
    return data

def recevoir_message(data):
    return (int(data["id"]), int(data["current"]), int(data["next"]), int(data["state"]), int(data["date"]), int(data["distance"]))

def encoder_dico(dico):
    string = json.dumps(dico)
    return string.encode()

def decoder_dico(bdico):
    sdico = bdico.decode()
    return json.loads(sdico)
