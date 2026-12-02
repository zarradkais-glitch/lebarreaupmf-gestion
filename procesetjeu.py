import streamlit as st

st.set_page_config(
    page_title="Le Barreau PMF — Le Procès Express",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# THÈME VISUEL ÉLÉGANT & MODERNE (BLEU NUIT, OR SUBTIL, IVOIRE & CORAIL)
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background: linear-gradient(180deg, #F8FAFC 0%, #EEF2F7 100%);
        color: #0F172A;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #0F172A !important;
        font-weight: 700 !important;
    }

    .barreau-hero {
        background: linear-gradient(125deg, #0F172A 0%, #1E3A8A 60%, #7C2D12 100%);
        color: #FFFFFF;
        border-radius: 18px;
        padding: 24px 28px;
        margin-bottom: 18px;
        box-shadow: 0 12px 28px rgba(15, 23, 42, 0.16);
        border: 1px solid rgba(251, 191, 36, 0.35);
    }

    .barreau-hero h1 {
        color: #FFFFFF !important;
        margin: 6px 0;
        font-size: 2.25rem;
    }

    .gold-pill {
        display: inline-block;
        background: rgba(251, 191, 36, 0.18);
        color: #FDE68A;
        border: 1px solid rgba(251, 191, 36, 0.45);
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
        padding: 4px 12px;
        border-radius: 999px;
        margin-right: 8px;
    }

    .panel-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 18px 22px;
        margin-bottom: 14px;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.05);
    }

    .law-callout {
        background-color: #EFF6FF;
        border-left: 4px solid #1D4ED8;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #1E3A8A;
    }

    .verdict-ok {
        background-color: #ECFDF5;
        border-left: 4px solid #059669;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #065F46;
    }

    .verdict-ko {
        background-color: #FEF2F2;
        border-left: 4px solid #DC2626;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #991B1B;
    }

    .stButton > button {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
    }

    .stButton > button:hover {
        opacity: 0.92 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# EFFECTIF COMPLET DES MEMBRES — LE BARREAU PMF
# ==============================================================================
MEMBERS = [
    ("Mayara Hamaoui", "Directrice communication", "1ère"),
    ("Sarra Ben Mahmoud", "Responsable média", "1ère"),
    ("Emna Abdelmoula", "Co-responsable média", "Tle"),
    ("Elissa Dupont", "Directrice académique", "1ère"),
    ("Youssef Sellami", "Co-directeur académique", "1ère"),
    ("Fedi El Ghoul", "Trésorier", "1ère"),
    ("Sarah Zouiten", "Représentante C.J.", "Tle"),
    ("Baya Hadj Ali", "Membre", "1ère"),
    ("Behiasarra Khedher", "Membre", "Tle"),
    ("Farah Borgi", "Membre", "Tle"),
    ("Farah Allyssa", "Membre", "2nde"),
    ("Kenza Smat", "Membre", "1ère"),
    ("Lara Ben Ezzeddine", "Membre", "3ème"),
    ("Lydia Meddeb", "Membre", "Tle"),
    ("Lyne Naouali", "Membre", "3ème"),
    ("Maya Aissa", "Membre", "1ère"),
    ("Mehdi Zenkri", "Membre", "1ère"),
    ("Myriam Abbes", "Membre", "2nde"),
    ("Salima Mokrani", "Membre", "3ème"),
    ("Sarra Chaouach", "Membre", "1ère"),
    ("Selim Darghouth", "Membre", "Tle"),
    ("Sohane Wawrzynowski", "Membre", "1ère"),
    ("Yasmine Ben Ali", "Membre", "1ère"),
    ("Yasmine Oudi", "Membre", "1ère"),
    ("Yasmine Feki", "Membre", "1ère"),
    ("Yassine Albouchi", "Membre", "2nde"),
]

# ==============================================================================
# FICHES LUDIQUES SUR LA JUSTICE FRANÇAISE
# ==============================================================================
JUSTICE_MODULES = {
    "Civil vs Pénal : le grand duel": {
        "tag": "Fondamentaux",
        "pitch": (
            "En France, la justice est divisée en deux grands ordres : **l'ordre judiciaire** "
            "(civil et pénal) et **l'ordre administratif** (litiges avec l'administration). "
            "Au sein du judiciaire, le **civil** règle les conflits entre personnes (contrats, "
            "famille, loyers, dommages), tandis que le **pénal** sanctionne les infractions "
            "à la loi au nom de la société."
        ),
        "reflexe": (
            "Un même fait peut déclencher les deux : un accident grave peut entraîner une "
            "poursuite pénale pour blessures involontaires ET une demande d'indemnisation au civil."
        ),
    },
    "Procureur vs Juge du siège": {
        "tag": "Acteurs de l'audience",
        "pitch": (
            "Le **procureur de la République** (ministère public / parquet) représente la société "
            "et requiert l'application de la loi : il est debout pendant l'audience. "
            "Les **juges du siège** (président et assesseurs) sont assis, impartiaux, et "
            "rendent la décision (jugement ou arrêt)."
        ),
        "reflexe": (
            "Le procureur **requiert** une peine ou une mesure ; l'avocat **plaide** pour son "
            "client ; le juge **tranche**."
        ),
    },
    "Contravention, délit, crime": {
        "tag": "Classification pénale",
        "pitch": (
            "Le droit pénal classe les infractions selon leur gravité : "
            "**contravention** (ex. stationnement gênant, tribunal de police), "
            "**délit** (ex. vol simple, escroquerie, tribunal correctionnel jusqu'à 10 ans d'emprisonnement) "
            "et **crime** (ex. meurtre, cour d'assises)."
        ),
        "reflexe": (
            "Plus l'infraction est grave, plus la juridiction est solennelle et encadrée "
            "(cour d'assises pour les crimes)."
        ),
    },
    "Appel et Cassation": {
        "tag": "Voies de recours",
        "pitch": (
            "Le **principe du double degré de juridiction** permet de faire **appel** d'un "
            "jugement de première instance devant une cour d'appel, qui rejugera l'affaire en "
            "fait et en droit. La **Cour de cassation**, elle, ne rejugera pas les faits : elle "
            "vérifie si la loi a été correctement appliquée (le **droit**)."
        ),
        "reflexe": (
            "En cassation, on ne refait pas le procès des faits : on vérifie si le juge a bien "
            "dit le droit."
        ),
    },
}

# ==============================================================================
# SCÉNARIOS D'AUDIENCE INTERACTIFS
# ==============================================================================
SCENARIOS = [
    {
        "titre": "Affaire n°1 — Le contrat de prestation oublié",
        "contexte": (
            "Un prestataire a livré des supports imprimés pour un événement, mais le client "
            "refuse de payer la facture de 2 400 € en invoquant un retard de 24 heures non "
            "sanctionné dans le contrat."
        ),
        "question": "Quelle est la nature principale du litige et quelle juridiction est compétente en première instance ?",
        "options": [
            "Un litige civil/commercial : le prestataire agit pour obtenir l'exécution du contrat / paiement",
            "Un crime : l'affaire relève directement de la cour d'assises",
            "Un litige administratif : il faut saisir le tribunal administratif",
        ],
        "correct": 0,
        "explication": (
            "C'est un litige lié à l'exécution d'un contrat entre parties privées (civil / "
            "commercial), pas une infraction pénale grave ni un litige avec une personne publique."
        ),
    },
    {
        "titre": "Affaire n°2 — Qui requiert et qui juge ?",
        "contexte": (
            "Lors d'une audience correctionnelle, un magistrat prend la parole pour demander "
            "une peine d'amende et un stage de citoyenneté au nom de la société, tandis que "
            "trois autres magistrats écoutent avant de délibérer."
        ),
        "question": "Comment distingue-t-on le rôle de ces magistrats ?",
        "options": [
            "Celui qui demande la peine est le procureur (parquet) ; ceux qui jugent sont les juges du siège",
            "Celui qui demande la peine est l'avocat de la défense ; les autres sont des jurés populaires",
            "Tous font exactement la même chose sans distinction de fonction",
        ],
        "correct": 0,
        "explication": (
            "Le parquet (procureur) requiert l'application de la loi ; les juges du siège "
            "délibèrent et rendent la décision."
        ),
    },
    {
        "titre": "Affaire n°3 — Le pourvoi en cassation",
        "contexte": (
            "Après une décision de cour d'appel, une partie estime que les juges ont mal "
            "interprété un article du Code civil et saisit la Cour de cassation."
        ),
        "question": "Que va faire la Cour de cassation ?",
        "options": [
            "Elle va vérifier si la règle de droit a été bien appliquée, sans rejuger l'intégralité des faits",
            "Elle va réentendre tous les témoins comme en première instance",
            "Elle va prononcer une grâce présidentielle",
        ],
        "correct": 0,
        "explication": (
            "La Cour de cassation juge en droit : si elle casse l'arrêt, l'affaire est "
            "renvoyée devant une cour d'appel (souvent autrement composée)."
        ),
    },
]

# ==============================================================================
# MODE RAPIDE « OBJECTION OU VALIDÉ ? »
# ==============================================================================
RAPID_CARDS = [
    {
        "aff": "En France, la présomption d'innocence s'applique tant qu'une culpabilité n'a pas été établie.",
        "is_true": True,
        "why": "Validé ! Toute personne suspectée ou poursuivie est présumée innocente jusqu'à déclaration de culpabilité.",
    },
    {
        "aff": "La Cour de cassation est un troisième degré de jugement qui revoit tous les faits du dossier.",
        "is_true": False,
        "why": "Objection ! La Cour de cassation contrôle l'application du droit, elle ne rejugera pas les faits comme un tribunal ou une cour d'appel.",
    },
    {
        "aff": "Le procureur de la République est assis sur l'estrade avec les juges qui rendent le verdict.",
        "is_true": False,
        "why": "Objection ! Les magistrats du siège (qui jugent) sont assis ; le procureur (parquet) requiert et se tient debout à l'audience.",
    },
    {
        "aff": "Un délit est plus grave qu'une contravention, mais moins grave qu'un crime.",
        "is_true": True,
        "why": "Validé ! Contravention < délit < crime selon l'échelle de gravité pénale.",
    },
]

# ==============================================================================
# ÉTAT DE SESSION POUR L'ENTRAÎNEMENT DU CLUB
# ==============================================================================
if "club_score" not in st.session_state:
    st.session_state.club_score = 0
if "answered_scenarios" not in st.session_state:
    st.session_state.answered_scenarios = {}
if "rapid_idx" not in st.session_state:
    st.session_state.rapid_idx = 0
if "rapid_feedback" not in st.session_state:
    st.session_state.rapid_feedback = None

# ==============================================================================
# BARRE LATÉRALE : SÉLECTION DU JOUEUR / MEMBRE & SCORE
# ==============================================================================
with st.sidebar:
    st.markdown("## 🏛️ Le Barreau PMF")
    member_labels = [f"{name} — {role} ({cls})" for name, role, cls in MEMBERS]
    active_player = st.selectbox("Joueur actif du club :", member_labels)

    st.metric("Score d'entraînement", f"{st.session_state.club_score} pts")
    if st.button("Réinitialiser le score", use_container_width=True):
        st.session_state.club_score = 0
        st.session_state.answered_scenarios = {}
        st.session_state.rapid_feedback = None
        st.rerun()

    st.divider()
    st.caption(f"Effectif chargé : {len(MEMBERS)} membres du club.")

# ==============================================================================
# EN-TÊTE PRINCIPAL
# ==============================================================================
st.markdown(
    f"""
    <div class="barreau-hero">
        <span class="gold-pill">Le Barreau PMF • Entraînement Juridique</span>
        <span class="gold-pill">Justice Française</span>
        <h1>Le Procès Express</h1>
        <div style="font-size: 0.98rem; opacity: 0.94;">
            Session active : <strong>{active_player}</strong> — Comprendre les mécanismes de la
            justice française par le jeu, l'audience et le réflexe juridique.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_guides, tab_audience, tab_objection, tab_effectif = st.tabs([
    "📖 Comprendre la Justice",
    "⚖️ Simulateur d'Audience",
    "🚨 Objection ou Validé ?",
    "👥 Membres du Barreau",
])

# ------------------------------------------------------------------------------
# ONGLET 1 : FICHES LUDIQUES SUR LA JUSTICE FRANÇAISE
# ------------------------------------------------------------------------------
with tab_guides:
    st.markdown("### Les clés de la justice française en mode express")
    choosen_mod = st.selectbox("Choisis une fiche notionnelle :", list(JUSTICE_MODULES.keys()))
    mod = JUSTICE_MODULES[choosen_mod]

    st.markdown('<div class="panel-card">', unsafe_allow_html=True)
    st.markdown(f"**{mod['tag']}** — *{choosen_mod}*")
    st.markdown(mod["pitch"])
    st.markdown(
        f'<div class="law-callout"><strong>Réflexe d\'audience :</strong> {mod["reflexe"]}</div>',
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# ONGLET 2 : SIMULATEUR D'AUDIENCE
# ------------------------------------------------------------------------------
with tab_audience:
    st.markdown("### Cas pratiques à trancher en équipe")
    sc_idx = st.selectbox(
        "Sélectionne un dossier :",
        range(len(SCENARIOS)),
        format_func=lambda i: SCENARIOS[i]["titre"],
    )
    sc = SCENARIOS[sc_idx]

    st.markdown('<div class="panel-card">', unsafe_allow_html=True)
    st.markdown(f"**{sc['titre']}**")
    st.write(sc["contexte"])
    st.markdown(f"**Question :** {sc['question']}")

    choice = st.radio(
        "Choisis ta position :",
        sc["options"],
        index=None,
        key=f"sc_radio_{sc_idx}",
    )

    if st.button("Plaider cette réponse (+15 pts)", key=f"sc_btn_{sc_idx}"):
        if choice is None:
            st.warning("Sélectionne d'abord une option.")
        else:
            picked = sc["options"].index(choice)
            already_won = st.session_state.answered_scenarios.get(sc_idx, False)
            if picked == sc["correct"]:
                if not already_won:
                    st.session_state.club_score += 15
                    st.session_state.answered_scenarios[sc_idx] = True
                st.markdown(
                    f'<div class="verdict-ok"><strong>Réponse solide !</strong> {sc["explication"]}</div>',
                    unsafe_allow_html=True,
                )
            else:
                st.markdown(
                    f'<div class="verdict-ko"><strong>Objection !</strong> {sc["explication"]}</div>',
                    unsafe_allow_html=True,
                )
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# ONGLET 3 : OBJECTION OU VALIDÉ ?
# ------------------------------------------------------------------------------
with tab_objection:
    st.markdown("### Réflexe express : Validé ou Objection ?")
    card = RAPID_CARDS[st.session_state.rapid_idx]

    st.markdown('<div class="panel-card">', unsafe_allow_html=True)
    st.markdown(f"**Affirmation n°{st.session_state.rapid_idx + 1} / {len(RAPID_CARDS)}**")
    st.markdown(f"« *{card['aff']}* »")

    col_v, col_o, col_n = st.columns(3)
    with col_v:
        if st.button("✅ Validé", use_container_width=True):
            ok = card["is_true"] is True
            if ok:
                st.session_state.club_score += 10
            st.session_state.rapid_feedback = (ok, card["why"])
    with col_o:
        if st.button("🚨 Objection", use_container_width=True):
            ok = card["is_true"] is False
            if ok:
                st.session_state.club_score += 10
            st.session_state.rapid_feedback = (ok, card["why"])
    with col_n:
        if st.button("Carte suivante ➡️", use_container_width=True):
            st.session_state.rapid_idx = (st.session_state.rapid_idx + 1) % len(RAPID_CARDS)
            st.session_state.rapid_feedback = None
            st.rerun()

    if st.session_state.rapid_feedback is not None:
        is_ok, msg = st.session_state.rapid_feedback
        css_cls = "verdict-ok" if is_ok else "verdict-ko"
        prefix = "Bien vu (+10 pts) !" if is_ok else "Raté cette fois :"
        st.markdown(
            f'<div class="{css_cls}"><strong>{prefix}</strong> {msg}</div>',
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# ONGLET 4 : ROSTER DES MEMBRES DU BARREAU PMF
# ------------------------------------------------------------------------------
with tab_effectif:
    st.markdown("### Effectif du Barreau PMF")
    niveau_filter = st.multiselect(
        "Filtrer par classe :",
        options=["3ème", "2nde", "1ère", "Tle"],
        default=["3ème", "2nde", "1ère", "Tle"],
    )
    filtered = [
        {"Membre": name, "Rôle": role, "Classe": cls}
        for name, role, cls in MEMBERS
        if cls in niveau_filter
    ]
    st.dataframe(filtered, use_container_width=True, hide_index=True)
