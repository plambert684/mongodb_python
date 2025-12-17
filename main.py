from pymongo import MongoClient
import matplotlib.pyplot as plt


# ------------------------------
# Connexion MongoDB
# ------------------------------
client = MongoClient("mongodb://localhost:27017/")
db = client["mediatheque"]
documents = db["documents"]


# ------------------------------
# Agrégation MongoDB
# Exemple : Compter le nombre de documents par année
# ------------------------------
pipeline = [
 {"$group": {"_id": "$annee", "total": {"$sum": 1}}},
 {"$sort": {"_id": -1}}
]
resultats = list(documents.aggregate(pipeline))


# Extraction des données
annees = [doc["_id"] for doc in resultats]
nombres = [doc["total"] for doc in resultats]


# ------------------------------
# Affichage Histogramme
# ------------------------------
plt.figure(figsize=(8,5))
plt.bar(annees, nombres)
plt.gca().invert_xaxis()
plt.xlabel("Année du document")
plt.ylabel("Nombre de documents")
plt.title("Histogramme issu d'une agrégation MongoDB")
plt.tight_layout()
plt.show()