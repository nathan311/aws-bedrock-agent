import boto3
import json
import os
from dotenv import load_dotenv

# 1. Charger les variables d'environnement depuis le fichier .env
load_dotenv()

# Récupération sécurisée des clés
# Si la clé n'existe pas, os.getenv renvoie None
ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID")
SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY")
REGION = os.getenv("AWS_REGION", "us-east-1")

if not ACCESS_KEY or not SECRET_KEY:
    print("ERREUR: Les clés AWS sont manquantes dans le fichier .env")
    exit(1)

# 2. Création du client Bedrock sécurisé
client = boto3.client(
    "bedrock-runtime",
    region_name=REGION,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY
)

def ask_claude(prompt):
    """Fonction réutilisable pour interroger Claude"""
    body = json.dumps({
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 1000,
        "messages": [
            {
                "role": "user",
                "content": [{"type": "text", "text": prompt}]
            }
        ]
    })

    try:
        response = client.invoke_model(
            modelId="anthropic.claude-3-sonnet-20240229-v1:0",
            body=body
        )
        response_body = json.loads(response.get("body").read())
        return response_body.get("content")[0].get("text")
    except Exception as e:
        return f"Erreur : {e}"

# Test rapide si on lance le script directement
if __name__ == "__main__":
    print("--- Test de l'Agent ---")
    reponse = ask_claude("Explique le concept de RAG (Retrieval Augmented Generation) en une phrase simple.")
    print(reponse)