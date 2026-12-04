from collections import Counter
import re
import unicodedata
import streamlit as st

# ==============================================================================
# CONFIGURATION DE LA PAGE
# ==============================================================================
st.set_page_config(
    page_title="PMFSUITS 1.0 — Portail des Rôles | Le Barreau PMF",
    page_icon="⚖️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# DESIGN CLAIR, LUMINEUX ET CONTRASTÉ
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: linear-gradient(160deg, #FFFDF9 0%, #F0F7FF 52%, #FDF8F3 100%) !important;
        color: #1E293B !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }

    [data-testid="stHeader"] {
        background: transparent !important;
    }

    [data-testid="block-container"] {
        padding-top: 2rem !important;
        padding-bottom: 2.5rem !important;
    }

    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        letter-spacing: 0.02em !important;
    }

    .hero-clear {
        background: linear-gradient(120deg, #E0F2FE 0%, #FEF3C7 52%, #FCE7F3 100%) !important;
        border: 2px solid #93C5FD !important;
        border-radius: 22px !important;
        padding: 28px 24px !important;
        text-align: center !important;
        color: #0F172A !important;
        margin-bottom: 22px !important;
        box-shadow: 0 10px 26px rgba(30, 58, 138, 0.08) !important;
    }

    .hero-clear h1 {
        color: #0F172A !important;
        font-size: 2.3rem !important;
        margin: 8px 0 6px 0 !important;
    }

    .clear-tag {
        display: inline-block;
        background: #FFFFFF;
        color: #1E3A8A;
        border: 1.5px solid #60A5FA;
        border-radius: 999px;
        padding: 4px 14px;
        font-size: 0.76rem;
        font-weight: 800;
        letter-spacing: 0.08em;
        text-transform: uppercase;
    }

    [data-testid="stForm"] {
        background: #FFFFFF !important;
        border: 2px solid #BFDBFE !important;
        border-radius: 18px !important;
        padding: 22px 24px !important;
        box-shadow: 0 8px 22px rgba(15, 23, 42, 0.05) !important;
        margin-bottom: 18px !important;
    }

    div[data-baseweb="input"] > div {
        background-color: #F8FAFC !important;
        border: 1.5px solid #93C5FD !important;
        border-radius: 12px !important;
    }

    div[data-baseweb="input"] input {
        color: #0F172A !important;
        font-weight: 600 !important;
    }

    .role-card {
        border-radius: 18px !important;
        padding: 22px 24px !important;
        margin-top: 14px !important;
        margin-bottom: 18px !important;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.07) !important;
    }

    .cat-pill {
        display: inline-block;
        padding: 5px 13px;
        border-radius: 999px;
        font-size: 0.76rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 10px;
    }

    .order-box {
        display: inline-block;
        margin-top: 6px;
        margin-bottom: 10px;
        padding: 7px 14px;
        border-radius: 10px;
        background: #FFFBEB;
        border: 1.5px solid #FCD34D;
        color: #92400E;
        font-weight: 700;
        font-size: 0.9rem;
    }

    .info-box {
        background: #FFFFFF;
        border-radius: 12px;
        padding: 13px 16px;
        margin-top: 10px;
        color: #1E293B;
        border: 1px solid #E2E8F0;
    }

    [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #2563EB 0%, #0284C7 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 10px 20px !important;
        font-size: 1rem !important;
    }

    [data-testid="stFormSubmitButton"] > button:hover {
        opacity: 0.94 !important;
    }

    .footer-clear {
        text-align: center;
        font-size: 0.84rem;
        color: #475569;
        margin-top: 26px;
        padding: 14px;
        background: rgba(255, 255, 255, 0.85);
        border-radius: 12px;
        border: 1px solid #E2E8F0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# NORMALISATION INSENSIBLE AUX MAJUSCULES, ACCENTS & ORDRE DES MOTS
# ==============================================================================
def normalize_words(text: str) -> Counter:
    cleaned = unicodedata.normalize("NFD", str(text))
    without_accents = "".join(
        ch for ch in cleaned if unicodedata.category(ch) != "Mn"
    )
    # Minuscules + séparation des mots (ignore tirets, apostrophes, ponctuation)
    words_only = re.sub(r"[^a-zA-Z0-9\s]", " ", without_accents.lower())
    # Tolérance légère sur les variantes orthographiques fréquentes (ex: fekih/feki, darghouth/dargouth)
    normalized_tokens = []
    for tok in words_only.split():
        t = tok.replace("h", "") if len(tok) > 1 else tok
        t = re.sub(r"([bcdfgjklmnpqrstvwxz])\1+", r"\1", t)
        if t:
            normalized_tokens.append(t)
    return Counter(normalized_tokens)


# ==============================================================================
# PALETTES CLAIRES ET DOUCES PAR PROCÈS
# ==============================================================================
PROCES_STYLES = {
    "Procès 1 – L'affaire des viols de Mazan (S1C1)": {
        "accent": "#9F1239",
        "card_bg": "linear-gradient(180deg, #FFF1F2 0%, #FFFFFF 100%)",
        "border": "#FECDD3",
        "badge_bg": "#FFE4E6",
        "badge_text": "#9F1239",
        "icon": "⚖️",
    },
    "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)": {
        "accent": "#1E40AF",
        "card_bg": "linear-gradient(180deg, #EFF6FF 0%, #FFFFFF 100%)",
        "border": "#BFDBFE",
        "badge_bg": "#DBEAFE",
        "badge_text": "#1E40AF",
        "icon": "🏛️",
    },
    "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)": {
        "accent": "#065F46",
        "card_bg": "linear-gradient(180deg, #ECFDF5 0%, #FFFFFF 100%)",
        "border": "#A7F3D0",
        "badge_bg": "#D1FAE5",
        "badge_text": "#065F46",
        "icon": "🦅",
    },
    "Procès 4 – L'affaire Nico Charcory (S1C4)": {
        "accent": "#9A3412",
        "card_bg": "linear-gradient(180deg, #FFF7ED 0%, #FFFFFF 100%)",
        "border": "#FED7AA",
        "badge_bg": "#FFEDD5",
        "badge_text": "#9A3412",
        "icon": "📜",
    },
    "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)": {
        "accent": "#5B21B6",
        "card_bg": "linear-gradient(180deg, #F5F3FF 0%, #FFFFFF 100%)",
        "border": "#DDD6FE",
        "badge_bg": "#EDE9FE",
        "badge_text": "#5B21B6",
        "icon": "🩺",
    },
}


# ==============================================================================
# BASE OFFICIELLE MISE À JOUR + ORDRE DE PASSAGE
# ==============================================================================
ASSIGNMENTS_DB = [
    # --- PROCÈS 1 : L'affaire des viols de Mazan (S1C1) ---
    {
        "eleve": "Alyssa Aicha Farah",
        "aliases": ["Farah Alyssa", "Alyssa Farah", "Aicha Farah"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Magistrat du siège — Co-préside l'audience, veille au déroulement des débats et délibère.",
    },
    {
        "eleve": "Ilef Cherif",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Magistrat du siège — Co-préside l'audience, interroge les parties et participe au délibéré.",
    },
    {
        "eleve": "Arij Rdissi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Magistrat du siège — Co-préside l'audience, veille à l'équité des débats et statue avec la cour.",
    },
    {
        "eleve": "Yasmine Ben Ali",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Authentifie les actes de la procédure et assure le suivi de l'audience.",
    },
    {
        "eleve": "Camillia Kanzari",
        "aliases": ["Camilia Kanzari"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Ministère public — Représente la société, soutient l'accusation et prononce le réquisitoire.",
    },
    {
        "eleve": "Eya Allouch",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Ministère public — Interroge les témoins et l'accusé et requiert la peine.",
    },
    {
        "eleve": "Yasmine Oudi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la défense de l'accusé et prononce la plaidoirie.",
    },
    {
        "eleve": "Mehdi Cherif",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la défense de l'accusé, contre-interroge et plaide devant la cour.",
    },
    {
        "eleve": "Sarra Sassi",
        "aliases": ["Sara Sassi"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Giselda Pelicourt",
        "categorie": "Personnage nominatif • Victime",
        "ordre_passage": "1er passage sur 8 (Victime)",
        "description": "Victime — Ouvre l'ordre de passage officiel de l'audience.",
    },
    {
        "eleve": "Alya Hadj Ali",
        "aliases": ["Alya Haj Ali"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Alyss Lefévrel",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "2e passage sur 8 (Ancienne collègue de l'accusé)",
        "description": "Ancienne collègue de l'accusé — Témoigne en 2e position.",
    },
    {
        "eleve": "Celia Menaa",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Joëllian Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "3e passage sur 8 (Frère de Dominik Pelicourt)",
        "description": "Frère de Dominik Pelicourt — Passe à la barre en 3e position.",
    },
    {
        "eleve": "Rimes Nahlaoui",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Ginetta Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "4e passage sur 8 (Demi-sœur de l'accusé principal)",
        "description": "Demi-sœur de l'accusé principal — Passe à la barre en 4e position.",
    },
    {
        "eleve": "Nour Jedidi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Carol-Ann Darianov",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "5e passage sur 8 (Fille du couple)",
        "description": "Fille du couple — Passe à la barre en 5e position.",
    },
    {
        "eleve": "Dina Mzoughi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Davy Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "6e passage sur 8 (Fils du couple)",
        "description": "Fils du couple — Passe à la barre en 6e position.",
    },
    {
        "eleve": "Jude Bouasker",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Florio Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "7e passage sur 8 (Fils du couple)",
        "description": "Fils du couple — Passe à la barre en 7e position.",
    },
    {
        "eleve": "Khadija Ben Haj Yahia",
        "aliases": ["Khadija Ben Hadj Yahia"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Dominik Pelicourt",
        "categorie": "Personnage nominatif • Accusé principal",
        "ordre_passage": "8e passage sur 8 — Dernier à passer (Accusé principal)",
        "description": "Accusé principal — Clôture l'ordre de passage de l'audience.",
    },

    # --- PROCÈS 2 : L'affaire Sacco et Vanzetti (S1C2) ---
    {
        "eleve": "Lara Ben Ezzeddine",
        "aliases": ["Lara"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Préside l'audience et dirige les débats.",
    },
    {
        "eleve": "Mayara Hamaoui",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure le suivi de la procédure et l'enregistrement de l'audience.",
    },
    {
        "eleve": "Sarra Bouraoui",
        "aliases": ["Sara Bouraoui"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Représente l'État et soutient l'accusation.",
    },
    {
        "eleve": "Fares Fitouri",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Représente l'État et prononce le réquisitoire.",
    },
    {
        "eleve": "Maya Aissa",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Défend les accusés et conteste les charges.",
    },
    {
        "eleve": "Selima Bouchoucha",
        "aliases": ["Salima Bouchoucha"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Défend les accusés et plaide devant la cour.",
    },
    {
        "eleve": "Selima Khenissi",
        "aliases": ["Salima Khenissi"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Celestino Madeiros",
        "categorie": "Personnage nominatif • Criminel / Témoin",
        "ordre_passage": "1er passage sur 9 (Criminel / Témoin)",
        "description": "Criminel / Témoin — Ouvre l'ordre de passage de l'audience.",
    },
    {
        "eleve": "Malek Lajnef",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "James Hamilton",
        "categorie": "Personnage nominatif • Expert",
        "ordre_passage": "2e passage sur 9 (Expert en balistique)",
        "description": "Expert en balistique — Passe à la barre en 2e position.",
    },
    {
        "eleve": "Moncef Taoufik Mzabi",
        "aliases": ["Moncef Mzabi", "Taoufik Mzabi"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Lewis Wade",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "3e passage sur 9 (Employé de l'usine)",
        "description": "Employé de l'usine — Passe à la barre en 3e position.",
    },
    {
        "eleve": "Mariem Baya Jeddi",
        "aliases": ["Mariem Jeddi", "Baya Jeddi"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Giuseppe Andrower",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "4e passage sur 9 (Employé du consulat d'Italie à Boston)",
        "description": "Employé du consulat d'Italie à Boston — Passe à la barre en 4e position.",
    },
    {
        "eleve": "Sarra Ben Jalel",
        "aliases": ["Sara Ben Jalel"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Shelley Neal",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "5e passage sur 9 (Commerçant)",
        "description": "Commerçant — Passe à la barre en 5e position.",
    },
    {
        "eleve": "Fares Ghali",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Placido Cappelletti",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "6e passage sur 9 (Client)",
        "description": "Client — Passe à la barre en 6e position.",
    },
    {
        "eleve": "Lydia Meddeb",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Capitaine William Proctor",
        "categorie": "Personnage nominatif • Témoin / Officier",
        "ordre_passage": "7e passage sur 9 (Officier de police)",
        "description": "Officier de police — Passe à la barre en 7e position.",
    },
    {
        "eleve": "Elyes Torjemane",
        "aliases": ["Elias Torjemane"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Nicola Sacco",
        "categorie": "Personnage nominatif • Accusé",
        "ordre_passage": "8e passage sur 9 — Avant-dernier (Accusé)",
        "description": "Accusé (cordonnier italien et militant anarchiste) — Passe en 8e position (avant-dernier).",
    },
    {
        "eleve": "Abdeljaoued Tesnime",
        "aliases": ["Tesnime Abdeljaoued"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Bartolomeo Vanzetti",
        "categorie": "Personnage nominatif • Accusé",
        "ordre_passage": "9e passage sur 9 — Dernier à passer (Accusé)",
        "description": "Accusé (marchand de poisson italien et militant anarchiste) — Clôture l'audience.",
    },

    # --- PROCÈS 3 : L'affaire Napoléon Bonaparte (S1C3) ---
    {
        "eleve": "Chahd Soussi",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Préside la Haute Cour et dirige les débats.",
    },
    {
        "eleve": "Sarra Hamida",
        "aliases": ["Sara Hamida"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Siège à la Haute Cour et participe au délibéré.",
    },
    {
        "eleve": "Selima Mokrani",
        "aliases": ["Salima Mokrani"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Siège à la Haute Cour et statue sur l'affaire.",
    },
    {
        "eleve": "Baya Haj Ali",
        "aliases": ["Baya Hadj Ali"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la rédaction des actes de la Haute Cour.",
    },
    {
        "eleve": "Sohane Wawrzynowski",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Soutient l'accusation d'État.",
    },
    {
        "eleve": "Yasmine Ben Rhouma",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Soutient l'accusation d'État et prononce le réquisitoire.",
    },
    {
        "eleve": "Myriam Abbes",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la défense de l'Empereur.",
    },
    {
        "eleve": "Yasmine Rahmouni",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la défense de Napoléon Bonaparte et plaide devant la Haute Cour.",
    },
    {
        "eleve": "Youssef Yaiche",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Pierre Daru",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "1er passage sur 8 (Homme d'État et administrateur)",
        "description": "Homme d'État et administrateur — Ouvre l'ordre de passage des témoins.",
    },
    {
        "eleve": "Yasmine Mahjoub",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Philippe-Paul de Ségur",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "2e passage sur 8 (Général et historien militaire)",
        "description": "Général et historien militaire — Passe à la barre en 2e position.",
    },
    {
        "eleve": "Lynda Mlaouhia",
        "aliases": ["Linda Mlaouhia"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Lazare Carnot",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "3e passage sur 8 (Homme politique et ancien ministre de la Guerre)",
        "description": "Homme politique et ancien ministre de la Guerre — Passe à la barre en 3e position.",
    },
    {
        "eleve": "Adam Kazdaghli",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Jean-Jacques-Régis de Cambacérès",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "4e passage sur 8 (Ancien deuxième consul)",
        "description": "Ancien deuxième consul — 4e passage sur 8 (Selim Mzabi figure également sur la ligne de passage).",
    },
    {
        "eleve": "Selim Mzabi",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Jean-Jacques-Régis de Cambacérès (Ordre de passage)",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "4e passage sur 8 (Ancien deuxième consul)",
        "description": "Indiqué en 4e position sur le tableau officiel d'ordre de passage du Procès 3.",
    },
    {
        "eleve": "Ahmed Kharrat",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Charles-Maurice de Talleyrand",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "5e passage sur 8 (Diplomate et ancien ministre des Affaires étrangères)",
        "description": "Diplomate et ancien ministre des Affaires étrangères — Passe en 5e position.",
    },
    {
        "eleve": "Inès Stella Daly",
        "aliases": ["Ines Daly", "Stella Daly"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Benjamin Constant",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "6e passage sur 8 (Homme politique et intellectuel libéral)",
        "description": "Homme politique et intellectuel libéral — Passe en 6e position.",
    },
    {
        "eleve": "Eya Haj Salem",
        "aliases": ["Eya Hadj Salem"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Madame de Staël",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "7e passage sur 8 (Écrivaine et intellectuelle)",
        "description": "Écrivaine et intellectuelle — Passe en 7e position.",
    },
    {
        "eleve": "Mehdi Zenkri",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Napoléon Bonaparte",
        "categorie": "Personnage nominatif • Accusé",
        "ordre_passage": "8e passage sur 8 — Dernier à passer (Accusé)",
        "description": "Accusé (Ancien Empereur des Français) — Clôture l'audience.",
    },

    # --- PROCÈS 4 : L'affaire Nico Charcory (S1C4) ---
    {
        "eleve": "Yasmine Fekih",
        "aliases": ["Yasmine Feki"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Préside le tribunal correctionnel et dirige les débats.",
    },
    {
        "eleve": "Lyne Naouali",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assesseur au tribunal correctionnel et participe au délibéré.",
    },
    {
        "eleve": "Sarah Zouiten",
        "aliases": ["Sarra Zouiten"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assesseur au tribunal correctionnel et statue avec le tribunal.",
    },
    {
        "eleve": "Kenza Smat",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure le suivi d'audience.",
    },
    {
        "eleve": "Linda Habassi",
        "aliases": ["Lynda Habassi"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Représente le PNF / Ministère public et soutient l'accusation.",
    },
    {
        "eleve": "Mahdi Hazgui",
        "aliases": ["Mehdi Hazgui"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Représente le PNF / Ministère public et prononce le réquisitoire.",
    },
    {
        "eleve": "Zeineb Ben Tanfous",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Défend les prévenus et plaide devant le tribunal.",
    },
    {
        "eleve": "Adam Bibi",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Défend les prévenus et conteste les poursuites.",
    },
    {
        "eleve": "Hamza Maalej",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Paolo Morine",
        "categorie": "Personnage nominatif • Enquêteur / Témoin",
        "ordre_passage": "1er passage sur 9 (Commandant de l'Office central OCLCIFF)",
        "description": "Commandant de l'Office central OCLCIFF — Ouvre l'ordre de passage.",
    },
    {
        "eleve": "Sofia Zouari",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Fabrice Mangefeu",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "2e passage sur 9 (Ancien ministre)",
        "description": "Ancien ministre — Passe à la barre en 2e position.",
    },
    {
        "eleve": "Adam Feki",
        "aliases": ["Adam Fekih"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Entropic Géant",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "3e passage sur 9 (Ancien bras droit de Nico Charcory)",
        "description": "Ancien bras droit de Nico Charcory — Passe en 3e position.",
    },
    {
        "eleve": "Emna Chargui",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Celia Cigar-Albinos",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "4e passage sur 9 (Ex-épouse de Charcory)",
        "description": "Ex-épouse de Charcory — Passe en 4e position.",
    },
    {
        "eleve": "Sarra Chaouach",
        "aliases": ["Sara Chaouach"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Cari Burgundi",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "5e passage sur 9 (Épouse de Charcory)",
        "description": "Épouse de Charcory — Passe en 5e position.",
    },
    {
        "eleve": "Meriem Chargui",
        "aliases": ["Mariem Chargui"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Abdelaziz Snoussi",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "6e passage sur 9 (Ancien bras droit de Kadhafi et chef des services secrets)",
        "description": "Ancien bras droit de Kadhafi et chef des services secrets — Passe en 6e position.",
    },
    {
        "eleve": "Selim Dargouth",
        "aliases": ["Selim Darghouth"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Laif Quebecfi",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "7e passage sur 9 (Fils cadet de Mouammar Kadhafi)",
        "description": "Fils cadet de Mouammar Kadhafi — Passe en 7e position.",
    },
    {
        "eleve": "Sarra Behia Khedher",
        "aliases": ["Behiasarra Khedher", "Behia Khedher", "Sarra Khedher"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Zakaria Takis",
        "categorie": "Personnage nominatif • Témoin",
        "ordre_passage": "8e passage sur 9 (Messager)",
        "description": "Messager — Passe en 8e position.",
    },
    {
        "eleve": "David Dakhila",
        "aliases": ["David"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Nico Charcory",
        "categorie": "Personnage nominatif • Accusé",
        "ordre_passage": "9e passage sur 9 — Dernier à passer (Accusé)",
        "description": "Accusé (Ex-président de la République française) — Clôture l'audience.",
    },

    # --- PROCÈS 5 : L'affaire du Dr Jack Kevorkian (S1C5) ---
    {
        "eleve": "Yassine Albouchi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Préside la cour, dirige les débats et rend le verdict.",
    },
    {
        "eleve": "Youssef Sellami",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure l'enregistrement des débats.",
    },
    {
        "eleve": "Skander Fatnassi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Représente l'État et soutient l'accusation.",
    },
    {
        "eleve": "Khalil Khelifi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Représente l'État et prononce le réquisitoire.",
    },
    {
        "eleve": "Abdelaziz Ben Nacef",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la défense du médecin.",
    },
    {
        "eleve": "Idriss Zaafouri",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "ordre_passage": None,
        "description": "Assure la défense du médecin et plaide devant la cour.",
    },
    {
        "eleve": "Ismail Ben Cheikh",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Thomas Miller",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "1er passage sur 7 (Frère d'un patient décédé)",
        "description": "Frère d'un patient décédé — Ouvre l'ordre de passage de l'audience.",
    },
    {
        "eleve": "Ali Daoud",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Dr Jacob Appel",
        "categorie": "Personnage nominatif • Expert",
        "ordre_passage": "2e passage sur 7 (Médecin, avocat et spécialiste de bioéthique)",
        "description": "Médecin, avocat et spécialiste de bioéthique — Passe en 2e position.",
    },
    {
        "eleve": "Yassine Ben Ammar",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Mary Anderson",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "ordre_passage": "3e passage sur 7 (Proche fictive d'un ancien patient)",
        "description": "Proche fictive d'un ancien patient — Passe en 3e position.",
    },
    {
        "eleve": "Ines Boussaidi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Dr Janet Good",
        "categorie": "Personnage nominatif • Médecin / Témoin",
        "ordre_passage": "4e passage sur 7 (Médecin)",
        "description": "Médecin — Passe en 4e position.",
    },
    {
        "eleve": "Ines Ammar",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Dr Michael Baden",
        "categorie": "Personnage nominatif • Expert",
        "ordre_passage": "5e passage sur 7 (Médecin légiste américain / Expert)",
        "description": "Médecin légiste américain / Expert — Passe en 5e position.",
    },
    {
        "eleve": "Farah Borgi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Janet Adkins",
        "categorie": "Personnage nominatif • Patiente",
        "ordre_passage": "6e passage sur 7 (Patiente américaine)",
        "description": "Patiente américaine — Passe en 6e position.",
    },
    {
        "eleve": "Fares Bettaieb",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Jack Kevorkian",
        "categorie": "Personnage nominatif • Accusé",
        "ordre_passage": "7e passage sur 7 — Dernier à passer (Accusé)",
        "description": "Accusé (Médecin et pathologiste américain) — Clôture l'audience.",
    },
]


def find_assignments(query: str) -> list[dict]:
    query_words = normalize_words(query)
    if not query_words or sum(query_words.values()) < 1:
        return []

    matches = []
    for entry in ASSIGNMENTS_DB:
        candidate_names = [entry["eleve"]] + entry.get("aliases", [])
        for cname in candidate_names:
            if normalize_words(cname) == query_words:
                matches.append(entry)
                break

    return matches


# ==============================================================================
# INTERFACE UTILISATEUR — PORTAIL CLAIR PMFSUITS 1.0
# ==============================================================================
st.markdown(
    """
    <div class="hero-clear">
        <span class="clear-tag">Le Barreau PMF • Liste Officielle Mise à Jour</span>
        <h1>PMFSUITS 1.0</h1>
        <p style="margin: 6px 0 0 0; font-size: 1rem; color: #334155; font-weight: 500;">
            Renseigne ton nom et ton prénom dans n'importe quel ordre pour découvrir ton rôle et ton ordre de passage
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.form("lookup_form", clear_on_submit=False):
    st.markdown("### 🔎 Rechercher mon rôle")
    user_input = st.text_input(
        "Nom et Prénom :",
        placeholder="Ex : Ines Ammar ou Ammar Ines (majuscules ou minuscules)",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button("Afficher mon rôle", use_container_width=True)

if submitted:
    if not user_input.strip():
        st.warning("Merci d'entrer ton nom et ton prénom.")
    else:
        results = find_assignments(user_input)
        if not results:
            st.error(
                "Aucun rôle trouvé pour cette saisie. Vérifie l'orthographe de ton "
                "prénom et de ton nom (quel que soit l'ordre ou la casse) ou contacte "
                "le bureau du Barreau PMF."
            )
        else:
            if len(results) > 1:
                st.info(
                    f"✨ **{results[0]['eleve']}** apparaît sur **{len(results)} entrées** "
                    "de la répartition officielle :"
                )

            for item in results:
                style = PROCES_STYLES.get(
                    item["proces"],
                    {
                        "accent": "#1E40AF",
                        "card_bg": "linear-gradient(180deg, #EFF6FF 0%, #FFFFFF 100%)",
                        "border": "#BFDBFE",
                        "badge_bg": "#DBEAFE",
                        "badge_text": "#1E40AF",
                        "icon": "⚖️",
                    },
                )
                if item.get("ordre_passage"):
                    order_html = (
                        f'<div class="order-box">🎙️ Ordre de passage : {item["ordre_passage"]}</div>'
                    )
                else:
                    order_html = (
                        '<div class="order-box" style="background:#F1F5F9; border-color:#CBD5E1; color:#334155;">'
                        '🏛️ Ordre de passage : non applicable (rôle institutionnel présent sur l\'audience)'
                        '</div>'
                    )

                st.markdown(
                    f"""
                    <div class="role-card" style="background: {style['card_bg']}; border: 2px solid {style['border']}; border-top: 6px solid {style['accent']};">
                        <span class="cat-pill" style="background-color: {style['badge_bg']}; color: {style['badge_text']};">
                            {style['icon']} {item['categorie']}
                        </span>
                        <div style="font-size: 0.94rem; font-weight: 600; color: #475569; margin-bottom: 4px;">
                            Participant(e) : <strong style="color: #0F172A;">{item['eleve']}</strong>
                        </div>
                        <h2 style="color: {style['accent']} !important; margin: 6px 0 8px 0; font-size: 1.8rem;">
                            {item['role']}
                        </h2>
                        <div style="font-size: 1.02rem; font-weight: 700; color: #0F172A; margin-bottom: 6px;">
                            📁 {item['proces']}
                        </div>
                        {order_html}
                        <div class="info-box" style="border-left: 4px solid {style['accent']};">
                            <strong>Rôle & précision :</strong><br/>
                            {item['description']}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.markdown(
    """
    <div class="footer-clear">
        <strong>Le Barreau PMF</strong> — Lycée Pierre Mendès France • Consultation individuelle
    </div>
    """,
    unsafe_allow_html=True,
)
