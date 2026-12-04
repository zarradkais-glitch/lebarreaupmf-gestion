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
# DESIGN COLORÉ, LUMINEUX & ÉLÉGANT (LE BARREAU PMF)
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background: radial-gradient(circle at top left, #FFFDF7 0%, #F4EFE6 48%, #EBF0F7 100%);
        color: #162033;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Cinzel', serif !important;
        letter-spacing: 0.03em;
    }

    .hero-suits {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 52%, #7C2D12 100%);
        border: 2px solid #D4AF37;
        border-radius: 20px;
        padding: 28px 26px;
        text-align: center;
        color: #FFFFFF;
        margin-bottom: 22px;
        box-shadow: 0 14px 34px rgba(15, 23, 42, 0.18);
    }

    .hero-suits h1 {
        color: #FFFFFF !important;
        font-size: 2.15rem;
        margin: 8px 0 6px 0;
    }

    .gold-badge {
        display: inline-block;
        background: rgba(212, 175, 55, 0.22);
        color: #FDE68A;
        border: 1px solid #D4AF37;
        border-radius: 999px;
        padding: 4px 14px;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
    }

    .search-panel {
        background: #FFFFFF;
        border: 1.5px solid #E2D9C8;
        border-radius: 16px;
        padding: 22px 24px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        margin-bottom: 18px;
    }

    .role-card {
        background: #FFFFFF;
        border-radius: 18px;
        padding: 24px 26px;
        margin-top: 14px;
        margin-bottom: 16px;
        box-shadow: 0 12px 30px rgba(15, 23, 42, 0.10);
        border: 1.5px solid #E5E7EB;
    }

    .cat-pill {
        display: inline-block;
        padding: 5px 13px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 10px;
    }

    .info-strip {
        background: #F8FAFC;
        border-radius: 12px;
        padding: 14px 16px;
        margin-top: 12px;
        border-left: 4px solid #1E3A8A;
    }

    .stButton > button {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 60%, #9A3412 100%) !important;
        color: #FFFFFF !important;
        border: 1px solid #D4AF37 !important;
        border-radius: 12px !important;
        font-weight: 700 !important;
        padding: 10px 20px !important;
        font-size: 1rem !important;
        transition: transform 0.15s ease;
    }

    .stButton > button:hover {
        transform: translateY(-1px);
        opacity: 0.95 !important;
    }

    .footer-barreau {
        text-align: center;
        font-size: 0.82rem;
        color: #475569;
        margin-top: 28px;
        padding-top: 14px;
        border-top: 1px solid #CBD5E1;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# NORMALISATION TOLÉRANTE (ACCENTS, H MUETS, DOUBLES CONSONNES, ORDRE NOM/PRÉNOM)
# ==============================================================================
def normalize_token(text: str) -> str:
    cleaned = unicodedata.normalize("NFD", str(text))
    without_accents = "".join(
        ch for ch in cleaned if unicodedata.category(ch) != "Mn"
    )
    lowered = " ".join(without_accents.lower().strip().split())
    # Tolère les variantes orthographiques fréquentes (h muets, lettres doublées, k/q, y/i)
    no_h = lowered.replace("h", "")
    reduced = re.sub(r"([bcdfgjklmnpqrstvwxz])\1+", r"\1", no_h)
    return reduced


def build_name_variants(full_name: str) -> set[str]:
    norm = normalize_token(full_name)
    parts = norm.split()
    variants = {norm}
    if len(parts) >= 2:
        # Prénom + Nom et Nom + Prénom
        variants.add(f"{parts[0]} {' '.join(parts[1:])}")
        variants.add(f"{' '.join(parts[1:])} {parts[0]}")
        # Inversion complète des mots
        variants.add(" ".join(reversed(parts)))
        # Premier prénom + dernier nom
        variants.add(f"{parts[0]} {parts[-1]}")
        variants.add(f"{parts[-1]} {parts[0]}")
    return variants


# ==============================================================================
# PALETTES VISUELLES PAR PROCÈS
# ==============================================================================
PROCES_STYLES = {
    "Procès 1 – L'affaire des viols de Mazan (S1C1)": {
        "accent": "#9F1239",
        "bg_soft": "#FFF1F2",
        "badge_bg": "#FFE4E6",
        "icon": "⚖️",
    },
    "Procès 2 – L'affaire Sacco et Vanzetti (S1C2)": {
        "accent": "#1E3A8A",
        "bg_soft": "#EFF6FF",
        "badge_bg": "#DBEAFE",
        "icon": "🏛️",
    },
    "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)": {
        "accent": "#065F46",
        "bg_soft": "#ECFDF5",
        "badge_bg": "#D1FAE5",
        "icon": "🦅",
    },
    "Procès 4 – L'affaire Nico Charcory (S1C4)": {
        "accent": "#9A3412",
        "bg_soft": "#FFF7ED",
        "badge_bg": "#FFEDD5",
        "icon": "📜",
    },
    "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)": {
        "accent": "#5B21B6",
        "bg_soft": "#F5F3FF",
        "badge_bg": "#EDE9FE",
        "icon": "🩺",
    },
}


# ==============================================================================
# BASE OFFICIELLE DES ATTRIBUTIONS — PMFSUITS 1.0 (77 PLACES / 5 PROCÈS)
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
    norm_query = normalize_token(query)
    if not norm_query or len(norm_query) < 2:
        return []

    matches = []
    for entry in ASSIGNMENTS_DB:
        candidate_names = [entry["eleve"]] + entry.get("aliases", [])
        all_variants = set()
        for cname in candidate_names:
            all_variants.update(build_name_variants(cname))

        if norm_query in all_variants:
            matches.append(entry)

    return matches


# ==============================================================================
# INTERFACE UTILISATEUR — PORTAIL D'ATTRIBUTION PMFSUITS 1.0
# ==============================================================================
st.markdown(
    """
    <div class="hero-suits">
        <span class="gold-badge">Le Barreau PMF • Édition Officielle</span>
        <h1>PMFSUITS 1.0</h1>
        <p style="margin: 6px 0 0 0; font-size: 1rem; color: #F1F5F9;">
            Portail confidentiel de consultation des rôles et des procès assignés
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="search-panel">', unsafe_allow_html=True)
st.markdown("### 🔎 Consulter ma convocation")
st.write(
    "Renseigne ton **Prénom et ton Nom** (ou ton **Nom et ton Prénom**) pour afficher "
    "ton procès, ton rôle et ta mission."
)

with st.form("lookup_form", clear_on_submit=False):
    user_input = st.text_input(
        "Nom et Prénom :",
        placeholder="Ex : Mayara Hamaoui ou Hamaoui Mayara",
        label_visibility="collapsed",
    )
    submitted = st.form_submit_button("Découvrir mon rôle", use_container_width=True)

st.markdown("</div>", unsafe_allow_html=True)

if submitted:
    if not user_input.strip():
        st.warning("Veuillez saisir votre nom et votre prénom avant de valider.")
    else:
        results = find_assignments(user_input)
        if not results:
            st.error(
                "Aucun rôle trouvé pour cette saisie. Vérifie l'orthographe de ton "
                "prénom et de ton nom (ex. : Prénom Nom ou Nom Prénom) ou rapproche-toi "
                "du bureau du Barreau PMF."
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
                        "accent": "#1E3A8A",
                        "bg_soft": "#EFF6FF",
                        "badge_bg": "#DBEAFE",
                        "icon": "⚖️",
                    },
                )
                st.markdown(
                    f"""
                    <div class="role-card" style="border-top: 6px solid {style['accent']}; background: linear-gradient(180deg, {style['bg_soft']} 0%, #FFFFFF 38%);">
                        <span class="cat-pill" style="background-color: {style['badge_bg']}; color: {style['accent']};">
                            {style['icon']} {item['categorie']}
                        </span>
                        <div style="font-size: 0.92rem; font-weight: 600; color: #475569; margin-bottom: 2px;">
                            Participant(e) : <strong style="color: #0F172A;">{item['eleve']}</strong>
                        </div>
                        <h2 style="color: {style['accent']} !important; margin: 6px 0 8px 0; font-size: 1.75rem;">
                            {item['role']}
                        </h2>
                        <div style="font-size: 1.02rem; font-weight: 700; color: #1E293B; margin-bottom: 8px;">
                            📁 {item['proces']}
                        </div>
                        <div class="info-strip" style="border-left-color: {style['accent']};">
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
