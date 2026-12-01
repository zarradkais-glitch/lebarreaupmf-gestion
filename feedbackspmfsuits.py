import streamlit as st
import unicodedata
import hashlib
import hmac
import json
import os
import base64
from datetime import datetime
import pandas as pd
import requests

# ==============================================================================
# CONFIGURATION DE LA PAGE
# ==============================================================================
st.set_page_config(
    page_title="Évaluations & Jury | PMF 1.0 — Le Barreau",
    page_icon="⚖️",
    layout="wide"
)

# ==============================================================================
# DESIGN LUXE & ÉDITORIAL (CHOCOLAT / CHAMPAGNE / OR)
# ==============================================================================
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');

    .stApp {
        background-color: #120F0D;
        color: #F5F2EF;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    h1, h2, h3, h4 {
        font-family: 'Playfair Display', serif !important;
        color: #E6D5C3 !important;
    }
    .luxury-card {
        background-color: #1A1613;
        border: 1px solid #2C2420;
        border-radius: 12px;
        padding: 22px 24px;
        margin-bottom: 16px;
        box-shadow: 0 14px 32px rgba(0, 0, 0, 0.45);
    }
    .gold-badge {
        display: inline-block;
        background: rgba(212, 175, 55, 0.14);
        border: 1px solid rgba(212, 175, 55, 0.45);
        color: #D4AF37;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 1px;
        text-transform: uppercase;
        padding: 4px 10px;
        border-radius: 999px;
    }
    .gold-label {
        color: #D4AF37;
        font-size: 0.76rem;
        text-transform: uppercase;
        letter-spacing: 1.3px;
        font-weight: 600;
        margin-bottom: 4px;
    }
    .feedback-box {
        background-color: #15110E;
        border-left: 3px solid #D4AF37;
        padding: 12px 16px;
        border-radius: 0 8px 8px 0;
        margin-bottom: 10px;
    }
    .stButton > button, .stFormSubmitButton > button {
        background: linear-gradient(135deg, #D4AF37 0%, #AA8225 100%);
        color: #120F0D !important;
        font-weight: 700;
        border: none;
        border-radius: 8px;
        padding: 10px 18px;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        opacity: 0.94;
    }
    div[data-testid="stMetricValue"] {
        color: #D4AF37 !important;
        font-family: 'Playfair Display', serif !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==============================================================================
# OUTILS DE NORMALISATION & SÉCURITÉ
# ==============================================================================
def normalize_text(text: str) -> str:
    cleaned = unicodedata.normalize("NFD", str(text))
    without_accents = "".join(ch for ch in cleaned if unicodedata.category(ch) != "Mn")
    return " ".join(without_accents.lower().split())

def hash_password(pwd: str) -> str:
    return hashlib.sha256(pwd.strip().encode("utf-8")).hexdigest()

def verify_password(plain_pwd: str, expected_hash: str) -> bool:
    return hmac.compare_digest(hash_password(plain_pwd), expected_hash)

# ==============================================================================
# BASE DE DONNÉES DES 77 RÔLES (EXTRAITE DU PDF OFFICIEL)
# ==============================================================================
PARTICIPANTS_DB = [
    # Procès 1 – L'affaire des viols de Mazan (S1C1)
    {"id": "P1_01", "name": "Alyssa Aicha Farah", "trial": "Procès 1 – Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P1_02", "name": "Ilef Cherif", "trial": "Procès 1 – Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P1_03", "name": "Arij Rdissi", "trial": "Procès 1 – Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P1_04", "name": "Yasmine Ben Ali", "trial": "Procès 1 – Mazan (S1C1)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P1_05", "name": "Camillia Kanzari", "trial": "Procès 1 – Mazan (S1C1)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P1_06", "name": "Eya Allouch", "trial": "Procès 1 – Mazan (S1C1)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P1_07", "name": "Yasmine Oudi", "trial": "Procès 1 – Mazan (S1C1)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P1_08", "name": "Mehdi Cherif", "trial": "Procès 1 – Mazan (S1C1)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P1_09", "name": "Khadija Ben Haj Yahia", "trial": "Procès 1 – Mazan (S1C1)", "role": "Dominik Pelicourt", "category": "Accusé"},
    {"id": "P1_10", "name": "Sarra Sassi", "trial": "Procès 1 – Mazan (S1C1)", "role": "Giselda Pelicourt", "category": "Victime"},
    {"id": "P1_11", "name": "Nour Jedidi", "trial": "Procès 1 – Mazan (S1C1)", "role": "Carol-Ann Darianov", "category": "Témoin / Proche"},
    {"id": "P1_12", "name": "Dina Mzoughi", "trial": "Procès 1 – Mazan (S1C1)", "role": "Davy Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_13", "name": "Jude Bouasker", "trial": "Procès 1 – Mazan (S1C1)", "role": "Florio Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_14", "name": "Celia Menaa", "trial": "Procès 1 – Mazan (S1C1)", "role": "Joëllian Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_15", "name": "Rimes Nahlaoui", "trial": "Procès 1 – Mazan (S1C1)", "role": "Ginetta Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_16", "name": "Alya Hadj Ali", "trial": "Procès 1 – Mazan (S1C1)", "role": "Alyss Lefévrel", "category": "Témoin / Proche"},

    # Procès 2 – L'affaire Sacco Vanzetti (S1C2)
    {"id": "P2_01", "name": "Lara", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P2_02", "name": "Mayara Hamaoui", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P2_03", "name": "Sarra Bouraoui", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P2_04", "name": "Fares Fitouri", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P2_05", "name": "Maya Aissa", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P2_06", "name": "Selima Bouchoucha", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P2_07", "name": "Elyes Torjemane", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Nicola Sacco", "category": "Accusé"},
    {"id": "P2_08", "name": "Abdeljaoued Tesnime", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Bartolomeo Vanzetti", "category": "Accusé"},
    {"id": "P2_09", "name": "Moncef Taoufik Mzabi", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Lewis Wade", "category": "Témoin / Proche"},
    {"id": "P2_10", "name": "Lydia Meddeb", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Capitaine William Proctor", "category": "Témoin / Officier"},
    {"id": "P2_11", "name": "Sarra Ben Jalel", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Shelley Neal", "category": "Témoin"},
    {"id": "P2_12", "name": "Mariem Baya Jeddi", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Giuseppe Andrower", "category": "Témoin"},
    {"id": "P2_13", "name": "Fares Ghali", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Placido Cappelletti", "category": "Témoin"},
    {"id": "P2_14", "name": "Ines Ammar", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "Celestino Madeiros", "category": "Témoin"},
    {"id": "P2_15", "name": "Ines Boussaidi", "trial": "Procès 2 – Sacco Vanzetti (S1C2)", "role": "James Hamilton", "category": "Expert"},

    # Procès 3 – L'affaire Napoléon Bonaparte (S1C3)
    {"id": "P3_01", "name": "Chahd Soussi", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P3_02", "name": "Sarra Hamida", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P3_03", "name": "Selima Mokrani", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P3_04", "name": "Baya Haj Ali", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P3_05", "name": "Sohane Wawrzynowski", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P3_06", "name": "Lynda Mlaouhia", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P3_07", "name": "Myriam Abbes", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P3_08", "name": "Yasmine Rahmouni", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P3_09", "name": "Mehdi Zenkri", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Napoléon Bonaparte", "category": "Accusé"},
    {"id": "P3_10", "name": "Eya Haj Salem", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Madame de Staël", "category": "Témoin"},
    {"id": "P3_11", "name": "Yasmine Ben Rhouma", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Lazare Carnot", "category": "Témoin"},
    {"id": "P3_12", "name": "Inès Stella Daly", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Benjamin Constant", "category": "Témoin"},
    {"id": "P3_13", "name": "Selim Mzabi", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Jean-Jacques-Régis de Cambacérès", "category": "Témoin"},
    {"id": "P3_14", "name": "Ahmed Kharrat", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Charles-Maurice de Talleyrand", "category": "Témoin"},
    {"id": "P3_15", "name": "Youssef Yaiche", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Pierre Daru", "category": "Témoin"},
    {"id": "P3_16", "name": "Yasmine Mahjoub", "trial": "Procès 3 – Napoléon Bonaparte (S1C3)", "role": "Philippe-Paul de Ségur", "category": "Témoin"},

    # Procès 4 – L'affaire Nico Charcory (S1C4)
    {"id": "P4_01", "name": "Yasmine Fekih", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P4_02", "name": "Lyne Naouali", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P4_03", "name": "Sarah Zouiten", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P4_04", "name": "Kenza Smat", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P4_05", "name": "Linda Habassi", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P4_06", "name": "Mahdi Hazgui", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P4_07", "name": "Zeineb Ben Tanfous", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P4_08", "name": "Adam Bibi", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P4_09", "name": "Adam Kazdaghli", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Nico Charcory", "category": "Accusé"},
    {"id": "P4_10", "name": "Adam Feki", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Entropic Géant", "category": "Témoin / Proche"},
    {"id": "P4_11", "name": "Sofia Zouari", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Fabrice Mangefeu", "category": "Témoin"},
    {"id": "P4_12", "name": "Sarra Behia Khedher", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Zakaria Takis", "category": "Témoin"},
    {"id": "P4_13", "name": "Emna Chargui", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Celia Cigar-Albinos", "category": "Témoin / Proche"},
    {"id": "P4_14", "name": "Sarra Chaouach", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Cari Burgundi", "category": "Témoin / Proche"},
    {"id": "P4_15", "name": "Meriem Chargui", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Abdelaziz Snoussi", "category": "Témoin"},
    {"id": "P4_16", "name": "Selim Dargouth", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Laif Quebecfi", "category": "Témoin"},
    {"id": "P4_17", "name": "Hamza Maalej", "trial": "Procès 4 – Nico Charcory (S1C4)", "role": "Paolo Morine", "category": "Témoin / Enquêteur"},

    # Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)
    {"id": "P5_01", "name": "Yassine Albouchi", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P5_02", "name": "Youssef Sellami", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P5_03", "name": "Skander Fatnassi", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P5_04", "name": "Khalil Khelifi", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P5_05", "name": "Yassine Ben Ammar", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P5_06", "name": "Idriss Zaafouri", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P5_07", "name": "Fares Bettaieb", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Jack Kevorkian", "category": "Accusé"},
    {"id": "P5_08", "name": "Farah Borgi", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Janet Adkins", "category": "Victime / Patiente"},
    {"id": "P5_09", "name": "Abdelaziz Ben Nacef", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Mary Anderson", "category": "Témoin / Proche"},
    {"id": "P5_10", "name": "Malek Lajnef", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Dr Janet Good", "category": "Témoin / Médecin"},
    {"id": "P5_11", "name": "Selima Khenissi", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Dr Michael Baden", "category": "Expert"},
    {"id": "P5_12", "name": "Ismail Ben Cheikh", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Thomas Miller", "category": "Témoin / Proche"},
    {"id": "P5_13", "name": "Ali Daoud", "trial": "Procès 5 – Dr Jack Kevorkian (S1C5)", "role": "Dr Jacob Appel", "category": "Expert"}
]

# ==============================================================================
# AUTHENTIFICATION SÉCURISÉE (HASH SHA-256)
# ==============================================================================
SECURE_ACCOUNTS = {
    # Co-présidence (mot de passe requis, coef 0.5)
    "kais zarrad": {"display": "Kais Zarrad", "status": "Co-président", "coef": 0.5, "pwd_hash": hash_password("PMF1-KZ-8492"), "mode": "instant"},
    "adam chtourou": {"display": "Adam Chtourou", "status": "Co-président", "coef": 0.5, "pwd_hash": hash_password("PMF1-AC-3719"), "mode": "instant"},
    # Les 11 Juges (mot de passe requis, coef 2.0 - décision finale)
    "alyssa aicha farah": {"display": "Alyssa Aicha Farah", "status": "Juge — Procès 1", "coef": 2.0, "pwd_hash": hash_password("JUGE-AAF-5104"), "mode": "full"},
    "ilef cherif": {"display": "Ilef Cherif", "status": "Juge — Procès 1", "coef": 2.0, "pwd_hash": hash_password("JUGE-IC-6298"), "mode": "full"},
    "arij rdissi": {"display": "Arij Rdissi", "status": "Juge — Procès 1", "coef": 2.0, "pwd_hash": hash_password("JUGE-AR-7341"), "mode": "full"},
    "lara": {"display": "Lara", "status": "Juge — Procès 2", "coef": 2.0, "pwd_hash": hash_password("JUGE-LA-2856"), "mode": "full"},
    "chahd soussi": {"display": "Chahd Soussi", "status": "Juge — Procès 3", "coef": 2.0, "pwd_hash": hash_password("JUGE-CS-9017"), "mode": "full"},
    "sarra hamida": {"display": "Sarra Hamida", "status": "Juge — Procès 3", "coef": 2.0, "pwd_hash": hash_password("JUGE-SH-4482"), "mode": "full"},
    "selima mokrani": {"display": "Selima Mokrani", "status": "Juge — Procès 3", "coef": 2.0, "pwd_hash": hash_password("JUGE-SM-1639"), "mode": "full"},
    "yasmine fekih": {"display": "Yasmine Fekih", "status": "Juge — Procès 4", "coef": 2.0, "pwd_hash": hash_password("JUGE-YF-8520"), "mode": "full"},
    "lyne naouali": {"display": "Lyne Naouali", "status": "Juge — Procès 4", "coef": 2.0, "pwd_hash": hash_password("JUGE-LN-3974"), "mode": "full"},
    "sarah zouiten": {"display": "Sarah Zouiten", "status": "Juge — Procès 4", "coef": 2.0, "pwd_hash": hash_password("JUGE-SZ-6715"), "mode": "full"},
    "yassine albouchi": {"display": "Yassine Albouchi", "status": "Juge — Procès 5", "coef": 2.0, "pwd_hash": hash_password("JUGE-YA-9248"), "mode": "full"},
}

STAFF_INSTANT_ACCOUNTS = {
    "nadia sfia": {"display": "Nadia Sfia", "status": "Professeure référente", "coef": 0.5, "mode": "instant"},
    "amine ouerghi": {"display": "Amine Ouerghi", "status": "Secrétaire général", "coef": 0.5, "mode": "instant"},
}

# ==============================================================================
# PERSISTANCE DURABLE (FICHIER LOCAL + SYNCHRONISATION GITHUB OPTIONNELLE)
# ==============================================================================
DATA_FILE = "pmf1_evaluations_data.json"

def load_evaluations() -> list:
    # 1. Lecture depuis GitHub API si GITHUB_TOKEN est configuré dans st.secrets
    gh_token = st.secrets.get("GITHUB_TOKEN", "") if hasattr(st, "secrets") else ""
    gh_repo = st.secrets.get("GITHUB_REPO", "zarradkais-glitch/lebarreaupmf-fichedappel") if hasattr(st, "secrets") else "zarradkais-glitch/lebarreaupmf-fichedappel"
    if gh_token:
        try:
            url = f"https://api.github.com/repos/{gh_repo}/contents/{DATA_FILE}"
            headers = {"Authorization": f"token {gh_token}", "Accept": "application/vnd.github.v3+json"}
            resp = requests.get(url, headers=headers, timeout=6)
            if resp.status_code == 200:
                content = base64.b64decode(resp.json()["content"]).decode("utf-8")
                data = json.loads(content)
                with open(DATA_FILE, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                return data
        except Exception:
            pass

    # 2. Lecture locale
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_evaluations(records: list) -> bool:
    # 1. Sauvegarde locale immédiate
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

    # 2. Sauvegarde durable sur GitHub si GITHUB_TOKEN est défini dans Streamlit Secrets
    gh_token = st.secrets.get("GITHUB_TOKEN", "") if hasattr(st, "secrets") else ""
    gh_repo = st.secrets.get("GITHUB_REPO", "zarradkais-glitch/lebarreaupmf-fichedappel") if hasattr(st, "secrets") else "zarradkais-glitch/lebarreaupmf-fichedappel"
    if gh_token:
        try:
            url = f"https://api.github.com/repos/{gh_repo}/contents/{DATA_FILE}"
            headers = {"Authorization": f"token {gh_token}", "Accept": "application/vnd.github.v3+json"}
            get_resp = requests.get(url, headers=headers, timeout=6)
            sha = get_resp.json().get("sha") if get_resp.status_code == 200 else None
            encoded_content = base64.b64encode(json.dumps(records, ensure_ascii=False, indent=2).encode("utf-8")).decode("utf-8")
            payload = {
                "message": f"Update PMF 1.0 evaluations ({len(records)} entrées)",
                "content": encoded_content,
                "branch": "main"
            }
            if sha:
                payload["sha"] = sha
            put_resp = requests.put(url, headers=headers, json=payload, timeout=8)
            return put_resp.status_code in (200, 201)
        except Exception:
            return False
    return True

# ==============================================================================
# GESTION DE SESSION
# ==============================================================================
if "user" not in st.session_state:
    st.session_state.user = None

# ==============================================================================
# EN-TÊTE PRINCIPAL
# ==============================================================================
st.markdown("""
    <div style="text-align: center; padding: 10px 0 22px 0;">
        <div class="gold-label">Le Barreau — Lycée Pierre Mendès France</div>
        <h1 style="font-size: 2.35rem; margin: 4px 0;">PMF 1.0 — Jury & Évaluations</h1>
        <p style="color: #A89F96; font-size: 0.95rem;">
            Évaluation par étoiles, transparence des feedbacks en direct et pondération équitable
        </p>
    </div>
""", unsafe_allow_html=True)

# ==============================================================================
# ÉCRAN DE CONNEXION
# ==============================================================================
if st.session_state.user is None:
    col_l, col_c, col_r = st.columns([1, 2.2, 1])
    with col_c:
        tab_part, tab_jury = st.tabs(["🎓 Participant / Encadrement", "🔐 Juge / Co-présidence"])

        with tab_part:
            with st.form("login_participant"):
                st.markdown("#### Accès rapide par Prénom et Nom")
                st.caption("Réservé aux 77 participants acceptés, à la professeure référente (Nadia Sfia) et au secrétaire général (Amine Ouerghi).")
                name_input = st.text_input("Prénom et Nom", placeholder="Ex: Yasmine Ben Ali")
                sub_part = st.form_submit_button("Entrer dans l'espace d'évaluation", use_container_width=True)

                if sub_part:
                    norm = normalize_text(name_input)
                    if norm in STAFF_INSTANT_ACCOUNTS:
                        st.session_state.user = {
                            "name": STAFF_INSTANT_ACCOUNTS[norm]["display"],
                            "norm_name": norm,
                            "status": STAFF_INSTANT_ACCOUNTS[norm]["status"],
                            "coef": STAFF_INSTANT_ACCOUNTS[norm]["coef"],
                            "mode": "instant",
                            "trial": "Tous les procès"
                        }
                        st.rerun()
                    elif norm in SECURE_ACCOUNTS:
                        st.warning("Ce profil est protégé par mot de passe. Utilisez l'onglet « Juge / Co-présidence ».")
                    else:
                        matches = [p for p in PARTICIPANTS_DB if normalize_text(p["name"]) == norm]
                        if matches:
                            st.session_state.user = {
                                "name": matches[0]["name"],
                                "norm_name": norm,
                                "status": f"Participant — {matches[0]['role']}",
                                "coef": 0.25,
                                "mode": "full",
                                "trial": " / ".join(sorted({m["trial"] for m in matches}))
                            }
                            st.rerun()
                        else:
                            st.error("Nom introuvable. Vérifiez l'orthographe ou contactez lebarreau@ert.tn.")

        with tab_jury:
            with st.form("login_secure"):
                st.markdown("#### Accès sécurisé Jury & Co-présidence")
                st.caption("Réservé aux 11 juges et aux co-présidents (Kais Zarrad, Adam Chtourou).")
                sec_name = st.text_input("Prénom et Nom", placeholder="Ex: Kais Zarrad")
                sec_pwd = st.text_input("Mot de passe attribué", type="password", placeholder="••••••••••••")
                sub_sec = st.form_submit_button("Connexion sécurisée", use_container_width=True)

                if sub_sec:
                    norm = normalize_text(sec_name)
                    account = SECURE_ACCOUNTS.get(norm)
                    if account and verify_password(sec_pwd, account["pwd_hash"]):
                        st.session_state.user = {
                            "name": account["display"],
                            "norm_name": norm,
                            "status": account["status"],
                            "coef": account["coef"],
                            "mode": account["mode"],
                            "trial": "Tous les procès"
                        }
                        st.rerun()
                    else:
                        st.error("Identifiant ou mot de passe incorrect.")

# ==============================================================================
# TABLEAU DE BORD CONNECTÉ
# ==============================================================================
else:
    user = st.session_state.user
    evaluations = load_evaluations()

    # Barre de session en haut
    top_col1, top_col2 = st.columns([4, 1])
    with top_col1:
        st.markdown(f"""
            <div class="luxury-card" style="padding: 16px 20px; margin-bottom: 12px;">
                <span class="gold-badge">{user['status']} • Coef. {user['coef']}</span>
                <h3 style="margin: 8px 0 2px 0;">Bienvenue, {user['name']}</h3>
                <span style="color: #A89F96; font-size: 0.88rem;">Affectation : {user['trial']}</span>
            </div>
        """, unsafe_allow_html=True)
    with top_col2:
        st.write("")
        if st.button("Déconnexion", use_container_width=True):
            st.session_state.user = None
            st.rerun()

    # 3 onglets principaux
    tab_eval, tab_transparence, tab_classement = st.tabs([
        "⭐ Évaluer un participant",
        "👁️ Transparence & Feedbacks en direct",
        "🏆 Classement & Export"
    ])

    # --------------------------------------------------------------------------
    # ONGLET 1 : FORMULAIRE D'ÉVALUATION PAR ÉTOILES
    # --------------------------------------------------------------------------
    with tab_eval:
        st.markdown("### Attribution d'étoiles & Feedback")
        if user["mode"] == "instant":
            st.info("⚡ **Mode Évaluation Instantanée (Coef. 0,5)** — Évaluation rapide sur le moment même pour la co-présidence, la professeure référente et le secrétaire général.")

        trials_list = ["Tous les procès"] + sorted({p["trial"] for p in PARTICIPANTS_DB})
        selected_trial_filter = st.selectbox("Filtrer par procès :", trials_list)

        filtered_candidates = [
            p for p in PARTICIPANTS_DB
            if (selected_trial_filter == "Tous les procès" or p["trial"] == selected_trial_filter)
            and normalize_text(p["name"]) != user["norm_name"]
        ]

        candidate_labels = {
            f"{p['name']} — {p['role']} ({p['trial']})": p
            for p in filtered_candidates
        }

        if not candidate_labels:
            st.warning("Aucun participant disponible dans ce filtre.")
        else:
            chosen_label = st.selectbox("Sélectionner le participant à évaluer :", list(candidate_labels.keys()))
            target = candidate_labels[chosen_label]

            with st.form("star_evaluation_form", clear_on_submit=True):
                st.markdown(f"**Participant évalué :** {target['name']} — *{target['role']}* ({target['trial']})")

                if user["mode"] == "instant":
                    # Évaluation sur le moment même (co-présidence, professeure, secrétaire général)
                    c1, c2 = st.columns(2)
                    with c1:
                        s_global = st.slider("⭐ Impact & Prestation sur le moment (1 à 5)", 1, 5, 4)
                    with c2:
                        s_pertinence = st.slider("⭐ Pertinence & Répartie (1 à 5)", 1, 5, 4)
                    scores = {
                        "Éloquence & Prestance": s_global,
                        "Argumentation juridique": s_pertinence,
                        "Maîtrise du rôle": s_global,
                        "Réactivité & Répartie": s_pertinence
                    }
                    avg_stars = round((s_global + s_pertinence) / 2, 2)
                else:
                    # Grille complète identique pour les 11 juges et les participants
                    c1, c2 = st.columns(2)
                    with c1:
                        s_eloquence = st.slider("⭐ Éloquence & Prestance (1 à 5)", 1, 5, 4)
                        s_argumentation = st.slider("⭐ Argumentation & Logique (1 à 5)", 1, 5, 4)
                    with c2:
                        s_role = st.slider("⭐ Maîtrise du rôle & du dossier (1 à 5)", 1, 5, 4)
                        s_reactivite = st.slider("⭐ Réactivité & Répartie (1 à 5)", 1, 5, 4)
                    scores = {
                        "Éloquence & Prestance": s_eloquence,
                        "Argumentation juridique": s_argumentation,
                        "Maîtrise du rôle": s_role,
                        "Réactivité & Répartie": s_reactivite
                    }
                    avg_stars = round(sum(scores.values()) / 4, 2)

                comment = st.text_area(
                    "Feedback détaillé (points forts, axes d'amélioration, failles repérées) :",
                    placeholder="Ex: Très bonne maîtrise des faits et posture convaincante, mais argumentation fragile sur le contre-interrogatoire..."
                )

                submit_eval = st.form_submit_button("Enregistrer l'évaluation ⭐", use_container_width=True)

                if submit_eval:
                    new_entry = {
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "evaluator": user["name"],
                        "evaluator_status": user["status"],
                        "coef": user["coef"],
                        "is_judge": user["coef"] == 2.0,
                        "target_id": target["id"],
                        "target_name": target["name"],
                        "target_role": target["role"],
                        "target_trial": target["trial"],
                        "scores": scores,
                        "avg_stars": avg_stars,
                        "comment": comment.strip()
                    }
                    # Remplace le vote précédent du même évaluateur pour le même participant/procès
                    evaluations = [
                        e for e in evaluations
                        if not (
                            normalize_text(e["evaluator"]) == user["norm_name"]
                            and e["target_id"] == target["id"]
                        )
                    ]
                    evaluations.append(new_entry)
                    saved_ok = save_evaluations(evaluations)
                    if saved_ok:
                        st.success(f"Évaluation enregistrée pour **{target['name']}** ({avg_stars} ★ • coef. {user['coef']}).")
                        st.rerun()
                    else:
                        st.warning("Sauvegardé localement (vérifiez le jeton GitHub si la synchronisation distante a échoué).")

    # --------------------------------------------------------------------------
    # ONGLET 2 : TRANSPARENCE TOTALE DES FEEDBACKS EN DIRECT
    # --------------------------------------------------------------------------
    with tab_transparence:
        st.markdown("### Transparence en direct — Tous les feedbacks")
        st.caption("Consultez les évaluations et remarques attribuées à chaque participant pour analyser les forces et points faibles de chacun.")

        f_col1, f_col2 = st.columns([1.5, 2])
        with f_col1:
            trial_view = st.selectbox("Procès :", ["Tous les procès"] + sorted({p["trial"] for p in PARTICIPANTS_DB}), key="view_trial")
        with f_col2:
            search_target = st.text_input("Rechercher un participant ou un rôle :", placeholder="Ex: Mehdi, Procureur, Napoléon...")

        visible_evals = evaluations
        if trial_view != "Tous les procès":
            visible_evals = [e for e in visible_evals if e["target_trial"] == trial_view]
        if search_target.strip():
            q = normalize_text(search_target)
            visible_evals = [
                e for e in visible_evals
                if q in normalize_text(e["target_name"]) or q in normalize_text(e["target_role"])
            ]

        if not visible_evals:
            st.info("Aucune évaluation enregistrée pour cette sélection pour le moment.")
        else:
            for ev in reversed(visible_evals):
                stars_visual = "★" * int(round(ev["avg_stars"])) + "☆" * (5 - int(round(ev["avg_stars"])))
                role_badge = "⚖️ JUGE (Coef. 2.0)" if ev["coef"] == 2.0 else f"{ev['evaluator_status']} (Coef. {ev['coef']})"
                st.markdown(f"""
                    <div class="feedback-box">
                        <div style="display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px;">
                            <div>
                                <strong style="color: #E6D5C3; font-size: 1.05rem;">{ev['target_name']}</strong>
                                <span style="color: #A89F96;"> — {ev['target_role']} ({ev['target_trial']})</span>
                            </div>
                            <div style="color: #D4AF37; font-weight: 700;">
                                {stars_visual} ({ev['avg_stars']}/5)
                            </div>
                        </div>
                        <div style="font-size: 0.82rem; color: #A89F96; margin-top: 4px;">
                            Évalué par <strong>{ev['evaluator']}</strong> • {role_badge} • {ev['timestamp']}
                        </div>
                        <div style="margin-top: 8px; color: #F5F2EF; font-size: 0.94rem;">
                            {ev['comment'] if ev['comment'] else "<em>Aucun commentaire écrit ajouté.</em>"}
                        </div>
                    </div>
                """, unsafe_allow_html=True)

    # --------------------------------------------------------------------------
    # ONGLET 3 : CLASSEMENT PONDÉRÉ & EXPORT CSV
    # --------------------------------------------------------------------------
    with tab_classement:
        st.markdown("### Classement Pondéré & Décision du Jury")
        st.caption("Score final = moyenne pondérée (Juges : coef. 2,0 | Co-présidence, Professeure & Secrétaire général : coef. 0,5 | Participants : coef. 0,25).")

        if not evaluations:
            st.info("Le classement s'affichera automatiquement dès les premières évaluations.")
        else:
            rows = []
            for p in PARTICIPANTS_DB:
                p_evals = [e for e in evaluations if e["target_id"] == p["id"]]
                if not p_evals:
                    continue
                total_weight = sum(e["coef"] for e in p_evals)
                weighted_score = sum(e["avg_stars"] * e["coef"] for e in p_evals) / total_weight

                judge_evals = [e for e in p_evals if e["coef"] == 2.0]
                judge_avg = round(sum(e["avg_stars"] for e in judge_evals) / len(judge_evals), 2) if judge_evals else None

                comm_evals = [e for e in p_evals if e["coef"] < 2.0]
                comm_avg = round(sum(e["avg_stars"] for e in comm_evals) / len(comm_evals), 2) if comm_evals else None

                rows.append({
                    "Participant": p["name"],
                    "Procès": p["trial"],
                    "Rôle": p["role"],
                    "Score Pondéré (/5)": round(weighted_score, 2),
                    "Moyenne Juges (/5)": judge_avg if judge_avg is not None else "-",
                    "Moyenne Encadrement & Communauté (/5)": comm_avg if comm_avg is not None else "-",
                    "Nb Votes": len(p_evals)
                })

            df = pd.DataFrame(rows).sort_values(by="Score Pondéré (/5)", ascending=False).reset_index(drop=True)
            df.index += 1
            st.dataframe(df, use_container_width=True)

            csv_bytes = df.to_csv(index=True).encode("utf-8-sig")
            st.download_button(
                label="📥 Télécharger le classement complet (CSV / Excel)",
                data=csv_bytes,
                file_name=f"classement_PMF1_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                mime="text/csv"
            )

# ==============================================================================
# PIED DE PAGE
# ==============================================================================
st.markdown("""
    <div style="text-align: center; margin-top: 32px; padding-top: 16px; border-top: 1px solid #2C2420; color: #A89F96; font-size: 0.85rem;">
        PMF 1.0 • Le Barreau — Lycée Pierre Mendès France • Contact :
        <a href="mailto:lebarreau@ert.tn" style="color: #D4AF37; text-decoration: none;">lebarreau@ert.tn</a>
    </div>
""", unsafe_allow_html=True)
