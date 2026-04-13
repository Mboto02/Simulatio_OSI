# Simulation complète du modèle OSI

import time

def afficher_etape(nom, role, avant, apres):
    print(f"\n=== Couche {nom} ===")
    print(f"Rôle : {role}")
    print(f"Avant : {avant}")
    print(f"Après : {apres}")
    print("-" * 50)
    time.sleep(1)


# ENCAPSULATION
def encapsulation(data):
    print("\n******** ENCAPSULATION (ENVOI) ********\n")

    # 7 Application
    avant = data
    data = f"[APP]{data}"
    afficher_etape("Application", "Fournit les données à envoyer", avant, data)

    # 6 Présentation
    avant = data
    data = f"[PRES]{data}"
    afficher_etape("Présentation", "Encode/compresse les données", avant, data)

    # 5 Session
    avant = data
    data = f"[SESS]{data}"
    afficher_etape("Session", "Gère la communication entre machines", avant, data)

    # 4 Transport
    avant = data
    data = f"[TRANS:PORT=8080]{data}"
    afficher_etape("Transport", "Ajoute le port et segmente", avant, data)

    # 3 Réseau
    avant = data
    data = f"[NET:IP=192.168.1.1]{data}"
    afficher_etape("Réseau", "Ajoute l'adresse IP", avant, data)

    # 2 Liaison
    avant = data
    data = f"[DL:MAC=AA:BB:CC:DD]{data}"
    afficher_etape("Liaison de données", "Ajoute l'adresse MAC", avant, data)

    # 1 Physique
    avant = data
    data = f"[BITS]{data}"
    afficher_etape("Physique", "Convertit en bits", avant, data)

    print("\nMessage final envoyé :")
    print(data)

    return data


# DECAPSULATION
def decapsulation(data):
    print("\n******** DECAPSULATION (RÉCEPTION) ********\n")

    couches = [
        ("Physique", "[BITS]"),
        ("Liaison", "[DL:MAC=AA:BB:CC:DD]"),
        ("Réseau", "[NET:IP=192.168.1.1]"),
        ("Transport", "[TRANS:PORT=8080]"),
        ("Session", "[SESS]"),
        ("Présentation", "[PRES]"),
        ("Application", "[APP]")
    ]

    for nom, tag in couches:
        avant = data
        data = data.replace(tag, "")
        print(f"\n=== Couche {nom} ===")
        print(f"Suppression de {tag}")
        print(f"Avant : {avant}")
        print(f"Après : {data}")
        print("-" * 50)
        time.sleep(1)

    print("\nMessage final reçu :")
    print(data)


# PROGRAMME PRINCIPAL
message = "Bonjour Grace Mboto"

data_envoye = encapsulation(message)
decapsulation(data_envoye)