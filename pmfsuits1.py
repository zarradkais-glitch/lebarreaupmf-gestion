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
# CSS RENFORCÉ (OVERRIDE COMPLET DU THÈME STREAMLIT)
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
        background: linear-gradient(135deg, #FFF8EB 0%, #FDE8E8 35%, #E0E7FF 70%, #DCFCE7 100%) !important;
        color: #0F172A !important;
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
        letter-spacing: 0.03em !important;
    }

    .hero-suits {
        background: linear-gradient(125deg, #1E1B4B 0%, #1D4ED8 45%, #BE123C 82%, #D97706 100%) !important;
        border: 2.5px solid #FBBF24 !important;
        border-radius: 22px !important;
        padding: 30px 26px !important;
        text-align: center !important;
        color: #FFFFFF !important;
        margin-bottom: 22px !important;
        box-shadow: 0 16px 36px rgba(30, 27, 75, 0.25) !important;
    }

    .hero-suits h1 {
        color: #FFFFFF !important;
        font-size: 2.35rem !important;
        margin: 10px 0 6px 0 !important;
        text-shadow: 0 2px 10px rgba(0, 0, 0, 0.25);
    }

    .gold-badge {
        display: inline-block;
        background: rgba(251, 191, 36, 0.25);
        color: #FEF08A;
        border: 1.5px solid #FBBF24;
        border-radius: 999px;
        padding: 5px 16px;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }

    [data-testid="stForm"] {
        background: linear-gradient(180deg, #FFFFFF 0%, #FFFBEB 100%) !important;
        border: 2px solid #F59E0B !important;
        border-radius: 18px !important;
        padding: 22px 24px !important;
        box-shadow: 0 10px 26px rgba(217, 119, 6, 0.12) !important;
        margin-bottom: 18px !important;
    }

    div[data-baseweb="input"] > div {
        background-color: #FFFFFF !important;
        border: 2px solid #93C5FD !important;
        border-radius: 12px !important;
        color: #0F172A !important;
    }

    div[data-baseweb="input"] input {
        color: #0F172A !important;
        font-weight: 600 !important;
    }

    .role-card {
        border-radius: 20px !important;
        padding: 24px 26px !important;
        margin-top: 14px !important;
        margin-bottom: 18px !important;
        box-shadow: 0 14px 32px rgba(15, 23, 42, 0.13) !important;
    }

    .cat-pill {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 800;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 10px;
    }

    .info-strip {
        background: rgba(255, 255, 255, 0.88);
        border-radius: 12px;
        padding: 14px 16px;
        margin-top: 12px;
        color: #1E293B;
    }

    [data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(135deg, #1D4ED8 0%, #BE123C 55%, #D97706 100%) !important;
        color: #FFFFFF !important;
        border: 1.5px solid #FDE68A !important;
        border-radius: 12px !important;
        font-weight: 800 !important;
        padding: 11px 22px !important;
        font-size: 1.02rem !important;
        letter-spacing: 0.03em !important;
    }

    [data-testid="stFormSubmitButton"] > button:hover {
        opacity: 0.93 !important;
        transform: translateY(-1px);
    }

    .footer-barreau {
        text-align: center;
        font-size: 0.84rem;
        color: #1E293B;
        margin-top: 28px;
        padding: 14px;
        background: rgba(255, 255, 255, 0.75);
        border-radius: 12px;
        border: 1px solid #CBD5E1;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# NORMALISATION & RECHERCHE INDÉPENDANTE DE L'ORDRE DES MOTS
# ==============================================================================
def normalize_words(text: str) -> Counter:
    cleaned = unicodedata.normalize("NFD", str(text))
    without_accents = "".join(
        ch for ch in cleaned if unicodedata.category(ch) != "Mn"
    )
    # Remplace tirets, apostrophes et ponctuations par des espaces
    alpha_only = re.sub(r"[^a-zA-Z0-9\s]", " ", without_accents.lower())
    # Supprime les 'h' muets et réduit les consonnes doubles (ex: darghouth -> dargout, fekih -> feki)
    no_h = alpha_only.replace("h", "")
    reduced = re.sub(r"([bcdfgjklmnpqrstvwxz])\1+", r"\1", no_h)
    words = [w for w in reduced.split() if w]
    return Counter(words)


# ==============================================================================
# PALETTES VIVES PAR PROCÈS
# ==============================================================================
PROCES_STYLES = {
    "Procès 1 – L'affaire des viols de Mazan (S1C1)": {
        "accent": "#BE123C",
        "card_bg": "linear-gradient(135deg, #FFE4E6 0%, #FFF1F2 50%, #FFFFFF 100%)",
        "border": "#FB7185",
        "badge_bg": "#BE123C",
        "badge_text": "#FFFFFF",
        "icon": "⚖️",
    },
    "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)": {
        "accent": "#1D4ED8",
        "card_bg": "linear-gradient(135deg, #DBEAFE 0%, #EFF6FF 50%, #FFFFFF 100%)",
        "border": "#60A5FA",
        "badge_bg": "#1D4ED8",
        "badge_text": "#FFFFFF",
        "icon": "🏛️",
    },
    "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)": {
        "accent": "#047857",
        "card_bg": "linear-gradient(135deg, #D1FAE5 0%, #ECFDF5 50%, #FFFFFF 100%)",
        "border": "#34D399",
        "badge_bg": "#047857",
        "badge_text": "#FFFFFF",
        "icon": "🦅",
    },
    "Procès 4 – L'affaire Nico Charcory (S1C4)": {
        "accent": "#C2410C",
        "card_bg": "linear-gradient(135deg, #FFEDD5 0%, #FFF7ED 50%, #FFFFFF 100%)",
        "border": "#FB923C",
        "badge_bg": "#C2410C",
        "badge_text": "#FFFFFF",
        "icon": "📜",
    },
    "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)": {
        "accent": "#6D28D9",
        "card_bg": "linear-gradient(135deg, #EDE9FE 0%, #F5F3FF 50%, #FFFFFF 100%)",
        "border": "#A78BFA",
        "badge_bg": "#6D28D9",
        "badge_text": "#FFFFFF",
        "icon": "🩺",
    },
}


# ==============================================================================
# BASE OFFICIELLE DES ATTRIBUTIONS — PMFSUITS 1.0 (5 PROCÈS)
# ==============================================================================
ASSIGNMENTS_DB = [
    # --- PROCÈS 1 : L'affaire des viols de Mazan (S1C1) ---
    {
        "eleve": "Alyssa Aicha Farah",
        "aliases": ["Farah Alyssa", "Alyssa Farah", "Aicha Farah"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Magistrat du siège — Co-préside l'audience, veille au bon déroulement des débats et délibère sur le verdict.",
    },
    {
        "eleve": "Ilef Cherif",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Magistrat du siège — Co-préside l'audience, interroge les parties et participe au délibéré.",
    },
    {
        "eleve": "Arij Rdissi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Magistrat du siège — Co-préside l'audience, veille à l'équité des débats et statue avec la cour.",
    },
    {
        "eleve": "Yasmine Ben Ali",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "description": "Authentifie les actes de la procédure, consigne le déroulement des débats et assiste la cour.",
    },
    {
        "eleve": "Camillia Kanzari",
        "aliases": ["Camilia Kanzari"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Ministère public — Représente la société, soutient l'accusation et prononce le réquisitoire.",
    },
    {
        "eleve": "Eya Allouch",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Ministère public — Représente la société, interroge l'accusé et les témoins, et requiert la peine.",
    },
    {
        "eleve": "Yasmine Oudi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Assure la défense de l'accusé, veille au respect des droits de la défense et prononce la plaidoirie.",
    },
    {
        "eleve": "Mehdi Cherif",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Assure la défense de l'accusé, contre-interroge les témoins et plaide devant la cour.",
    },
    {
        "eleve": "Khadija Ben Haj Yahia",
        "aliases": ["Khadija Ben Hadj Yahia"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Dominik Pelicourt",
        "categorie": "Personnage nominatif • Accusé principal",
        "description": "Accusé principal au cœur du dossier S1C1.",
    },
    {
        "eleve": "Sarra Sassi",
        "aliases": ["Sara Sassi"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Giselda Pelicourt",
        "categorie": "Personnage nominatif • Victime",
        "description": "Victime et partie civile principale dans l'affaire.",
    },
    {
        "eleve": "Nour Jedidi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Carol-Ann Darianov",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Fille du couple Pelicourt — Témoigne sur les répercussions familiales et l'affaire.",
    },
    {
        "eleve": "Dina Mzoughi",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Davy Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Fils du couple Pelicourt — Témoigne à la barre.",
    },
    {
        "eleve": "Jude Bouasker",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Florio Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Fils du couple Pelicourt — Témoigne à la barre.",
    },
    {
        "eleve": "Celia Menaa",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Joëllian Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Frère de Dominik Pelicourt — Témoigne sur le passé et la personnalité de l'accusé.",
    },
    {
        "eleve": "Rimes Nahlaoui",
        "aliases": [],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Ginetta Pelicourt",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Demi-sœur de l'accusé principal — Témoigne à l'audience.",
    },
    {
        "eleve": "Alya Hadj Ali",
        "aliases": ["Alya Haj Ali"],
        "proces": "Procès 1 – L'affaire des viols de Mazan (S1C1)",
        "role": "Alyss Lefévrel",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Ancienne collègue de l'accusé — Apporte son témoignage sur son comportement professionnel.",
    },

    # --- PROCÈS 2 : L'affaire Sacco et Vanzetti (S1C2) ---
    {
        "eleve": "Lara Ben Ezzeddine",
        "aliases": ["Lara"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Préside l'audience, dirige les débats et veille au respect de la procédure.",
    },
    {
        "eleve": "Mayara Hamaoui",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "description": "Assure le suivi de la procédure et l'enregistrement officiel de l'audience.",
    },
    {
        "eleve": "Sarra Bouraoui",
        "aliases": ["Sara Bouraoui"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Représente l'État et soutient l'accusation contre Nicola Sacco et Bartolomeo Vanzetti.",
    },
    {
        "eleve": "Fares Fitouri",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Représente l'État, mène l'accusation et prononce le réquisitoire.",
    },
    {
        "eleve": "Maya Aissa",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Défend les accusés Sacco et Vanzetti et conteste les preuves à charge.",
    },
    {
        "eleve": "Selima Bouchoucha",
        "aliases": ["Salima Bouchoucha"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Défend les accusés, interroge les témoins et plaide l'acquittement.",
    },
    {
        "eleve": "Elyes Torjemane",
        "aliases": ["Elias Torjemane"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Nicola Sacco",
        "categorie": "Personnage nominatif • Accusé",
        "description": "Accusé — Cordonnier italien et militant anarchiste.",
    },
    {
        "eleve": "Abdeljaoued Tesnime",
        "aliases": ["Tesnime Abdeljaoued"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Bartolomeo Vanzetti",
        "categorie": "Personnage nominatif • Accusé",
        "description": "Accusé — Marchand de poisson italien et militant anarchiste.",
    },
    {
        "eleve": "Moncef Taoufik Mzabi",
        "aliases": ["Moncef Mzabi", "Taoufik Mzabi"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Lewis Wade",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Employé de l'usine — Témoin oculaire appelé à la barre.",
    },
    {
        "eleve": "Lydia Meddeb",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Capitaine William Proctor",
        "categorie": "Personnage nominatif • Témoin / Officier",
        "description": "Officier de police — Témoigne sur l'enquête et les constatations.",
    },
    {
        "eleve": "Sarra Ben Jalel",
        "aliases": ["Sara Ben Jalel"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Shelley Neal",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Commerçant — Témoin des faits survenus le jour du braquage.",
    },
    {
        "eleve": "Mariem Baya Jeddi",
        "aliases": ["Mariem Jeddi", "Baya Jeddi"],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Giuseppe Andrower",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Employé du consulat d'Italie à Boston — Témoigne en faveur de l'alibi de Sacco.",
    },
    {
        "eleve": "Fares Ghali",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Placido Cappelletti",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Client — Témoin cité lors de l'audience.",
    },
    {
        "eleve": "Ines Ammar",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "Celestino Madeiros",
        "categorie": "Personnage nominatif • Criminel / Témoin",
        "description": "Criminel / Témoin dont les aveux rebattent les cartes de l'affaire.",
    },
    {
        "eleve": "Ines Boussaidi",
        "aliases": [],
        "proces": "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)",
        "role": "James Hamilton",
        "categorie": "Personnage nominatif • Expert",
        "description": "Expert en balistique — Analyse les douilles et l'arme attribuée à Sacco.",
    },

    # --- PROCÈS 3 : L'affaire Napoléon Bonaparte (S1C3) ---
    {
        "eleve": "Chahd Soussi",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Préside la Haute Cour et dirige les débats historiques et juridiques.",
    },
    {
        "eleve": "Sarra Hamida",
        "aliases": ["Sara Hamida"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Siège à la Haute Cour, interroge l'accusé et les témoins, et délibère.",
    },
    {
        "eleve": "Selima Mokrani",
        "aliases": ["Salima Mokrani"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Siège à la Haute Cour et statue sur la responsabilité de l'Empereur.",
    },
    {
        "eleve": "Baya Haj Ali",
        "aliases": ["Baya Hadj Ali"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "description": "Assure la rédaction des actes et le suivi formel de la Haute Cour.",
    },
    {
        "eleve": "Sohane Wawrzynowski",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Soutient l'accusation d'État contre Napoléon Bonaparte.",
    },
    {
        "eleve": "Lynda Mlaouhia",
        "aliases": ["Linda Mlaouhia"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Soutient l'accusation d'État et prononce le réquisitoire.",
    },
    {
        "eleve": "Myriam Abbes",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Assure la défense de l'Empereur devant la Haute Cour.",
    },
    {
        "eleve": "Yasmine Rahmouni",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Assure la défense de Napoléon Bonaparte et plaide son héritage.",
    },
    {
        "eleve": "Mehdi Zenkri",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Napoléon Bonaparte",
        "categorie": "Personnage nominatif • Accusé",
        "description": "Accusé — Ancien Empereur des Français.",
    },
    {
        "eleve": "Eya Haj Salem",
        "aliases": ["Eya Hadj Salem"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Madame de Staël",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Écrivaine et intellectuelle — Critique majeure du régime impérial.",
    },
    {
        "eleve": "Yasmine Ben Rhouma",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Lazare Carnot",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Homme politique et ancien ministre de la Guerre.",
    },
    {
        "eleve": "Inès Stella Daly",
        "aliases": ["Ines Daly", "Stella Daly"],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Benjamin Constant",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Homme politique et intellectuel libéral.",
    },
    {
        "eleve": "Adam Kazdaghli",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Jean-Jacques-Régis de Cambacérès",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Ancien deuxième consul et archichancelier de l'Empire.",
    },
    {
        "eleve": "Ahmed Kharrat",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Charles-Maurice de Talleyrand",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Diplomate et ancien ministre des Affaires étrangères.",
    },
    {
        "eleve": "Youssef Yaiche",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Pierre Daru",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Homme d'État et administrateur de l'Empire.",
    },
    {
        "eleve": "Yasmine Mahjoub",
        "aliases": [],
        "proces": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)",
        "role": "Philippe-Paul de Ségur",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Général et historien militaire des campagnes napoléoniennes.",
    },

    # --- PROCÈS 4 : L'affaire Nico Charcory (S1C4) ---
    {
        "eleve": "Yasmine Fekih",
        "aliases": ["Yasmine Feki"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Préside le tribunal correctionnel et dirige l'instruction à l'audience.",
    },
    {
        "eleve": "Lyne Naouali",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Assesseur au tribunal correctionnel — Interroge les prévenus et délibère.",
    },
    {
        "eleve": "Sarah Zouiten",
        "aliases": ["Sarra Zouiten"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Assesseur au tribunal correctionnel — Participe aux débats et au jugement.",
    },
    {
        "eleve": "Kenza Smat",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "description": "Assure le suivi d'audience et la tenue du plumitif.",
    },
    {
        "eleve": "Linda Habassi",
        "aliases": ["Lynda Habassi"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Représente le PNF / Ministère public et soutient l'accusation.",
    },
    {
        "eleve": "Mahdi Hazgui",
        "aliases": ["Mehdi Hazgui"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Représente le PNF / Ministère public et prononce le réquisitoire.",
    },
    {
        "eleve": "Zeineb Ben Tanfous",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Défend les prévenus et plaide la relaxe devant le tribunal.",
    },
    {
        "eleve": "Adam Bibi",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Défend les prévenus et conteste les charges financières.",
    },
    {
        "eleve": "Adam Kazdaghli",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Nico Charcory",
        "categorie": "Personnage nominatif • Accusé",
        "description": "Accusé — Ex-président de la République française.",
    },
    {
        "eleve": "Adam Feki",
        "aliases": ["Adam Fekih"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Entropic Géant",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Ancien bras droit de Nico Charcory.",
    },
    {
        "eleve": "Sofia Zouari",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Fabrice Mangefeu",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Ancien ministre cité dans l'affaire.",
    },
    {
        "eleve": "Sarra Behia Khedher",
        "aliases": ["Behiasarra Khedher", "Behia Khedher", "Sarra Khedher"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Zakaria Takis",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Messager — Intermédiaire clé au cœur du dossier.",
    },
    {
        "eleve": "Emna Chargui",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Celia Cigar-Albinos",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Ex-épouse de Charcory.",
    },
    {
        "eleve": "Sarra Chaouach",
        "aliases": ["Sara Chaouach"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Cari Burgundi",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Épouse de Charcory.",
    },
    {
        "eleve": "Meriem Chargui",
        "aliases": ["Mariem Chargui"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Abdelaziz Snoussi",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Ancien bras droit de Kadhafi et chef des services secrets.",
    },
    {
        "eleve": "Selim Dargouth",
        "aliases": ["Selim Darghouth"],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Laif Quebecfi",
        "categorie": "Personnage nominatif • Témoin",
        "description": "Fils cadet de Mouammar Kadhafi.",
    },
    {
        "eleve": "Hamza Maalej",
        "aliases": [],
        "proces": "Procès 4 – L'affaire Nico Charcory (S1C4)",
        "role": "Paolo Morine",
        "categorie": "Personnage nominatif • Enquêteur / Témoin",
        "description": "Commandant de l'Office central (OCLCIFF).",
    },

    # --- PROCÈS 5 : L'affaire du Dr Jack Kevorkian (S1C5) ---
    {
        "eleve": "Yassine Albouchi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Juge",
        "categorie": "Rôle institutionnel",
        "description": "Préside la cour, dirige les débats sur les enjeux juridiques et éthiques, et rend le verdict.",
    },
    {
        "eleve": "Youssef Sellami",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Greffier",
        "categorie": "Rôle institutionnel",
        "description": "Assure l'enregistrement des débats et la régularité de l'audience.",
    },
    {
        "eleve": "Skander Fatnassi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Représente l'État et soutient l'accusation.",
    },
    {
        "eleve": "Khalil Khelifi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Procureur",
        "categorie": "Rôle institutionnel",
        "description": "Représente l'État et prononce le réquisitoire.",
    },
    {
        "eleve": "Yassine Ben Ammar",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Assure la défense du Dr Jack Kevorkian.",
    },
    {
        "eleve": "Idriss Zaafouri",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Avocat de la Défense",
        "categorie": "Rôle institutionnel",
        "description": "Assure la défense du médecin et plaide la liberté et la dignité des patients.",
    },
    {
        "eleve": "Fares Bettaieb",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Jack Kevorkian",
        "categorie": "Personnage nominatif • Accusé",
        "description": "Accusé — Médecin et pathologiste américain.",
    },
    {
        "eleve": "Farah Borgi",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Janet Adkins",
        "categorie": "Personnage nominatif • Patiente",
        "description": "Patiente américaine au centre du dossier médical et éthique.",
    },
    {
        "eleve": "Abdelaziz Ben Nacef",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Mary Anderson",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Proche fictive d'un ancien patient — Témoigne à l'audience.",
    },
    {
        "eleve": "Malek Lajnef",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Dr Janet Good",
        "categorie": "Personnage nominatif • Médecin / Témoin",
        "description": "Médecin — Apporte son éclairage médical et humain.",
    },
    {
        "eleve": "Selima Khenissi",
        "aliases": ["Salima Khenissi"],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Dr Michael Baden",
        "categorie": "Personnage nominatif • Expert",
        "description": "Médecin légiste américain / Expert — Présente les constatations médico-légales.",
    },
    {
        "eleve": "Ismail Ben Cheikh",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Thomas Miller",
        "categorie": "Personnage nominatif • Proche / Témoin",
        "description": "Frère d'un patient décédé — Témoigne devant la cour.",
    },
    {
        "eleve": "Ali Daoud",
        "aliases": [],
        "proces": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)",
        "role": "Dr Jacob Appel",
        "categorie": "Personnage nominatif • Expert",
        "description": "Médecin, avocat et spécialiste de bioéthique.",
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
# INTERFACE UTILISATEUR — PORTAIL D'ATTRIBUTION PMFSUITS 1.0
# ==============================================================================
st.markdown(
    """
    <div class="hero-suits">
        <span class="gold-badge">Le Barreau PMF • Édition Officielle</span>
        <h1>PMFSUITS 1.0</h1>
        <p style="margin: 6px 0 0 0; font-size: 1.02rem; color: #FEF3C7; font-weight: 500;">
            Portail confidentiel de consultation des rôles et des procès assignés
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

with st.form("lookup_form", clear_on_submit=False):
    st.markdown("### 🔎 Consulter ma convocation")
    st.write(
        "Entre ton **Prénom et ton Nom** ou ton **Nom et ton Prénom** dans n'importe "
        "quel ordre pour découvrir ton procès et ton rôle."
    )
    user_input = st.text_input(
        "Nom et Prénom :",
        placeholder="Ex : Mayara Hamaoui • Hamaoui Mayara • Ben Haj Yahia Khadija",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button("Découvrir mon rôle", use_container_width=True)

if submitted:
    if not user_input.strip():
        st.warning("Veuillez saisir votre nom et votre prénom avant de valider.")
    else:
        results = find_assignments(user_input)
        if not results:
            st.error(
                "Aucun rôle trouvé pour cette saisie. Vérifie l'orthographe de ton "
                "prénom et de ton nom (dans n'importe quel ordre) ou rapproche-toi du "
                "bureau du Barreau PMF."
            )
        else:
            if len(results) > 1:
                st.info(
                    f"✨ Félicitations **{results[0]['eleve']}**, tu es mobilisé(e) sur "
                    f"**{len(results)} procès** !"
                )

            for item in results:
                style = PROCES_STYLES.get(
                    item["proces"],
                    {
                        "accent": "#1D4ED8",
                        "card_bg": "linear-gradient(135deg, #DBEAFE 0%, #FFFFFF 100%)",
                        "border": "#60A5FA",
                        "badge_bg": "#1D4ED8",
                        "badge_text": "#FFFFFF",
                        "icon": "⚖️",
                    },
                )
                st.markdown(
                    f"""
                    <div class="role-card" style="background: {style['card_bg']}; border: 2px solid {style['border']}; border-top: 7px solid {style['accent']};">
                        <span class="cat-pill" style="background-color: {style['badge_bg']}; color: {style['badge_text']};">
                            {style['icon']} {item['categorie']}
                        </span>
                        <div style="font-size: 0.94rem; font-weight: 600; color: #334155; margin-bottom: 4px;">
                            Participant(e) : <strong style="color: #0F172A;">{item['eleve']}</strong>
                        </div>
                        <h2 style="color: {style['accent']} !important; margin: 6px 0 8px 0; font-size: 1.85rem;">
                            {item['role']}
                        </h2>
                        <div style="font-size: 1.04rem; font-weight: 700; color: #0F172A; margin-bottom: 10px;">
                            📁 {item['proces']}
                        </div>
                        <div class="info-strip" style="border-left: 5px solid {style['accent']};">
                            <strong>Mission & Positionnement :</strong><br/>
                            {item['description']}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

st.markdown(
    """
    <div class="footer-barreau">
        <strong>Le Barreau PMF</strong> — Lycée Pierre Mendès France • Consultation individuelle & confidentielle
    </div>
    """,
    unsafe_allow_html=True,
)
