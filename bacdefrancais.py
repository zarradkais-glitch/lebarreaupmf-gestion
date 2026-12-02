import streamlit as st

# ==============================================================================
# CONFIGURATION DE LA PAGE
# ==============================================================================
st.set_page_config(
    page_title="Bac de Francais — Atelier Complet & Visuel",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ==============================================================================
# DESIGN COLORE, CLAIR & ILLUSTRE
# ==============================================================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background: linear-gradient(180deg, #FFFDF9 0%, #F6F2EA 100%);
        color: #1E2430;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3, h4 {
        font-family: 'Cormorant Garamond', serif !important;
        color: #172033 !important;
        font-weight: 700 !important;
    }

    .main-header {
        background: linear-gradient(120deg, #1E3A8A 0%, #7C2D12 55%, #0F766E 100%);
        color: #FFFFFF;
        border-radius: 18px;
        padding: 26px 30px;
        margin-bottom: 22px;
        box-shadow: 0 10px 28px rgba(23, 32, 51, 0.14);
    }

    .main-header h1 {
        color: #FFFFFF !important;
        margin: 6px 0 8px 0;
        font-size: 2.35rem;
    }

    .card-white {
        background-color: #FFFFFF;
        border: 1.5px solid #E5DEC9;
        border-radius: 14px;
        padding: 20px 24px;
        margin-bottom: 16px;
        box-shadow: 0 4px 16px rgba(23, 32, 51, 0.05);
    }

    .step-card {
        background-color: #FFFBEB;
        border-left: 5px solid #D97706;
        border-radius: 0 12px 12px 0;
        padding: 15px 20px;
        margin-bottom: 12px;
    }

    .method-card {
        background-color: #EFF6FF;
        border-left: 5px solid #2563EB;
        border-radius: 0 12px 12px 0;
        padding: 15px 20px;
        margin-bottom: 12px;
    }

    .redaction-card {
        background-color: #ECFDF5;
        border-left: 5px solid #059669;
        border-radius: 0 12px 12px 0;
        padding: 16px 20px;
        margin-bottom: 12px;
    }

    .oral-card {
        background-color: #FDF2F8;
        border-left: 5px solid #DB2777;
        border-radius: 0 12px 12px 0;
        padding: 15px 20px;
        margin-bottom: 12px;
    }

    .quote-box {
        background: linear-gradient(90deg, #FEF3C7 0%, #FFFBEB 100%);
        border: 1px solid #F59E0B;
        border-radius: 12px;
        padding: 14px 18px;
        margin: 10px 0;
        font-style: italic;
        color: #78350F;
    }

    .badge-chip {
        display: inline-block;
        padding: 4px 11px;
        border-radius: 999px;
        font-size: 0.78rem;
        font-weight: 700;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    .stButton > button {
        background: linear-gradient(135deg, #1E3A8A 0%, #2563EB 100%) !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 10px !important;
        font-weight: 600 !important;
        padding: 8px 16px !important;
    }

    .stButton > button:hover {
        opacity: 0.92 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# BASE DE DONNEES COMPLETE DES 4 OEUVRES DU PROGRAMME
# ==============================================================================
OEUVRES = {
    "Musset": {
        "titre": "On ne badine pas avec l'amour",
        "auteur": "Alfred de Musset (1834)",
        "parcours": "Les jeux de la parole",
        "genre": "Theatre romantique — Drame / Comedie tragique (3 actes)",
        "couleur_principale": "#BE123C",
        "couleur_douce": "#FFE4E6",
        "emoji": "🎭",
        "illustration_svg": """
        <svg viewBox="0 0 600 180" width="100%" height="150" xmlns="http://www.w3.org/2000/svg">
          <rect width="600" height="180" rx="14" fill="#FFF1F2"/>
          <circle cx="120" cy="90" r="56" fill="#FFE4E6" stroke="#BE123C" stroke-width="2.5"/>
          <text x="120" y="84" text-anchor="middle" font-size="14" font-weight="bold" fill="#881337">PERDICAN</text>
          <text x="120" y="104" text-anchor="middle" font-size="11" fill="#9F1239">&amp; CAMILLE</text>
          <path d="M 186 90 L 285 90" stroke="#BE123C" stroke-width="3" stroke-dasharray="6,4"/>
          <polygon points="285,84 297,90 285,96" fill="#BE123C"/>
          <rect x="305" y="42" width="140" height="96" rx="12" fill="#FFFFFF" stroke="#FDA4AF" stroke-width="2"/>
          <text x="375" y="72" text-anchor="middle" font-size="12" font-weight="bold" fill="#881337">PAROLE DOUBLE</text>
          <text x="375" y="92" text-anchor="middle" font-size="10" fill="#4C0519">Fierte, orgueil,</text>
          <text x="375" y="108" text-anchor="middle" font-size="10" fill="#4C0519">mensonge &amp; aveu</text>
          <path d="M 455 90 L 495 90" stroke="#E11D48" stroke-width="3"/>
          <circle cx="530" cy="90" r="34" fill="#BE123C"/>
          <text x="530" y="87" text-anchor="middle" font-size="11" font-weight="bold" fill="#FFFFFF">DRAME</text>
          <text x="530" y="103" text-anchor="middle" font-size="10" fill="#FFE4E6">Rosette</text>
        </svg>
        """,
        "resume": (
            "Dans un chateau, le baron veut marier son fils Perdican a sa niece Camille, "
            "formee au couvent. Par orgueil et peur de souffrir, les deux jeunes gens jouent "
            "avec leurs sentiments et se servent de la naive paysanne Rosette comme instrument "
            "de jalousie : ce jeu de dupes mene a la mort tragique de Rosette et brise leur amour."
        ),
        "axes_cles": [
            "**Parole trompeuse et manipulation :** les personnages utilisent le langage pour masquer leurs emotions, se tester ou blesser l'autre (ex. : la lettre lue devant Rosette).",
            "**Orgueil et refus de l'aveu :** Camille refuse l'amour par peur de la deceptions ; Perdican joue l'indifference et la seduction.",
            "**Le chœur (Dame Pluche et Blazius) :** personnages grotesques et ridicules qui contrastent avec la gravite tragique du drame.",
            "**Le basculement tragique :** ce qui commence comme une comedie de salon vire au drame romantique quand l'innocente Rosette paie le prix du jeu.",
        ],
        "citations": [
            "« Tous les hommes sont menteurs, inconstants, faux, bavards, hypocrites, orgueilleux et laches... » (Camille)",
            "« Ah ! malheur a ceux qui mentent ! » (Perdican, scene finale)",
            "« Il est bien vrai que ce monde est un egoût sans fond... » (Camille)",
        ],
        "explication_lineaire": {
            "extrait": "Acte III, scene 8 — De « Adieu, Camille, retourne au couvent... » a « Elle est morte ! Adieu, Camille ! »",
            "mouvements": [
                "**Mouvement 1 — La rupture et l'aveu de l'amour :** Perdican prend acte du refus de Camille tout en revelant la profondeur de son attachement.",
                "**Mouvement 2 — L'intervention de Rosette et le cri fatal :** la presence de Rosette derriere le rideau expose la cruaute du jeu amoureux.",
                "**Mouvement 3 — Le choc tragique et la condamnation morale :** la mort de Rosette met fin aux faux-semblants dans une sentence definitive.",
            ],
            "procedes": (
                "Alternance d'imperatifs et d'interrogations directes, antithese entre l'amour vrai et l'orgueil, "
                "registre pathétique et tragique dans le denouement."
            ),
        },
        "sujet_dissert": {
            "sujet": "La parole au theatre est-elle avant tout un instrument de seduction et de manipulation ?",
            "problematique": "Comment la parole dramatique oscille-t-elle, chez Musset, entre pouvoir de manipulation et lieu d'une verite tragique qui echappe aux personnages ?",
            "plan": [
                "**I. La parole comme arme de jeu, de masque et de manipulation :** duels verbaux, faux-semblants, lettres et mises en scene pour susciter la jalousie.",
                "**II. Les limites et les pieges de la parole maitrisee :** les mots prononces a la legere engendrent des malentendus et blessent durablement (role de Rosette).",
                "**III. Quand la parole devient revelatrice d'une verite tragique :** l'aveu tardif et le constat final (« malheur a ceux qui mentent ») depassent le simple jeu.",
            ],
        },
        "quiz": {
            "q": "Quel role joue Rosette dans la dynamique tragique de la piece ?",
            "opts": [
                "Elle est prise au piege du jeu de jalousie entre Perdican et Camille",
                "Elle organise le mariage de Camille et Perdican",
                "Elle est la superieure du couvent de Camille",
            ],
            "ans": 0,
            "exp": "Rosette est utilisee par Perdican pour provoquer Camille ; elle entend l'aveu de Perdican a Camille et meurt de chagrin.",
        },
    },
    "Zola": {
        "titre": "Pot-Bouille",
        "auteur": "Emile Zola (1882)",
        "parcours": "Un produit bout : la famille bourgeoise dans la societe",
        "genre": "Roman naturaliste — Cycle des Rougon-Macquart",
        "couleur_principale": "#9A3412",
        "couleur_douce": "#FFEDD5",
        "emoji": "🏛️",
        "illustration_svg": """
        <svg viewBox="0 0 600 180" width="100%" height="150" xmlns="http://www.w3.org/2000/svg">
          <rect width="600" height="180" rx="14" fill="#FFF7ED"/>
          <rect x="70" y="25" width="150" height="130" rx="8" fill="#FFFFFF" stroke="#9A3412" stroke-width="2.5"/>
          <line x1="70" y1="68" x2="220" y2="68" stroke="#FDBA74" stroke-width="2"/>
          <line x1="70" y1="112" x2="220" y2="112" stroke="#FDBA74" stroke-width="2"/>
          <text x="145" y="52" text-anchor="middle" font-size="11" font-weight="bold" fill="#9A3412">FACADE RESPECTABLE</text>
          <text x="145" y="94" text-anchor="middle" font-size="10" fill="#7C2D12">Hypocrisie &amp; argent</text>
          <text x="145" y="136" text-anchor="middle" font-size="10" fill="#7C2D12">Adulteres &amp; rumeurs</text>
          <path d="M 240 90 L 310 90" stroke="#9A3412" stroke-width="3"/>
          <polygon points="310,84 322,90 310,96" fill="#9A3412"/>
          <rect x="335" y="38" width="205" height="104" rx="12" fill="#9A3412"/>
          <text x="437" y="72" text-anchor="middle" font-size="13" font-weight="bold" fill="#FFFFFF">NATURALISME (ZOLA)</text>
          <text x="437" y="96" text-anchor="middle" font-size="10.5" fill="#FFEDD5">L'immeuble comme laboratoire</text>
          <text x="437" y="116" text-anchor="middle" font-size="10.5" fill="#FFEDD5">de la bourgeoisie du XIXe</text>
        </svg>
        """,
        "resume": (
            "Le jeune Octave Mouret s'installe dans un bel immeuble bourgeois de la rue de Choiseul, "
            "a Paris. Derriere une facade de convenances, de religion et de respectabilite, le roman "
            "devoile les adulteres, les calculs d'argent, les mesquineries et l'hypocrisie des "
            "familles bourgeoises ainsi que la condition des domestiques."
        ),
        "axes_cles": [
            "**L'immeuble comme microcosme social :** un seul batiment concentre les travers de la bourgeoisie et les coulisses de la domesticite.",
            "**La critique de l'hypocrisie bourgeoise :** les apparences morales et conjugales masquent l'interet financier et les liaisons clandestines.",
            "**Le regard d'Octave Mouret :** jeune ambitieux qui observe, seduit et comprend les rouages du milieu bourgeois.",
            "**Esthetique naturaliste :** observation documentaire, descriptions precisement situees et determinisme social.",
        ],
        "citations": [
            "« C'etait la pourriture de la bourgeoisie cachee sous des tapis neufs. » (esprit du roman / satire de la facade)",
            "« Dans cet immeuble de pierre de taille, tout le monde se tenait et se cachait. »",
            "« Le mariage n'etait qu'une affaire. »",
        ],
        "explication_lineaire": {
            "extrait": "Chapitre I — L'arrivee d'Octave Mouret dans la cour et l'escalier de l'immeuble",
            "mouvements": [
                "**Mouvement 1 — L'entree dans un espace monumental et propret :** l'architecture inspire d'abord l'ordre et la dignite bourgeoise.",
                "**Mouvement 2 — Les premiers indices discordants :** bruits, odeurs de cuisine et regards des concierges (les Gourd) nuancent l'impression.",
                "**Mouvement 3 — L'horizon d'ambition d'Octave :** le decor devient le terrain d'observation et d'ascension du personnage.",
            ],
            "procedes": (
                "Descriptions architecturales et sensorielles, champs lexicaux de la pierre/proprete opposes "
                "aux coulisses, focalisation liee au regard d'Octave."
            ),
        },
        "sujet_dissert": {
            "sujet": "Le roman naturaliste cherche-t-il seulement a reproduire le reel ou a le denoncer ?",
            "problematique": "Comment Zola combine-t-il, dans Pot-Bouille, l'observation objective du milieu bourgeois et une satire mordante de ses hypocrisies ?",
            "plan": [
                "**I. Une ambition d'observation et de verite documentaire :** decrire precisement les lieux, les usages et les comportements sociaux.",
                "**II. Une satire ironique et critique de la bourgeoisie :** reveler l'envers du decor (argent, adulteres, fausse pudeur).",
                "**III. Un art romanesque qui dramatise le reel :** mise en scene, portraits contrastes et trajectoire d'Octave donnent une force symbolique au constat.",
            ],
        },
        "quiz": {
            "q": "Quelle est la critique centrale adressee a la famille bourgeoise dans Pot-Bouille ?",
            "opts": [
                "L'hypocrisie des apparences morales derriere laquelle se cachent argent et adulteres",
                "Le refus total de vivre en ville",
                "L'absence de toute hierarchie sociale",
            ],
            "ans": 0,
            "exp": "Pot-Bouille met en lumiere le contraste entre l'affichage de respectabilite et la realite des mœurs bourgeoises.",
        },
    },
    "Rimbaud": {
        "titre": "Cahier de Douai",
        "auteur": "Arthur Rimbaud (1870)",
        "parcours": "Emancipations creatrice",
        "genre": "Poesie lyrique, satirique et engagée (recueil de jeunesse)",
        "couleur_principale": "#0F766E",
        "couleur_douce": "#CCFBF1",
        "emoji": "🔥",
        "illustration_svg": """
        <svg viewBox="0 0 600 180" width="100%" height="150" xmlns="http://www.w3.org/2000/svg">
          <rect width="600" height="180" rx="14" fill="#F0FDFA"/>
          <rect x="55" y="34" width="165" height="112" rx="12" fill="#0F766E"/>
          <text x="137" y="76" text-anchor="middle" font-size="13" font-weight="bold" fill="#FFFFFF">REVOLTE &amp; LIBERTE</text>
          <text x="137" y="102" text-anchor="middle" font-size="10.5" fill="#CCFBF1">Refus des conventions</text>
          <text x="137" y="120" text-anchor="middle" font-size="10.5" fill="#CCFBF1">&amp; des guerres absurdes</text>
          <circle cx="300" cy="90" r="44" fill="#FFFFFF" stroke="#0F766E" stroke-width="2.5"/>
          <text x="300" y="86" text-anchor="middle" font-size="11" font-weight="bold" fill="#115E59">1870</text>
          <text x="300" y="104" text-anchor="middle" font-size="10" fill="#0F766E">Adolescence</text>
          <rect x="380" y="34" width="165" height="112" rx="12" fill="#FFFFFF" stroke="#5EEAD4" stroke-width="2.5"/>
          <text x="462" y="76" text-anchor="middle" font-size="13" font-weight="bold" fill="#115E59">CREATION POETIQUE</text>
          <text x="462" y="102" text-anchor="middle" font-size="10.5" fill="#0F766E">Images audacieuses,</text>
          <text x="462" y="120" text-anchor="middle" font-size="10.5" fill="#0F766E">ironie &amp; modernite</text>
        </svg>
        """,
        "resume": (
            "Compose en 1870 par un adolescent de quinze ans, le Cahier de Douai rassemble des poemes "
            "vibrants de liberté, d'errance, de satire sociale et d'indignation face a la guerre "
            "(avec des pieces celebres comme *Le Dormeur du val*, *Ma boheme*, *A la musique* ou *Venus anadyomene*)."
        ),
        "axes_cles": [
            "**L'emancipation par la marche et la nature :** vagabondage, sensations vives et liberté du poete face aux contraintes sociales.",
            "**La denonciation de la guerre et de l'injustice :** la chute tragique du *Dormeur du val* ou la satire des puissants.",
            "**La provocation et la modernite :** rupture avec l'esthetique sage ou idealisante, images fortes et contrastes saisissants.",
            "**La puissance du rythme et des sonorites :** alexandrins, enjambements, rejets et chutes poetiques.",
        ],
        "citations": [
            "« Je m'en allais, les poings dans mes poches crevees ; / Mon pardessus aussi devenait ideal... » (*Ma boheme*)",
            "« Il a deux trous rouges au cote droit. » (*Le Dormeur du val*)",
            "« Oh ! la route, la route ! » (elan de liberté et de depart)",
        ],
        "explication_lineaire": {
            "extrait": "*Le Dormeur du val* — Des premiers quatrains bucoliques jusqu'aux deux derniers vers",
            "mouvements": [
                "**Mouvement 1 — Un tableau naturel apparemment paisible :** lumiere, riviere et herbes composent un paysage idyllique.",
                "**Mouvement 2 — Le portrait d'un jeune homme endormi :** le sommeil semble doux et naturel (« souriant comme sourirait un enfant malade »).",
                "**Mouvement 3 — La revelation tragique du dernier vers :** la presence du sang et des « deux trous rouges » renverse brutalement le poeme.",
            ],
            "procedes": (
                "Champs lexicaux de la nature et du sommeil, comparaison paradoxale, enjambements et chute "
                "brutale qui transforme l'idylle en elegie anti-guerriere."
            ),
        },
        "sujet_dissert": {
            "sujet": "La poesie est-elle un moyen d'echapper au monde ou de le transformer ?",
            "problematique": "Comment Rimbaud, dans le Cahier de Douai, articule-t-il l'evasion lyrique et la révolte critique face au monde reel ?",
            "plan": [
                "**I. L'elan vers l'ailleurs et la liberté interieure :** la marche, la nature et la creation poetique comme espace d'emancipation.",
                "**II. Une confrontation frontale avec le reel :** satire, ironie et temoignage sur la societe et la guerre.",
                "**III. Renouveler le regard pour changer la vie :** par la force des images et des ruptures formelles, le poeme bouscule le lecteur.",
            ],
        },
        "quiz": {
            "q": "Quel effet produit le dernier vers du *Dormeur du val* (« Il a deux trous rouges au cote droit ») ?",
            "opts": [
                "Il revele brutalement que le jeune soldat est mort et transforme le sens du poeme",
                "Il annonce que le soldat se reveille joyeux",
                "Il marque la fin d'un poeme purement humoristique",
            ],
            "ans": 0,
            "exp": "La chute detruit l'illusion d'un simple sommeil dans la nature et donne au poeme sa portee tragique et anti-guerriere.",
        },
    },
    "La Boetie": {
        "titre": "Discours de la servitude volontaire",
        "auteur": "Etienne de La Boetie (ecrit vers 1548–1553)",
        "parcours": "Notre humanite : la pensee politique et la liberté",
        "genre": "Essai / Discours politique et moral (Renaissance)",
        "couleur_principale": "#1E3A8A",
        "couleur_douce": "#DBEAFE",
        "emoji": "⚖️",
        "illustration_svg": """
        <svg viewBox="0 0 600 180" width="100%" height="150" xmlns="http://www.w3.org/2000/svg">
          <rect width="600" height="180" rx="14" fill="#EFF6FF"/>
          <rect x="55" y="34" width="160" height="112" rx="12" fill="#1E3A8A"/>
          <text x="135" y="74" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">LE TYRAN N'A QUE</text>
          <text x="135" y="94" text-anchor="middle" font-size="12" font-weight="bold" fill="#93C5FD">LA FORCE QU'ON LUI</text>
          <text x="135" y="114" text-anchor="middle" font-size="12" font-weight="bold" fill="#93C5FD">DONNE</text>
          <path d="M 230 90 L 300 90" stroke="#1E3A8A" stroke-width="3"/>
          <polygon points="300,84 312,90 300,96" fill="#1E3A8A"/>
          <rect x="325" y="34" width="220" height="112" rx="12" fill="#FFFFFF" stroke="#93C5FD" stroke-width="2.5"/>
          <text x="435" y="72" text-anchor="middle" font-size="12" font-weight="bold" fill="#1E3A8A">LEVIER D'EMANCIPATION</text>
          <text x="435" y="96" text-anchor="middle" font-size="10.5" fill="#1E40AF">Cesser de servir, ne plus</text>
          <text x="435" y="114" text-anchor="middle" font-size="10.5" fill="#1E40AF">soutenir l'oppression</text>
        </svg>
        """,
        "resume": (
            "La Boetie s'interroge sur l'enigme politique majeure : comment un seul tyran peut-il "
            "asservir des millions d'hommes ? Il montre que la tyrannie repose sur l'habitude, "
            "l'aveuglement et la complicite des sujets : il suffit que le peuple cesse de consentir "
            "et de le soutenir pour que la domination s'effondre."
        ),
        "axes_cles": [
            "**Le paradoxe de la servitude volontaire :** le tyran n'a que deux yeux, deux mains et un corps ; son pouvoir vient de ceux qui le servent.",
            "**L'accoutumance et la perte de memoire :** l'habitude rend la servitude familiere et fait oublier la liberté naturelle.",
            "**La pyramide des complicites :** le tyran s'appuie sur des relais d'interets et de faveurs qui entretiennent l'obeissance.",
            "**La force de l'argumentation oratoire :** questions rhetoriques, analogies, anaphores et appel a la raison du lecteur.",
        ],
        "citations": [
            "« Soyez resolus de ne servir plus, et vous voila libres. »",
            "« C'est le peuple qui s'asservit et se coupe la gorge. »",
            "« La premiere raison pour laquelle les hommes servent volontiers est qu'ils naissent serfs et sont nourris tels. »",
        ],
        "explication_lineaire": {
            "extrait": "L'enigma du tyran unique et l'appel a refuser de servir",
            "mouvements": [
                "**Mouvement 1 — L'etonnement et le paradoxe initial :** comment un seul homme peut-il dominer tant de citoyens ?",
                "**Mouvement 2 — La demystification du tyran :** reduction physique du tyran et analyse de l'habitude/complicite.",
                "**Mouvement 3 — L'injonction liberatrice :** appel direct a ne plus fournir au tyran les moyens de sa puissance.",
            ],
            "procedes": (
                "Questions oratoires, hyperboles et antithèses, parallelisme et tonalite deliberative / "
                "exhortative."
            ),
        },
        "sujet_dissert": {
            "sujet": "La persuasion suffit-elle a faire triompher la liberté ?",
            "problematique": "Dans quelle mesure le discours argumentatif eclaire-t-il les ressorts de la servitude et encourage-t-il l'emancipation, sans pour autant effacer les obstacles concrets ?",
            "plan": [
                "**I. Convaincre par la raison et la prise de conscience :** nommer le mecanisme de la servitude volontaire brise l'illusion naturelle.",
                "**II. Mobiliser l'elan moral et collectif :** l'eloquence reveille le desir de liberte et montre que le pouvoir repose sur le consentement.",
                "**III. Les obstacles reels a l'emancipation :** peurs, interets materiels et habitudes ancrees montrent que prendre conscience est une etape decisive mais exigeante.",
            ],
        },
        "quiz": {
            "q": "Selon La Boetie, d'ou vient avant tout la puissance d'un tyran ?",
            "opts": [
                "De l'obeissance, de l'habitude et du soutien de ceux qu'il soumet",
                "D'une superiorite physique surnaturelle",
                "De l'impossibilite absolue de refuser d'obeir",
            ],
            "ans": 0,
            "exp": "La Boetie montre que le tyran tient sa force de ceux qui acceptent de le servir et d'entretenir son pouvoir.",
        },
    },
}

# ==============================================================================
# BARRE LATERALE : CHOIX DE L'OEUVRE & RUBRIQUE
# ==============================================================================
with st.sidebar:
    st.markdown("## 📖 Mon Bac de Francais")
    oeuvre_key = st.selectbox(
        "Choisis une œuvre :",
        list(OEUVRES.keys()),
        format_func=lambda k: f"{OEUVRES[k]['emoji']} {OEUVRES[k]['titre']}",
    )
    oeuvre = OEUVRES[oeuvre_key]

    st.divider()
    st.markdown("### ✅ Ma checklist revision")
    c1 = st.checkbox("Contexte & histoire litteraire", key=f"chk1_{oeuvre_key}")
    c2 = st.checkbox("Citations cles memorisees", key=f"chk2_{oeuvre_key}")
    c3 = st.checkbox("Plan de dissertation revise", key=f"chk3_{oeuvre_key}")
    c4 = st.checkbox("Explication lineaire preparee", key=f"chk4_{oeuvre_key}")
    score_chk = sum([c1, c2, c3, c4])
    st.progress(score_chk / 4)
    st.caption(f"Progression sur l'œuvre : {score_chk} / 4")

# ==============================================================================
# BANNIERE COLOREES & ILLUSTRATION D'OEUVRE
# ==============================================================================
st.markdown(
    f"""
    <div class="main-header">
        <div style="font-size: 0.85rem; letter-spacing: 1px; text-transform: uppercase; opacity: 0.9;">
            {oeuvre['parcours']} • {oeuvre['genre']}
        </div>
        <h1>{oeuvre['emoji']} {oeuvre['titre']}</h1>
        <div style="font-size: 1.05rem; opacity: 0.95;">{oeuvre['auteur']}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# ONGLETS COMPLETS : FICHES, DISSERTATION, COMMENTAIRE, ORAL, QUIZ
# ==============================================================================
tab_fiche, tab_dissert, tab_comm, tab_oral, tab_quiz = st.tabs([
    "🎨 Fiche & Illustration",
    "✍️ Dissertation",
    "🔍 Commentaire",
    "🎤 Oral du Bac",
    "⚡ Quiz",
])

# ------------------------------------------------------------------------------
# 1. FICHE OEUVRE, SCHEMA VISUEL & CITATIONS
# ------------------------------------------------------------------------------
with tab_fiche:
    st.markdown('<div class="card-white">', unsafe_allow_html=True)
    st.markdown("### 🖼️ Schema visuel de l'œuvre")
    st.markdown(oeuvre["illustration_svg"], unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    col_a, col_b = st.columns([1.2, 1])
    with col_a:
        st.markdown('<div class="card-white">', unsafe_allow_html=True)
        st.markdown("### 📌 Resume & repere essentiel")
        st.write(oeuvre["resume"])
        st.markdown("### 🎯 Axes majeurs a retenir")
        for axe in oeuvre["axes_cles"]:
            st.markdown(f'<div class="method-card">{axe}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_b:
        st.markdown('<div class="card-white">', unsafe_allow_html=True)
        st.markdown("### 💬 Citations incontournables")
        for cit in oeuvre["citations"]:
            st.markdown(f'<div class="quote-box">{cit}</div>', unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 2. ATELIER DISSERTATION
# ------------------------------------------------------------------------------
with tab_dissert:
    diss = oeuvre["sujet_dissert"]
    st.markdown('<div class="card-white">', unsafe_allow_html=True)
    st.markdown("### 📝 Sujet d'entrainement")
    st.markdown(f"**Sujet :** {diss['sujet']}")
    st.markdown(f"**Problematique :** *{diss['problematique']}*")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Afficher le plan detaille et les conseils de redaction", key=f"btn_diss_{oeuvre_key}"):
        st.session_state[f"show_diss_{oeuvre_key}"] = not st.session_state.get(f"show_diss_{oeuvre_key}", False)

    if st.session_state.get(f"show_diss_{oeuvre_key}", False):
        st.markdown('<div class="redaction-card">', unsafe_allow_html=True)
        st.markdown("### 🗂️ Architecture du devoir")
        for partie in diss["plan"]:
            st.markdown(f"- {partie}")
        st.markdown("---")
        st.markdown(
            "**Conseil de redaction :** commence chaque paragraphe par une **idee directrice claire**, "
            "appuie-toi sur des exemples precis de l'œuvre (personnages, scenes, episodes ou poemes) "
            "et formule une **transition** vers la partie suivante."
        )
        st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 3. ATELIER COMMENTAIRE LINEAIRE & COMPOSE
# ------------------------------------------------------------------------------
with tab_comm:
    comm = oeuvre["explication_lineaire"]
    st.markdown('<div class="card-white">', unsafe_allow_html=True)
    st.markdown("### 🔎 Extrait etude")
    st.markdown(f"**Passage :** {comm['extrait']}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="step-card">', unsafe_allow_html=True)
    st.markdown("### 🧭 Decoupage en mouvements")
    for mvt in comm["mouvements"]:
        st.markdown(f"- {mvt}")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="redaction-card">', unsafe_allow_html=True)
    st.markdown("### ✨ Procedes et methode de redaction")
    st.write(comm["procedes"])
    st.markdown(
        "**Formule de commentaire efficace :** *Citation courte* + *Nom du procede* + "
        "*Effet produit sur le lecteur ou la dramaturgie*."
    )
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 4. ATELIER ORAL DU BAC
# ------------------------------------------------------------------------------
with tab_oral:
    st.markdown('<div class="oral-card">', unsafe_allow_html=True)
    st.markdown("### ⏱️ Deroule de l'oral (30 min de preparation / 20 min de passage)")
    st.markdown(
        "1. **Lecture expressive (environ 1–2 min) :** soigne le rythme, les pauses et l'intonation.\n"
        "2. **Explication lineaire (environ 8 min) :** avance mouvement par mouvement en citant le texte.\n"
        "3. **Entretien sur l'œuvre (environ 10 min) :** justifie tes choix de lecture et relie l'extrait a l'ensemble de l'œuvre."
    )
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="card-white">', unsafe_allow_html=True)
    st.markdown("### 🎙️ Questions types de l'examinateur")
    st.markdown(f"- *Pourquoi cet extrait est-il important dans {oeuvre['titre']} ?*")
    st.markdown(f"- *Quel passage de {oeuvre['titre']} as-tu prefere lire et pourquoi ?*")
    st.markdown(f"- *Comment le parcours « {oeuvre['parcours']} » eclaire-t-il ton explication ?*")
    st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# 5. MINI-QUIZ INTERACTIF
# ------------------------------------------------------------------------------
with tab_quiz:
    q_data = oeuvre["quiz"]
    st.markdown('<div class="card-white">', unsafe_allow_html=True)
    st.markdown(f"### 🧠 Question sur *{oeuvre['titre']}*")
    st.write(q_data["q"])
    choix = st.radio("Choisis une reponse :", q_data["opts"], index=None, key=f"radio_fr_{oeuvre_key}")
    if st.button("Verifier ma reponse", key=f"btn_fr_{oeuvre_key}"):
        if choix is None:
            st.warning("Selectionne d'abord une proposition.")
        elif q_data["opts"].index(choix) == q_data["ans"]:
            st.success(f"Bravo ! {q_data['exp']}")
        else:
            st.error(f"Pas tout a fait. {q_data['exp']}")
    st.markdown("</div>", unsafe_allow_html=True)
