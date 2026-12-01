import streamlit as st
import unicodedata
import hashlib
import hmac
import json
import os
import base64
from datetime import datetime
import requests

# ==============================================================================
# CONFIGURATION DE LA PAGE
# ==============================================================================
st.set_page_config(
    page_title="Espace Évaluations | PMF 1.0 — Le Barreau",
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
    .feedback-card {
        background-color: #16120F;
        border-left: 3px solid #D4AF37;
        padding: 14px 18px;
        border-radius: 0 8px 8px 0;
        margin-bottom: 12px;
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
# COEFFICIENTS PAR COUR & BUREAU EXÉCUTIF
# ==============================================================================
COURT_JUDGE_COEF = {
    "Cour 1 – L'affaire des viols de Mazan (S1C1)": 1.0,
    "Cour 2 – L'affaire Sacco Vanzetti (S1C2)": 2.0,
    "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)": 1.0,
    "Cour 4 – L'affaire Nico Charcory (S1C4)": 1.0,
    "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)": 2.0,
}

BUREAU_MEMBER_COEF = 0.25

# ==============================================================================
# BASE DE DONNÉES DES 77 RÔLES PAR COUR
# ==============================================================================
PARTICIPANTS_DB = [
    # Cour 1 – L'affaire des viols de Mazan (S1C1)
    {"id": "P1_01", "name": "Alyssa Aicha Farah", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P1_02", "name": "Ilef Cherif", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P1_03", "name": "Arij Rdissi", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P1_04", "name": "Yasmine Ben Ali", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P1_05", "name": "Camillia Kanzari", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P1_06", "name": "Eya Allouch", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P1_07", "name": "Yasmine Oudi", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P1_08", "name": "Mehdi Cherif", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P1_09", "name": "Khadija Ben Haj Yahia", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Dominik Pelicourt", "category": "Accusé"},
    {"id": "P1_10", "name": "Sarra Sassi", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Giselda Pelicourt", "category": "Victime"},
    {"id": "P1_11", "name": "Nour Jedidi", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Carol-Ann Darianov", "category": "Témoin / Proche"},
    {"id": "P1_12", "name": "Dina Mzoughi", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Davy Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_13", "name": "Jude Bouasker", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Florio Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_14", "name": "Celia Menaa", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Joëllian Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_15", "name": "Rimes Nahlaoui", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Ginetta Pelicourt", "category": "Témoin / Proche"},
    {"id": "P1_16", "name": "Alya Hadj Ali", "trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)", "role": "Alyss Lefévrel", "category": "Témoin / Proche"},

    # Cour 2 – L'affaire Sacco Vanzetti (S1C2)
    {"id": "P2_01", "name": "Lara", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P2_02", "name": "Mayara Hamaoui", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P2_03", "name": "Sarra Bouraoui", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P2_04", "name": "Fares Fitouri", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P2_05", "name": "Maya Aissa", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P2_06", "name": "Selima Bouchoucha", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P2_07", "name": "Elyes Torjemane", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Nicola Sacco", "category": "Accusé"},
    {"id": "P2_08", "name": "Abdeljaoued Tesnime", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Bartolomeo Vanzetti", "category": "Accusé"},
    {"id": "P2_09", "name": "Moncef Taoufik Mzabi", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Lewis Wade", "category": "Témoin / Proche"},
    {"id": "P2_10", "name": "Lydia Meddeb", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Capitaine William Proctor", "category": "Témoin / Officier"},
    {"id": "P2_11", "name": "Sarra Ben Jalel", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Shelley Neal", "category": "Témoin"},
    {"id": "P2_12", "name": "Mariem Baya Jeddi", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Giuseppe Andrower", "category": "Témoin"},
    {"id": "P2_13", "name": "Fares Ghali", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Placido Cappelletti", "category": "Témoin"},
    {"id": "P2_14", "name": "Ines Ammar", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Celestino Madeiros", "category": "Témoin"},
    {"id": "P2_15", "name": "Ines Boussaidi", "trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "James Hamilton", "category": "Expert"},

    # Cour 3 – L'affaire Napoléon Bonaparte (S1C3)
    {"id": "P3_01", "name": "Chahd Soussi", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P3_02", "name": "Sarra Hamida", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P3_03", "name": "Selima Mokrani", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P3_04", "name": "Baya Haj Ali", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P3_05", "name": "Sohane Wawrzynowski", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P3_06", "name": "Lynda Mlaouhia", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P3_07", "name": "Myriam Abbes", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P3_08", "name": "Yasmine Rahmouni", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P3_09", "name": "Mehdi Zenkri", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Napoléon Bonaparte", "category": "Accusé"},
    {"id": "P3_10", "name": "Eya Haj Salem", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Madame de Staël", "category": "Témoin"},
    {"id": "P3_11", "name": "Yasmine Ben Rhouma", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Lazare Carnot", "category": "Témoin"},
    {"id": "P3_12", "name": "Inès Stella Daly", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Benjamin Constant", "category": "Témoin"},
    {"id": "P3_13", "name": "Selim Mzabi", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Jean-Jacques-Régis de Cambacérès", "category": "Témoin"},
    {"id": "P3_14", "name": "Ahmed Kharrat", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Charles-Maurice de Talleyrand", "category": "Témoin"},
    {"id": "P3_15", "name": "Youssef Yaiche", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Pierre Daru", "category": "Témoin"},
    {"id": "P3_16", "name": "Yasmine Mahjoub", "trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Philippe-Paul de Ségur", "category": "Témoin"},

    # Cour 4 – L'affaire Nico Charcory (S1C4)
    {"id": "P4_01", "name": "Yasmine Fekih", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P4_02", "name": "Lyne Naouali", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P4_03", "name": "Sarah Zouiten", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P4_04", "name": "Kenza Smat", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P4_05", "name": "Linda Habassi", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P4_06", "name": "Mahdi Hazgui", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P4_07", "name": "Zeineb Ben Tanfous", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P4_08", "name": "Adam Bibi", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P4_09", "name": "Adam Kazdaghli", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Nico Charcory", "category": "Accusé"},
    {"id": "P4_10", "name": "Adam Feki", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Entropic Géant", "category": "Témoin / Proche"},
    {"id": "P4_11", "name": "Sofia Zouari", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Fabrice Mangefeu", "category": "Témoin"},
    {"id": "P4_12", "name": "Sarra Behia Khedher", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Zakaria Takis", "category": "Témoin"},
    {"id": "P4_13", "name": "Emna Chargui", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Celia Cigar-Albinos", "category": "Témoin / Proche"},
    {"id": "P4_14", "name": "Sarra Chaouach", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Cari Burgundi", "category": "Témoin / Proche"},
    {"id": "P4_15", "name": "Meriem Chargui", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Abdelaziz Snoussi", "category": "Témoin"},
    {"id": "P4_16", "name": "Selim Dargouth", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Laif Quebecfi", "category": "Témoin"},
    {"id": "P4_17", "name": "Hamza Maalej", "trial": "Cour 4 – L'affaire Nico Charcory (S1C4)", "role": "Paolo Morine", "category": "Témoin / Enquêteur"},

    # Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)
    {"id": "P5_01", "name": "Yassine Albouchi", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Juge", "category": "Rôle institutionnel"},
    {"id": "P5_02", "name": "Youssef Sellami", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Greffier", "category": "Rôle institutionnel"},
    {"id": "P5_03", "name": "Skander Fatnassi", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P5_04", "name": "Khalil Khelifi", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Procureur", "category": "Rôle institutionnel"},
    {"id": "P5_05", "name": "Yassine Ben Ammar", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P5_06", "name": "Idriss Zaafouri", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Avocat de la Défense", "category": "Rôle institutionnel"},
    {"id": "P5_07", "name": "Fares Bettaieb", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Jack Kevorkian", "category": "Accusé"},
    {"id": "P5_08", "name": "Farah Borgi", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Janet Adkins", "category": "Victime / Patiente"},
    {"id": "P5_09", "name": "Abdelaziz Ben Nacef", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Mary Anderson", "category": "Témoin / Proche"},
    {"id": "P5_10", "name": "Malek Lajnef", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Dr Janet Good", "category": "Témoin / Médecin"},
    {"id": "P5_11", "name": "Selima Khenissi", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Dr Michael Baden", "category": "Expert"},
    {"id": "P5_12", "name": "Ismail Ben Cheikh", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Thomas Miller", "category": "Témoin / Proche"},
    {"id": "P5_13", "name": "Ali Daoud", "trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Dr Jacob Appel", "category": "Expert"}
]

# ==============================================================================
# COMPTES SÉCURISÉS : BUREAU EXÉCUTIF (COEF 0.25, TOUTES COURS) & JUGES
# ==============================================================================
EVALUATOR_ACCOUNTS = {
    # Bureau exécutif (évalue toutes les cours avec coef faible = 0.25 par membre)
    "kais zarrad": {
        "display": "Kais Zarrad",
        "role_label": "Co-président — Bureau exécutif",
        "evaluator_type": "bureau",
        "coef": BUREAU_MEMBER_COEF,
        "assigned_trial": None,
        "pwd_hash": hash_password("PMF1-KZ-8492")
    },
    "adam chtourou": {
        "display": "Adam Chtourou",
        "role_label": "Co-président — Bureau exécutif",
        "evaluator_type": "bureau",
        "coef": BUREAU_MEMBER_COEF,
        "assigned_trial": None,
        "pwd_hash": hash_password("PMF1-AC-3719")
    },
    "nadia sfia": {
        "display": "Nadia Sfia",
        "role_label": "Professeure référente — Bureau exécutif",
        "evaluator_type": "bureau",
        "coef": BUREAU_MEMBER_COEF,
        "assigned_trial": None,
        "pwd_hash": hash_password("PMF1-NS-6184")
    },
    "amine ouerghi": {
        "display": "Amine Ouerghi",
        "role_label": "Secrétaire général — Bureau exécutif",
        "evaluator_type": "bureau",
        "coef": BUREAU_MEMBER_COEF,
        "assigned_trial": None,
        "pwd_hash": hash_password("PMF1-AO-5293")
    },

    # 11 Juges (évaluent leur cour avec le coefficient de la cour)
    "alyssa aicha farah": {
        "display": "Alyssa Aicha Farah",
        "role_label": "Juge — Cour 1",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 1 – L'affaire des viols de Mazan (S1C1)"],
        "assigned_trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)",
        "pwd_hash": hash_password("JUGE-AAF-5104")
    },
    "ilef cherif": {
        "display": "Ilef Cherif",
        "role_label": "Juge — Cour 1",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 1 – L'affaire des viols de Mazan (S1C1)"],
        "assigned_trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)",
        "pwd_hash": hash_password("JUGE-IC-6298")
    },
    "arij rdissi": {
        "display": "Arij Rdissi",
        "role_label": "Juge — Cour 1",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 1 – L'affaire des viols de Mazan (S1C1)"],
        "assigned_trial": "Cour 1 – L'affaire des viols de Mazan (S1C1)",
        "pwd_hash": hash_password("JUGE-AR-7341")
    },
    "lara": {
        "display": "Lara",
        "role_label": "Juge — Cour 2",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 2 – L'affaire Sacco Vanzetti (S1C2)"],
        "assigned_trial": "Cour 2 – L'affaire Sacco Vanzetti (S1C2)",
        "pwd_hash": hash_password("JUGE-LA-2856")
    },
    "chahd soussi": {
        "display": "Chahd Soussi",
        "role_label": "Juge — Cour 3",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 3 – L'affaire Napoléon Bonaparte (S1C3)"],
        "assigned_trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "pwd_hash": hash_password("JUGE-CS-9017")
    },
    "sarra hamida": {
        "display": "Sarra Hamida",
        "role_label": "Juge — Cour 3",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 3 – L'affaire Napoléon Bonaparte (S1C3)"],
        "assigned_trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "pwd_hash": hash_password("JUGE-SH-4482")
    },
    "selima mokrani": {
        "display": "Selima Mokrani",
        "role_label": "Juge — Cour 3",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 3 – L'affaire Napoléon Bonaparte (S1C3)"],
        "assigned_trial": "Cour 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "pwd_hash": hash_password("JUGE-SM-1639")
    },
    "yasmine fekih": {
        "display": "Yasmine Fekih",
        "role_label": "Juge — Cour 4",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 4 – L'affaire Nico Charcory (S1C4)"],
        "assigned_trial": "Cour 4 – L'affaire Nico Charcory (S1C4)",
        "pwd_hash": hash_password("JUGE-YF-8520")
    },
    "lyne naouali": {
        "display": "Lyne Naouali",
        "role_label": "Juge — Cour 4",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 4 – L'affaire Nico Charcory (S1C4)"],
        "assigned_trial": "Cour 4 – L'affaire Nico Charcory (S1C4)",
        "pwd_hash": hash_password("JUGE-LN-3974")
    },
    "sarah zouiten": {
        "display": "Sarah Zouiten",
        "role_label": "Juge — Cour 4",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 4 – L'affaire Nico Charcory (S1C4)"],
        "assigned_trial": "Cour 4 – L'affaire Nico Charcory (S1C4)",
        "pwd_hash": hash_password("JUGE-SZ-6715")
    },
    "yassine albouchi": {
        "display": "Yassine Albouchi",
        "role_label": "Juge — Cour 5",
        "evaluator_type": "judge",
        "coef": COURT_JUDGE_COEF["Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)"],
        "assigned_trial": "Cour 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "pwd_hash": hash_password("JUGE-YA-9248")
    },
}

# ==============================================================================
# PERSISTANCE DURABLE (FICHIER LOCAL + SYNCHRONISATION GITHUB API)
# ==============================================================================
DATA_FILE = "pmf1_private_evaluations.json"

def load_evaluations() -> list:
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

    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_evaluations(records: list) -> bool:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)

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

def compute_weighted_average(eval_list: list):
    if not eval_list:
        return None
    total_weight = sum(e["coef"] for e in eval_list)
    if total_weight == 0:
        return None
    weighted_sum = sum(e["avg_stars"] * e["coef"] for e in eval_list)
    return round(weighted_sum / total_weight, 2)

# ==============================================================================
# GESTION DE SESSION
# ==============================================================================
if "session_user" not in st.session_state:
    st.session_state.session_user = None

# ==============================================================================
# EN-TÊTE PRINCIPAL (SANS CLASSEMENT PUBLIC)
# ==============================================================================
st.markdown("""
    <div style="text-align: center; padding: 10px 0 22px 0;">
        <div class="gold-label">Le Barreau — Lycée Pierre Mendès France</div>
        <h1 style="font-size: 2.3rem; margin: 4px 0;">PMF 1.0 — Espace Évaluations & Feedbacks</h1>
        <p style="color: #A89F96; font-size: 0.95rem;">
            Accès confidentiel à vos feedbacks et votre moyenne calculée • Évaluation par le Jury et le Bureau exécutif
        </p>
    </div>
""", unsafe_allow_html=True)

# ==============================================================================
# ÉCRAN DE CONNEXION
# ==============================================================================
if st.session_state.session_user is None:
    col_l, col_c, col_r = st.columns([1, 2.2, 1])
    with col_c:
        tab_part, tab_staff = st.tabs(["🎓 Espace Participant", "🔐 Jury & Bureau Exécutif"])

        with tab_part:
            with st.form("participant_login"):
                st.markdown("#### Connexion Participant")
                st.caption("Saisissez simplement votre prénom puis votre nom pour consulter vos feedbacks et votre moyenne.")
                part_input = st.text_input("Prénom et Nom", placeholder="Ex: Yasmine Ben Ali")
                sub_part = st.form_submit_button("Accéder à mon espace", use_container_width=True)

                if sub_part:
                    norm = normalize_text(part_input)
                    matches = [p for p in PARTICIPANTS_DB if normalize_text(p["name"]) == norm]
                    if matches:
                        st.session_state.session_user = {
                            "type": "participant",
                            "name": matches[0]["name"],
                            "norm_name": norm,
                            "profiles": matches
                        }
                        st.rerun()
                    else:
                        st.error("Participant introuvable. Vérifiez votre prénom et nom ou contactez lebarreau@ert.tn.")

        with tab_staff:
            with st.form("staff_login"):
                st.markdown("#### Connexion Jury & Bureau Exécutif")
                st.caption("Réservé aux juges et aux membres du Bureau exécutif (co-présidence, professeure référente, secrétaire général).")
                staff_name = st.text_input("Prénom et Nom", placeholder="Ex: Kais Zarrad")
                staff_pwd = st.text_input("Mot de passe", type="password", placeholder="••••••••••••")
                sub_staff = st.form_submit_button("Connexion sécurisée", use_container_width=True)

                if sub_staff:
                    norm = normalize_text(staff_name)
                    acc = EVALUATOR_ACCOUNTS.get(norm)
                    if acc and verify_password(staff_pwd, acc["pwd_hash"]):
                        st.session_state.session_user = {
                            "type": "evaluator",
                            "name": acc["display"],
                            "norm_name": norm,
                            "role_label": acc["role_label"],
                            "evaluator_type": acc["evaluator_type"],
                            "coef": acc["coef"],
                            "assigned_trial": acc["assigned_trial"]
                        }
                        st.rerun()
                    else:
                        st.error("Identifiant ou mot de passe incorrect.")

# ==============================================================================
# ESPACE CONNECTÉ — PARTICIPANT (CONFIDENTIEL, SANS CLASSEMENT)
# ==============================================================================
elif st.session_state.session_user["type"] == "participant":
    user = st.session_state.session_user
    all_evals = load_evaluations()

    top1, top2 = st.columns([4, 1])
    with top1:
        st.markdown(f"""
            <div class="luxury-card" style="padding: 16px 20px; margin-bottom: 12px;">
                <span class="gold-badge">Espace Confidentiel Participant</span>
                <h3 style="margin: 8px 0 2px 0;">Bienvenue, {user['name']}</h3>
            </div>
        """, unsafe_allow_html=True)
    with top2:
        st.write("")
        if st.button("Déconnexion", use_container_width=True):
            st.session_state.session_user = None
            st.rerun()

    tab_mine, tab_profiles = st.tabs(["⭐ Mes Feedbacks & Ma Moyenne", "📜 Consulter les Profils"])

    with tab_mine:
        my_evals = [e for e in all_evals if normalize_text(e["target_name"]) == user["norm_name"]]
        avg_val = compute_weighted_average(my_evals)

        m1, m2, m3 = st.columns(3)
        with m1:
            st.metric("Ma Moyenne Pondérée", f"{avg_val} / 5" if avg_val is not None else "En attente")
        with m2:
            st.metric("Feedbacks reçus", len(my_evals))
        with m3:
            st.metric("Cour(s) assignée(s)", len(user["profiles"]))

        st.markdown("#### Mon affectation")
        for prof in user["profiles"]:
            st.markdown(f"""
                <div class="luxury-card" style="padding: 14px 18px;">
                    <div class="gold-label">{prof['trial']}</div>
                    <div style="font-size: 1.05rem; font-weight: 600; color: #E6D5C3;">{prof['role']}</div>
                    <div style="color: #A89F96; font-size: 0.88rem;">{prof['category']}</div>
                </div>
            """, unsafe_allow_html=True)

        st.markdown("#### Mes évaluations et feedbacks")
        if not my_evals:
            st.info("Vous n'avez pas encore reçu d'évaluation. Vos retours et votre moyenne apparaîtront ici dès leur publication.")
        else:
            for ev in reversed(my_evals):
                stars_str = "★" * int(round(ev["avg_stars"])) + "☆" * (5 - int(round(ev["avg_stars"])))
                source_tag = "Bureau exécutif (coef. 0,25)" if ev["evaluator_type"] == "bureau" else f"Jury de cour (coef. {ev['coef']})"
                criteria_line = " • ".join([f"{k}: {v}/5" for k, v in ev.get("scores", {}).items()])
                st.markdown(f"""
                    <div class="feedback-card">
                        <div style="display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px;">
                            <span class="gold-label">{source_tag} • {ev['target_trial']}</span>
                            <span style="color: #D4AF37; font-weight: 700;">{stars_str} ({ev['avg_stars']}/5)</span>
                        </div>
                        <div style="font-size: 0.84rem; color: #A89F96; margin-top: 2px;">
                            {criteria_line} • {ev['timestamp']}
                        </div>
                        <div style="margin-top: 8px; color: #F5F2EF; font-size: 0.95rem;">
                            {ev['comment'] if ev['comment'] else "<em>Aucun commentaire écrit.</em>"}
                        </div>
                    </div>
                """, unsafe_allow_html=True)

    with tab_profiles:
        st.markdown("#### Répertoire des profils (sans notes ni classements)")
        st.caption("Consultez les rôles et cours des autres participants.")
        trial_filter = st.selectbox("Filtrer par cour :", ["Toutes les cours"] + sorted({p["trial"] for p in PARTICIPANTS_DB}))
        name_filter = st.text_input("Rechercher un nom ou un rôle :", placeholder="Ex: Napoléon, Procureur, Mehdi...")

        shown = PARTICIPANTS_DB
        if trial_filter != "Toutes les cours":
            shown = [p for p in shown if p["trial"] == trial_filter]
        if name_filter.strip():
            q = normalize_text(name_filter)
            shown = [p for p in shown if q in normalize_text(p["name"]) or q in normalize_text(p["role"])]

        for p in shown:
            st.markdown(f"""
                <div class="luxury-card" style="padding: 12px 18px; margin-bottom: 10px;">
                    <strong style="color: #E6D5C3;">{p['name']}</strong>
                    <span style="color: #D4AF37;"> — {p['role']}</span>
                    <div style="color: #A89F96; font-size: 0.85rem;">{p['trial']} • {p['category']}</div>
                </div>
            """, unsafe_allow_html=True)

# ==============================================================================
# ESPACE CONNECTÉ — JURY & BUREAU EXÉCUTIF (SAISIE DES ÉTOILES & FEEDBACKS)
# ==============================================================================
else:
    user = st.session_state.session_user
    all_evals = load_evaluations()

    top1, top2 = st.columns([4, 1])
    with top1:
        scope_txt = "Toutes les cours (Coef. 0,25 / membre)" if user["evaluator_type"] == "bureau" else f"{user['assigned_trial']} (Coef. {user['coef']})"
        st.markdown(f"""
            <div class="luxury-card" style="padding: 16px 20px; margin-bottom: 12px;">
                <span class="gold-badge">{user['role_label']}</span>
                <h3 style="margin: 8px 0 2px 0;">Bienvenue, {user['name']}</h3>
                <span style="color: #A89F96; font-size: 0.88rem;">Périmètre d'évaluation : {scope_txt}</span>
            </div>
        """, unsafe_allow_html=True)
    with top2:
        st.write("")
        if st.button("Déconnexion", use_container_width=True):
            st.session_state.session_user = None
            st.rerun()

    st.markdown("### Noter un participant en étoiles & déposer un feedback")

    if user["evaluator_type"] == "bureau":
        trials_choices = sorted({p["trial"] for p in PARTICIPANTS_DB})
        selected_court = st.selectbox("Choisir la cour à évaluer :", trials_choices)
    else:
        selected_court = user["assigned_trial"]
        st.info(f"⚖️ **Cour assignée :** {selected_court} — Coefficient de cour : **{user['coef']}**")

    court_candidates = [p for p in PARTICIPANTS_DB if p["trial"] == selected_court]
    options_map = {f"{p['name']} — {p['role']} ({p['category']})": p for p in court_candidates}
    chosen_key = st.selectbox("Sélectionner le participant :", list(options_map.keys()))
    target = options_map[chosen_key]

    with st.form("eval_submission_form", clear_on_submit=True):
        st.markdown(f"**Participant évalué :** {target['name']} — *{target['role']}*")
        c1, c2 = st.columns(2)
        with c1:
            s_eloquence = st.slider("⭐ Éloquence & Prestance (1 à 5)", 1, 5, 4)
            s_argumentation = st.slider("⭐ Argumentation & Rigueur (1 à 5)", 1, 5, 4)
        with c2:
            s_role = st.slider("⭐ Maîtrise du rôle & du dossier (1 à 5)", 1, 5, 4)
            s_reactivite = st.slider("⭐ Réactivité & Répartie (1 à 5)", 1, 5, 4)

        avg_stars = round((s_eloquence + s_argumentation + s_role + s_reactivite) / 4, 2)
        comment = st.text_area(
            "Feedback pour le participant :",
            placeholder="Rédigez votre retour constructif (points forts et axes d'amélioration)..."
        )

        submitted = st.form_submit_button("Enregistrer l'évaluation ⭐", use_container_width=True)

        if submitted:
            record = {
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "evaluator": user["name"],
                "evaluator_role": user["role_label"],
                "evaluator_type": user["evaluator_type"],
                "coef": user["coef"],
                "target_id": target["id"],
                "target_name": target["name"],
                "target_role": target["role"],
                "target_trial": target["trial"],
                "scores": {
                    "Éloquence": s_eloquence,
                    "Argumentation": s_argumentation,
                    "Maîtrise du rôle": s_role,
                    "Réactivité": s_reactivite,
                },
                "avg_stars": avg_stars,
                "comment": comment.strip(),
            }
            all_evals = [
                e for e in all_evals
                if not (
                    normalize_text(e["evaluator"]) == user["norm_name"]
                    and e["target_id"] == target["id"]
                )
            ]
            all_evals.append(record)
            ok = save_evaluations(all_evals)
            if ok:
                st.success(f"Évaluation enregistrée pour **{target['name']}** ({avg_stars}/5).")
                st.rerun()
            else:
                st.warning("Enregistré localement (vérifiez GITHUB_TOKEN dans Streamlit Secrets pour la sauvegarde distante).")

    # Historique propre à l'évaluateur connecté uniquement
    my_sent = [e for e in all_evals if normalize_text(e["evaluator"]) == user["norm_name"]]
    if my_sent:
        st.markdown("#### Mes évaluations déjà enregistrées")
        for ev in reversed(my_sent):
            st.markdown(f"""
                <div class="feedback-card">
                    <strong>{ev['target_name']}</strong> ({ev['target_role']} • {ev['target_trial']}) —
                    <span style="color: #D4AF37; font-weight: 700;">{ev['avg_stars']}/5</span>
                    <div style="font-size: 0.82rem; color: #A89F96;">{ev['timestamp']}</div>
                    <div style="margin-top: 6px; font-size: 0.92rem;">{ev['comment'] if ev['comment'] else "<em>Sans commentaire.</em>"}</div>
                </div>
            """, unsafe_allow_html=True)

# ==============================================================================
# PIED DE PAGE
# ==============================================================================
st.markdown("""
    <div style="text-align: center; margin-top: 32px; padding-top: 16px; border-top: 1px solid #2C2420; color: #A89F96; font-size: 0.85rem;">
        PMF 1.0 • Le Barreau — Lycée Pierre Mendès France • Contact :
        <a href="mailto:lebarreau@ert.tn" style="color: #D4AF37; text-decoration: none;">lebarreau@ert.tn</a>
    </div>
""", unsafe_allow_html=True)
