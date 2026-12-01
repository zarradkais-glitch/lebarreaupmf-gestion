import streamlit as st
import unicodedata

# Configuration de la page
st.set_page_config(
    page_title="Espace Participants | Le Barreau - PMF",
    page_icon="⚖️",
    layout="centered"
)

# Esthétique sombre, chocolat, champagne et or
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap');

    .stApp {
        background-color: #120F0D;
        color: #F5F2EF;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    h1, h2, h3 {
        font-family: 'Playfair Display', serif !important;
        color: #E6D5C3 !important;
    }
    .luxury-card {
        background-color: #1A1613;
        border: 1px solid #2C2420;
        border-radius: 12px;
        padding: 24px;
        margin-bottom: 18px;
        box-shadow: 0 16px 35px rgba(0, 0, 0, 0.45);
    }
    .gold-label {
        color: #D4AF37;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 1.4px;
        font-weight: 600;
        margin-bottom: 6px;
    }
    .role-value {
        color: #F5F2EF;
        font-size: 1.15rem;
        font-weight: 500;
    }
    .stTextInput > div > div > input {
        background-color: #120F0D;
        color: #F5F2EF;
        border: 1px solid #3A2F29;
        border-radius: 8px;
        padding: 12px 14px;
    }
    .stTextInput > div > div > input:focus {
        border-color: #D4AF37;
    }
    .stButton > button, .stFormSubmitButton > button {
        width: 100%;
        background: linear-gradient(135deg, #D4AF37 0%, #AA8225 100%);
        color: #120F0D;
        font-weight: 600;
        border: none;
        border-radius: 8px;
        padding: 11px 18px;
        letter-spacing: 0.5px;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        opacity: 0.95;
        color: #120F0D;
    }
    </style>
""", unsafe_allow_html=True)

# Base de données complète extraite de la répartition des rôles
ROLES_DB = [
    # Procès 1 – L'affaire des viols de Mazan (S1C1)
    {"name": "Alyssa Aicha Farah", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel", "description": "Membre du collège des juges (3 places sur ce procès)."},
    {"name": "Ilef Cherif", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel", "description": "Membre du collège des juges (3 places sur ce procès)."},
    {"name": "Arij Rdissi", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Juge", "category": "Rôle institutionnel", "description": "Membre du collège des juges (3 places sur ce procès)."},
    {"name": "Yasmine Ben Ali", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Greffier", "category": "Rôle institutionnel", "description": "Rôle institutionnel d'audience."},
    {"name": "Camillia Kanzari", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente l'accusation / le ministère public."},
    {"name": "Eya Allouch", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente l'accusation / le ministère public."},
    {"name": "Yasmine Oudi", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Assure la défense."},
    {"name": "Mehdi Cherif", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Assure la défense."},
    {"name": "Khadija Ben Haj Yahia", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Dominik Pelicourt", "category": "Personnage nominatif", "description": "Accusé principal."},
    {"name": "Sarra Sassi", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Giselda Pelicourt", "category": "Personnage nominatif", "description": "Victime."},
    {"name": "Nour Jedidi", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Carol-Ann Darianov", "category": "Personnage nominatif", "description": "Fille du couple."},
    {"name": "Dina Mzoughi", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Davy Pelicourt", "category": "Personnage nominatif", "description": "Fils du couple."},
    {"name": "Jude Bouasker", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Florio Pelicourt", "category": "Personnage nominatif", "description": "Fils du couple."},
    {"name": "Celia Menaa", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Joëllian Pelicourt", "category": "Personnage nominatif", "description": "Frère de Dominik Pelicourt."},
    {"name": "Rimes Nahlaoui", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Ginetta Pelicourt", "category": "Personnage nominatif", "description": "Demi-sœur de l'accusé principal."},
    {"name": "Alya Hadj Ali", "trial": "Procès 1 – L'affaire des viols de Mazan (S1C1)", "role": "Alyss Lefévrel", "category": "Personnage nominatif", "description": "Ancienne collègue de l'accusé."},

    # Procès 2 – L'affaire Sacco Vanzetti (S1C2)
    {"name": "Lara", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside l'audience."},
    {"name": "Mayara Hamaoui", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Greffier", "category": "Rôle institutionnel", "description": "Assure le suivi de la procédure."},
    {"name": "Sarra Bouraoui", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente l'État."},
    {"name": "Fares Fitouri", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente l'État."},
    {"name": "Maya Aissa", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Défend les accusés."},
    {"name": "Selima Bouchoucha", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Défend les accusés."},
    {"name": "Elyes Torjemane", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Nicola Sacco", "category": "Personnage nominatif", "description": "Accusé — Cordonnier italien et militant anarchiste."},
    {"name": "Abdeljaoued Tesnime", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Bartolomeo Vanzetti", "category": "Personnage nominatif", "description": "Accusé — Marchand de poisson italien et militant anarchiste."},
    {"name": "Moncef Taoufik Mzabi", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Lewis Wade", "category": "Personnage nominatif", "description": "Employé de l'usine."},
    {"name": "Lydia Meddeb", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Capitaine William Proctor", "category": "Personnage nominatif", "description": "Officier de police."},
    {"name": "Sarra Ben Jalel", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Shelley Neal", "category": "Personnage nominatif", "description": "Commerçant."},
    {"name": "Mariem Baya Jeddi", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Giuseppe Andrower", "category": "Personnage nominatif", "description": "Employé du consulat d'Italie à Boston."},
    {"name": "Fares Ghali", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Placido Cappelletti", "category": "Personnage nominatif", "description": "Client."},
    {"name": "Ines Ammar", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "Celestino Madeiros", "category": "Personnage nominatif", "description": "Criminel / Témoin."},
    {"name": "Ines Boussaidi", "trial": "Procès 2 – L'affaire Sacco Vanzetti (S1C2)", "role": "James Hamilton", "category": "Personnage nominatif", "description": "Expert en balistique."},

    # Procès 3 – L'affaire Napoléon Bonaparte (S1C3)
    {"name": "Chahd Soussi", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside la haute cour."},
    {"name": "Sarra Hamida", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside la haute cour."},
    {"name": "Selima Mokrani", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside la haute cour."},
    {"name": "Baya Haj Ali", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Greffier", "category": "Rôle institutionnel", "description": "Assure la rédaction des actes."},
    {"name": "Sohane Wawrzynowski", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Soutient l'accusation d'État."},
    {"name": "Lynda Mlaouhia", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Soutient l'accusation d'État."},
    {"name": "Myriam Abbes", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Assure la défense de l'Empereur."},
    {"name": "Yasmine Rahmouni", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Assure la défense de l'Empereur."},
    {"name": "Mehdi Zenkri", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Napoléon Bonaparte", "category": "Personnage nominatif", "description": "Accusé — Ancien Empereur des Français."},
    {"name": "Eya Haj Salem", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Madame de Staël", "category": "Personnage nominatif", "description": "Écrivaine et intellectuelle."},
    {"name": "Yasmine Ben Rhouma", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Lazare Carnot", "category": "Personnage nominatif", "description": "Homme politique et ancien ministre de la Guerre."},
    {"name": "Inès Stella Daly", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Benjamin Constant", "category": "Personnage nominatif", "description": "Homme politique et intellectuel libéral."},
    {"name": "Selim Mzabi", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Jean-Jacques-Régis de Cambacérès", "category": "Personnage nominatif", "description": "Ancien deuxième consul."},
    {"name": "Ahmed Kharrat", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Charles-Maurice de Talleyrand", "category": "Personnage nominatif", "description": "Diplomate et ancien ministre des Affaires étrangères."},
    {"name": "Youssef Yaiche", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Pierre Daru", "category": "Personnage nominatif", "description": "Homme d'État et administrateur."},
    {"name": "Yasmine Mahjoub", "trial": "Procès 3 – L'affaire Napoléon Bonaparte (S1C3)", "role": "Philippe-Paul de Ségur", "category": "Personnage nominatif", "description": "Général et historien militaire."},

    # Procès 4 – L'affaire Nico Charcory (S1C4)
    {"name": "Yasmine Fekih", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside le tribunal correctionnel."},
    {"name": "Lyne Naouali", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside le tribunal correctionnel."},
    {"name": "Sarah Zouiten", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside le tribunal correctionnel."},
    {"name": "Kenza Smat", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Greffier", "category": "Rôle institutionnel", "description": "Assure le suivi d'audience."},
    {"name": "Linda Habassi", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente le PNF / Ministère public."},
    {"name": "Mahdi Hazgui", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente le PNF / Ministère public."},
    {"name": "Zeineb Ben Tanfous", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Défend les prévenus."},
    {"name": "Adam Bibi", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Défend les prévenus."},
    {"name": "Adam Kazdaghli", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Nico Charcory", "category": "Personnage nominatif", "description": "Accusé — Ex-président de la République française."},
    {"name": "Adam Feki", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Entropic Géant", "category": "Personnage nominatif", "description": "Ancien bras droit de Nico Charcory."},
    {"name": "Sofia Zouari", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Fabrice Mangefeu", "category": "Personnage nominatif", "description": "Ancien ministre."},
    {"name": "Sarra Behia Khedher", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Zakaria Takis", "category": "Personnage nominatif", "description": "Messager."},
    {"name": "Emna Chargui", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Celia Cigar-Albinos", "category": "Personnage nominatif", "description": "Ex-épouse de Charcory."},
    {"name": "Sarra Chaouach", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Cari Burgundi", "category": "Personnage nominatif", "description": "Épouse de Charcory."},
    {"name": "Meriem Chargui", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Abdelaziz Snoussi", "category": "Personnage nominatif", "description": "Ancien bras droit de Kadhafi et chef des services secrets."},
    {"name": "Selim Dargouth", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Laif Quebecfi", "category": "Personnage nominatif", "description": "Fils cadet de Mouammar Kadhafi."},
    {"name": "Hamza Maalej", "trial": "Procès 4 – L'affaire Nico Charcory (S1C4)", "role": "Paolo Morine", "category": "Personnage nominatif", "description": "Commandant de l'Office central (OCLCIFF)."},

    # Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)
    {"name": "Yassine Albouchi", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Juge", "category": "Rôle institutionnel", "description": "Préside la cour."},
    {"name": "Youssef Sellami", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Greffier", "category": "Rôle institutionnel", "description": "Assure l'enregistrement des débats."},
    {"name": "Skander Fatnassi", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente l'État."},
    {"name": "Khalil Khelifi", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Procureur", "category": "Rôle institutionnel", "description": "Représente l'État."},
    {"name": "Yassine Ben Ammar", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Assure la défense du médecin."},
    {"name": "Idriss Zaafouri", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Avocat de la Défense", "category": "Rôle institutionnel", "description": "Assure la défense du médecin."},
    {"name": "Fares Bettaieb", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Jack Kevorkian", "category": "Personnage nominatif", "description": "Accusé — Médecin et pathologiste américain."},
    {"name": "Farah Borgi", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Janet Adkins", "category": "Personnage nominatif", "description": "Patiente américaine."},
    {"name": "Abdelaziz Ben Nacef", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Mary Anderson", "category": "Personnage nominatif", "description": "Proche fictive d'un ancien patient."},
    {"name": "Malek Lajnef", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Dr Janet Good", "category": "Personnage nominatif", "description": "Médecin."},
    {"name": "Selima Khenissi", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Dr Michael Baden", "category": "Personnage nominatif", "description": "Médecin légiste américain / Expert."},
    {"name": "Ismail Ben Cheikh", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Thomas Miller", "category": "Personnage nominatif", "description": "Frère d'un patient décédé."},
    {"name": "Ali Daoud", "trial": "Procès 5 – L'affaire du Dr Jack Kevorkian (S1C5)", "role": "Dr Jacob Appel", "category": "Personnage nominatif", "description": "Médecin, avocat et spécialiste de bioéthique."}
]


def normalize_text(text: str) -> str:
    cleaned = unicodedata.normalize("NFD", text)
    without_accents = "".join(ch for ch in cleaned if unicodedata.category(ch) != "Mn")
    return " ".join(without_accents.lower().split())


if "selected_participant" not in st.session_state:
    st.session_state.selected_participant = None


# En-tête
st.markdown(
    """
    <div style="text-align: center; margin-bottom: 28px;">
        <div class="gold-label">Le Barreau — Lycée Pierre Mendès France</div>
        <h1 style="font-size: 2.3rem; margin-bottom: 6px;">Profils des Participants</h1>
        <p style="color: #A89F96; font-size: 0.95rem;">
            Accès direct par prénom et nom — Simulations Judiciaires (77 places)
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

if st.session_state.selected_participant is None:
    st.markdown('<div class="luxury-card">', unsafe_allow_html=True)
    with st.form("participant_login_form"):
        st.markdown("### Connexion Participant")
        st.write("Saisissez simplement votre **prénom et nom** pour consulter votre affectation.")
        full_name = st.text_input("Prénom et Nom", placeholder="Ex: Yasmine Ben Ali")
        submitted = st.form_submit_button("Voir mon profil")

        if submitted:
            query = normalize_text(full_name)
            matches = [p for p in ROLES_DB if normalize_text(p["name"]) == query]

            if len(matches) == 1:
                st.session_state.selected_participant = matches[0]
                st.rerun()
            elif len(matches) > 1:
                st.session_state.selected_participant = matches
                st.rerun()
            else:
                st.error("Aucun participant trouvé avec ce nom. Vérifiez l'orthographe ou écrivez à lebarreau@ert.tn.")
    st.markdown('</div>', unsafe_allow_html=True)

else:
    data = st.session_state.selected_participant
    entries = data if isinstance(data, list) else [data]

    for entry in entries:
        st.markdown(
            f"""
            <div class="luxury-card">
                <div class="gold-label">Participant accepté</div>
                <h2 style="font-size: 1.75rem; margin-bottom: 18px;">{entry['name']}</h2>
                <div class="gold-label">Procès assigné</div>
                <div class="role-value" style="margin-bottom: 16px;">{entry['trial']}</div>
                <div class="gold-label">Rôle / Personnage</div>
                <div class="role-value" style="color: #E6D5C3; margin-bottom: 16px;">{entry['role']}</div>
                <div class="gold-label">Catégorie & Description</div>
                <div style="color: #CFC6BD; font-size: 0.98rem;">
                    <strong>{entry['category']}</strong> — {entry['description']}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.button("← Rechercher un autre participant"):
        st.session_state.selected_participant = None
        st.rerun()

# Pied de page avec contact officiel
st.markdown(
    """
    <div style="text-align: center; margin-top: 28px; padding-top: 16px; border-top: 1px solid #2C2420; color: #A89F96; font-size: 0.85rem;">
        Une question ou une correction sur votre affectation ? Contactez :
        <a href="mailto:lebarreau@ert.tn" style="color: #D4AF37; text-decoration: none;">lebarreau@ert.tn</a>
    </div>
    """,
    unsafe_allow_html=True
)
