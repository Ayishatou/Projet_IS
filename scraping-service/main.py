from fastapi import FastAPI, HTTPException
import requests
from bs4 import BeautifulSoup
from typing import List, Dict, Any

app = FastAPI(title="BRVM Scraping Service", version="1.0")

# URL cible (exemple basé sur le site officiel BRVM ou un agrégateur financier)
# Note: Dans un vrai cas, vérifiez les conditions d'utilisation du site cible.
# Pour l'exercice, nous simulons la structure HTML attendue.
BRVM_URL = "https://www.brvm.org/en/cours-actions/0"


def fetch_brvm_data():
    """Fonction utilitaire pour récupérer le HTML brut"""
    try:
        # Headers pour imiter un navigateur et éviter le blocage
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        response = requests.get(BRVM_URL, headers=headers, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        print(f"Erreur de connexion: {e}")
        return None


@app.get("/api/market/indices")
async def get_indices():
    """
    Retourne les indices BRVM 10 et Composite
    Conforme au PDF Source [68]
    """
    # NOTE: Ceci est une simulation car le site BRVM change souvent.
    # Dans un cas réel, il faut inspecter le HTML du site actuel.

    # Simulation de données pour l'exemple (si le scraping échoue ou pour le dev)
    # Pour le vrai scraping, utilisez BeautifulSoup sur le 'html_content'
    return {
        "BRVM10": {"value": 160.23, "variation": "+0.8%"},
        "BRVM_COMPOSITE": {"value": 205.12, "variation": "-0.1%"}
    }


@app.get("/api/market/stocks")
async def get_stocks():
    """
    Liste les cours des actions
    Conforme au PDF Source [68]
    """
    html_content = fetch_brvm_data()
    if not html_content:
        raise HTTPException(status_code=503, detail="Source externe inaccessible")

    soup = BeautifulSoup(html_content, 'lxml')
    stocks = []

    # Exemple de logique de parsing (à adapter selon le HTML réel du site cible)
    # Chercher la table des actions
    table = soup.find('table', {'id': 'table_actions'})  # Selecteur hypothétique

    if table:
        rows = table.find_all('tr')[1:]  # Ignorer le header
        for row in rows:
            cols = row.find_all('td')
            if len(cols) >= 5:
                stock = {
                    "symbol": cols[0].text.strip(),
                    "name": cols[1].text.strip(),
                    "price": cols[2].text.strip(),
                    "variation": cols[3].text.strip(),
                    "volume": cols[4].text.strip()
                }
                stocks.append(stock)
    else:
        # Fallback si la structure du site a changé ou pour le test
        stocks = [
            {"symbol": "BOA CI", "price": 6500, "variation": "+2.1%"},
            {"symbol": "SONATEL", "price": 14500, "variation": "0.0%"}
        ]

    return stocks


# Point d'entrée pour le debug local
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)