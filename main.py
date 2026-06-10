# @title 🚀 Mon Lanceur de Bot Hardsub Privé
API_ID = "" # @param {type: "string"}
API_HASH = "" # @param {type: "string"}
BOT_TOKEN = "" # @param {type: "string"}
FC_API_KEY = "" # @param {type: "string"}
GITHUB_TOKEN = "" # @param {type: "string"}
NOM_DU_DEPOT = "" # @param {type: "string"}

import os
import subprocess

# 1. Configuration des variables d'environnement indispensables pour Python
os.environ["API_ID"] = str(API_ID)
os.environ["API_HASH"] = str(API_HASH)
os.environ["BOT_TOKEN"] = str(BOT_TOKEN)
os.environ["FC_API_KEY"] = str(FC_API_KEY)

print("🧹 Nettoyage de l'espace de travail Google Colab...")
!rm -rf /content/MonBot

print("📥 Téléchargement de votre code source personnalisé depuis GitHub...")
# Si votre dépôt est privé, le GITHUB_TOKEN ghp_ ouvrira l'accès automatiquement
repo_url = f"https://taehyungparkim643-bit:{GITHUB_TOKEN}@://github.com{NOM_DU_DEPOT}.git"
subprocess.run(f"git clone {repo_url} /content/MonBot", shell=True)

print("📦 Installation des bibliothèques nécessaires (Pyrogram, HTTPX...)...")
%cd /content/MonBot
!pip install -r requirements.txt

print("⚡ Lancement de votre Bot Telegram...")
!python bot.py
