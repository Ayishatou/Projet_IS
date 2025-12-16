FROM python:3.9-slim

WORKDIR /app

# Installation des dépendances
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copie du code source
COPY libraries ./libraries
COPY tasks.robot .

# Création du dossier de sortie
RUN mkdir output

# Commande par défaut : Lancer le robot
CMD ["robot", "--outputdir", "output", "tasks.robot"]