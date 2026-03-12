import os 
from pymongo import MongoClient
from dotenv import load_dotenv


load_dotenv()
password = os.getenv('MONGO_URI')
uri = f"mongodb+srv://lulucriseo_db_user:{password}@cluster0.24du5sp.mongodb.net/?appName=Cluster0"

def personnage(id, name, type, ATK, DEF, PV):
    return {
        "id": id,
        "name": name,
        "type": "héros",
        "ATK": ATK,
        "DEF": DEF,
        "PV": PV
    }

def boss(name, type, ATK, DEF, PV):
    return {
        "name": name,
        "type": "boss",
        "ATK": ATK,
        "DEF": DEF,
        "PV": PV
    }

personnages = [
    personnage("1", "Luffy", "héros", 150, 6, 200),
    personnage("2", "Zoro", "héros", 120, 8, 180),
    personnage("3", "Sanji", "héros", 100, 5, 150),
    personnage("4", "shanks", "héros", 200, 5, 250),
    personnage("5", "Boki", "héros", 100, 5, 250),
    personnage("6", "pop", "héros", 100, 5, 150),
    personnage("7", "hitlili", "héros", 100, 5, 150),
    personnage("8", "Roger", "héros", 100, 5, 150),
    personnage("9", "Filou", "héros", 100, 5, 150),
    personnage("10", "Oli", "héros", 100, 5, 150)
]

bosses= [
    boss("Kaido", "boss", 200, 10, 500),
    boss("Big Mom", "boss", 180, 9, 450),
    boss("Arlong", "boss", 580, 9, 750),
    boss("Utlia", "boss", 190, 9, 950)
]

CLIENT = MongoClient(uri)
DB = CLIENT["bdd"]
collection_personnages = DB["personnages"]
collection_bosses = DB["bosses"]

collection_personnages.insert_many(personnages)
collection_bosses.insert_many(bosses)

CLIENT.close()