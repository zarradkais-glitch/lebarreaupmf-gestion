import matplotlib.pyplot as plt
import numpy as np
import streamlit as st

# ==============================================================================
# CONFIGURATION DE LA PAGE & THEME CLAIR ELEGANT
# ==============================================================================
st.set_page_config(
    page_title="Spe Maths 1ere (AEFE) — Atelier Visuel & DS",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

    .stApp {
        background-color: #FBF9F5;
        color: #1B2432;
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Fraunces', serif !important;
        color: #162238 !important;
    }

    .hero-banner {
        background: linear-gradient(135deg, #FFFFFF 0%, #F1EDE5 100%);
        border: 1px solid #E2DBD0;
        border-left: 5px solid #1E3A5F;
        border-radius: 14px;
        padding: 22px 26px;
        margin-bottom: 20px;
        box-shadow: 0 6px 20px rgba(22, 34, 56, 0.05);
    }

    .soft-card {
        background-color: #FFFFFF;
        border: 1px solid #E6E0D6;
        border-radius: 12px;
        padding: 18px 22px;
        margin-bottom: 14px;
        box-shadow: 0 3px 12px rgba(22, 34, 56, 0.04);
    }

    .formula-box {
        background-color: #F8F6F1;
        border: 1px solid #E5DEC9;
        border-radius: 10px;
        padding: 12px 16px;
        margin-bottom: 10px;
    }

    .tip-box {
        background-color: #EEF4FA;
        border-left: 4px solid #1E3A5F;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #162238;
    }

    .warn-box {
        background-color: #FDF3EE;
        border-left: 4px solid #C85A32;
        border-radius: 0 10px 10px 0;
        padding: 12px 16px;
        margin: 10px 0;
        color: #4A2213;
    }

    .redaction-box {
        background-color: #F3F9F6;
        border-left: 4px solid #2A6F54;
        border-radius: 0 10px 10px 0;
        padding: 16px 20px;
        margin: 12px 0;
        color: #143528;
    }

    .pill-tag {
        display: inline-block;
        background-color: #E8EEF5;
        color: #1E3A5F;
        font-weight: 600;
        font-size: 0.78rem;
        padding: 4px 10px;
        border-radius: 999px;
        margin-right: 6px;
        margin-bottom: 6px;
    }

    .stButton > button {
        background-color: #1E3A5F !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    .stButton > button:hover {
        background-color: #142842 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ==============================================================================
# PROGRAMME COMPLET DE PREMIERE GENERALE — SPECIALITE MATHEMATIQUES
# ==============================================================================
CHAPTERS = {
    "Second degre": {
        "display_title": "Second degre",
        "resume": (
            "Maitriser les formes developpee, canonique et factorisee d'un trinome "
            "$P(x) = ax^2 + bx + c$ ($a \\neq 0$), le discriminant $\\Delta$ et "
            "l'etude de signe pour les inequations et parametres."
        ),
        "notions": [
            "Passer de la forme developpee a la forme canonique puis factorisee",
            "Lire le sommet $S(\\alpha ; \\beta)$ et l'axe de symetrie $x = \\alpha$",
            "Calculer $\\Delta = b^2 - 4ac$ et determiner le nombre de racines",
            "Dresser un tableau de signes d'un trinome (signe de $a$ a l'exterieur des racines)",
            "Traiter les cas avec parametre $m$ (dont la verification $a \\neq 0$)",
        ],
        "formulas": [
            ("Forme canonique & sommet", "P(x) = a(x - \\alpha)^2 + \\beta \\quad \\text{avec } \\alpha = -\\frac{b}{2a}, \\; \\beta = P(\\alpha)"),
            ("Discriminant", "\\Delta = b^2 - 4ac"),
            ("Racines si \\Delta > 0", "x_1 = \\frac{-b - \\sqrt{\\Delta}}{2a}, \\quad x_2 = \\frac{-b + \\sqrt{\\Delta}}{2a}"),
            ("Somme & produit des racines", "x_1 + x_2 = -\\frac{b}{a}, \\quad x_1 x_2 = \\frac{c}{a}"),
        ],
        "reflex": (
            "Visualise la parabole : si $a > 0$, elle est tournee vers le haut (bol) ; "
            "si $a < 0$, vers le bas (cloche). Quand $\\Delta > 0$, $P(x)$ a le signe de $a$ "
            "**a l'exterieur** des racines et le signe oppose **entre** les racines."
        ),
        "pitfall": (
            "Lorsqu'un parametre $m$ est devant $x^2$, ne jamais appliquer $\\Delta$ directement "
            "sans verifier le cas ou le coefficient de $x^2$ s'annule."
        ),
        "exercises": {
            "Facile": {
                "title": "Forme canonique et racines d'un trinome",
                "statement": (
                    "Soit $f$ definie sur $\\mathbb{R}$ par $f(x) = 2x^2 - 8x + 6$. "
                    "Determiner la forme canonique de $f(x)$, les coordonnees du sommet, "
                    "puis resoudre $f(x) = 0$."
                ),
                "guide": [
                    "Etape 1 : Mets $2$ en facteur dans les deux premiers termes : $2(x^2 - 4x) + 6$.",
                    "Etape 2 : Reconnais $x^2 - 4x = (x - 2)^2 - 4$, puis simplifie.",
                    "Etape 3 : Factorise $f(x)$ pour resoudre $f(x) = 0$ sans calcul lourd.",
                ],
                "draft": [
                    "Pour tout reel $x$, on factorise par $2$ dans les deux premiers termes :",
                    "$$f(x) = 2(x^2 - 4x) + 6 = 2\\big[(x - 2)^2 - 4\\big] + 6 = 2(x - 2)^2 - 2$$",
                    "La forme canonique est $f(x) = 2(x - 2)^2 - 2$, donc le sommet est $S(2 ; -2)$.",
                    "Pour resoudre $f(x) = 0$ :",
                    "$$2(x - 2)^2 - 2 = 0 \\iff (x - 2)^2 = 1 \\iff x - 2 = 1 \\text{ ou } x - 2 = -1$$",
                    "On obtient donc $x = 3$ ou $x = 1$ ; l'ensemble solution est $\\mathcal{S} = \\{1 ; 3\\}$.",
                ],
            },
            "Moyen": {
                "title": "Position relative d'une parabole et d'une droite",
                "statement": (
                    "Soit $\\mathcal{P}$ la parabole d'equation $y = x^2 - 3x + 5$ et $(d)$ la droite "
                    "d'equation $y = 2x - 1$. Etudier la position relative de $\\mathcal{P}$ et $(d)$."
                ),
                "guide": [
                    "Etape 1 : Pose $d(x) = y_{\\mathcal{P}} - y_{(d)}$ afin d'etudier le signe de la difference.",
                    "Etape 2 : Calcule le discriminant $\\Delta$ du trinome obtenu.",
                    "Etape 3 : Traduis le signe de $d(x)$ en termes de position au-dessus ou en dessous.",
                ],
                "draft": [
                    "Pour tout reel $x$, on etudie le signe de la difference :",
                    "$$d(x) = (x^2 - 3x + 5) - (2x - 1) = x^2 - 5x + 6$$",
                    "Le discriminant vaut $\\Delta = (-5)^2 - 4 \\times 1 \\times 6 = 25 - 24 = 1 > 0$.",
                    "Les deux racines sont $x_1 = \\frac{5 - 1}{2} = 2$ et $x_2 = \\frac{5 + 1}{2} = 3$.",
                    "Comme $a = 1 > 0$, $d(x) > 0$ sur $]-\\infty ; 2[ \\cup ]3 ; +\\infty[$ et $d(x) < 0$ sur $]2 ; 3[$.",
                    "Conclusion : $\\mathcal{P}$ est strictement au-dessus de $(d)$ sur $]-\\infty ; 2[ \\cup ]3 ; +\\infty[$, "
                    "strictement en dessous sur $]2 ; 3[$, et les coupe aux abscisses $2$ et $3$.",
                ],
            },
            "Difficile": {
                "title": "Discussion selon un parametre reel (DS AEFE)",
                "statement": (
                    "Soit $m \\in \\mathbb{R}$. Determiner, suivant les valeurs de $m$, le nombre de "
                    "solutions reelles de l'equation $(E_m) : (m - 1)x^2 - 2mx + m + 2 = 0$."
                ),
                "guide": [
                    "Etape 1 : Regarde ce qui se passe quand $m - 1 = 0$, c'est-a-dire $m = 1$.",
                    "Etape 2 : Pour $m \\neq 1$, calcule $\\Delta(m)$ et factorise-le pour lire facilement son signe.",
                    "Etape 3 : Redige les intervalles de $m$ avec precision.",
                ],
                "draft": [
                    "**Cas $m = 1$ :** l'equation devient $-2x + 3 = 0$, soit une unique solution $x = \\frac{3}{2}$.",
                    "**Cas $m \\neq 1$ :** c'est une equation du second degre de discriminant :",
                    "$$\\Delta(m) = (-2m)^2 - 4(m - 1)(m + 2) = 4m^2 - 4(m^2 + m - 2) = -4m + 8 = 4(2 - m)$$",
                    "On etudie le signe de $\\Delta(m)$ :",
                    "- Si $m < 2$ (avec $m \\neq 1$) : $\\Delta(m) > 0$, donc **2 solutions reelles distinctes**.",
                    "- Si $m = 2$ : $\\Delta(m) = 0$, donc **1 solution reelle double**.",
                    "- Si $m > 2$ : $\\Delta(m) < 0$, donc **aucune solution reelle**.",
                ],
            },
        },
        "quiz": {
            "q": "Quel est le signe de $P(x) = -2(x - 1)(x + 4)$ sur l'intervalle $]-4 ; 1[$ ?",
            "opts": ["Strictement positif", "Strictement negatif", "Nul sur tout l'intervalle"],
            "ans": 0,
            "exp": "Les racines sont $-4$ et $1$. Comme $a = -2 < 0$, $P(x)$ est negatif a l'exterieur de $[-4 ; 1]$ et **strictement positif** entre $-4$ et $1$.",
        },
    },
    "Derivation & Etude de fonctions": {
        "display_title": "Derivation & Etude de fonctions",
        "resume": (
            "Relier nombre derive et pente de la tangente, appliquer les regles de derivation "
            "(produits, quotients, composees) et dresser tableaux de variations et d'extrema."
        ),
        "notions": [
            "Lire et calculer $f'(a)$ comme coefficient directeur de la tangente en $a$",
            "Ecrire l'equation de la tangente : $y = f'(a)(x - a) + f(a)$",
            "Deriver un produit $(uv)'$ et un quotient $(u/v)'$ sans erreur de signe",
            "Deriver une composee affine $x \\mapsto g(ax + b)$ et $\\sqrt{u}$",
            "Deduire les variations de $f$ du signe de $f'(x)$ et identifier les extrema",
        ],
        "formulas": [
            ("Equation de la tangente", "y = f'(a)(x - a) + f(a)"),
            ("Produit & quotient", "(uv)' = u'v + uv', \\qquad \\left(\\frac{u}{v}\\right)' = \\frac{u'v - uv'}{v^2} \\; (v \\neq 0)"),
            ("Puissance & racine", "(x^n)' = nx^{n-1}, \\qquad (\\sqrt{u})' = \\frac{u'}{2\\sqrt{u}} \\; (u > 0)"),
            ("Composee affine", "[g(ax + b)]' = a \\cdot g'(ax + b)"),
        ],
        "reflex": (
            "Avant d'etudier le signe de $f'(x)$, cherche toujours a **factoriser** : "
            "un produit ou un quotient permet un tableau de signes net et fiable."
        ),
        "pitfall": (
            "Dans $\\left(\\frac{u}{v}\\right)'$, le numerateur commence par $u'v - uv'$ "
            "(jamais $uv' - u'v$), et dans $(g(ax + b))'$, ne pas oublier le facteur $a$."
        ),
        "exercises": {
            "Facile": {
                "title": "Equation reduite d'une tangente",
                "statement": (
                    "Soit $f$ definie sur $\\mathbb{R}$ par $f(x) = x^3 - 2x + 1$. "
                    "Determiner l'equation reduite de la tangente $T$ a $\\mathcal{C}_f$ au point d'abscisse $1$."
                ),
                "guide": [
                    "Etape 1 : Calcule $f(1)$.",
                    "Etape 2 : Calcule $f'(x)$ puis $f'(1)$.",
                    "Etape 3 : Applique $y = f'(1)(x - 1) + f(1)$.",
                ],
                "draft": [
                    "On a $f(1) = 1^3 - 2(1) + 1 = 0$.",
                    "La fonction $f$ est derivable sur $\\mathbb{R}$ et $f'(x) = 3x^2 - 2$, donc $f'(1) = 3(1)^2 - 2 = 1$.",
                    "Une equation de la tangente $T$ est :",
                    "$$y = f'(1)(x - 1) + f(1) = 1(x - 1) + 0 = x - 1$$",
                    "L'equation reduite de $T$ est donc $y = x - 1$.",
                ],
            },
            "Moyen": {
                "title": "Sens de variation d'une fonction quotient",
                "statement": (
                    "Soit $f$ definie sur $]-1 ; +\\infty[$ par $f(x) = \\frac{2x - 1}{x + 1}$. "
                    "Calculer $f'(x)$ et en deduire le sens de variation de $f$."
                ),
                "guide": [
                    "Etape 1 : Pose $u(x) = 2x - 1$ et $v(x) = x + 1$, puis calcule leurs derivees.",
                    "Etape 2 : Applique $\\frac{u'v - uv'}{v^2}$ et simplifie le numerateur.",
                    "Etape 3 : Justifie le signe de $f'(x)$ sur $]-1 ; +\\infty[$.",
                ],
                "draft": [
                    "Sur $]-1 ; +\\infty[$, $u$ et $v$ sont derivables avec $v(x) \\neq 0$, $u'(x) = 2$ et $v'(x) = 1$.",
                    "$$f'(x) = \\frac{2(x + 1) - (2x - 1) \\times 1}{(x + 1)^2} = \\frac{2x + 2 - 2x + 1}{(x + 1)^2} = \\frac{3}{(x + 1)^2}$$",
                    "Pour tout $x > -1$, $(x + 1)^2 > 0$, donc $f'(x) > 0$.",
                    "La fonction $f$ est donc **strictement croissante** sur $]-1 ; +\\infty[$.",
                ],
            },
            "Difficile": {
                "title": "Produit avec racine carree et extremum (DS AEFE)",
                "statement": (
                    "Soit $g$ definie sur $]0 ; +\\infty[$ par $g(x) = (x - 2)\\sqrt{x}$. "
                    "Montrer que pour tout $x > 0$, $g'(x) = \\frac{3x - 2}{2\\sqrt{x}}$, "
                    "puis etudier les variations de $g$."
                ),
                "guide": [
                    "Etape 1 : Utilise $(uv)' = u'v + uv'$ avec $u(x) = x - 2$ et $v(x) = \\sqrt{x}$.",
                    "Etape 2 : Ecris $\\sqrt{x} = \\frac{2x}{2\\sqrt{x}}$ pour regrouper sur le denominateur commun $2\\sqrt{x}$.",
                    "Etape 3 : Resous $3x - 2 \\ge 0$ pour $x > 0$.",
                ],
                "draft": [
                    "Sur $]0 ; +\\infty[$, $u(x) = x - 2$ ($u'(x) = 1$) et $v(x) = \\sqrt{x}$ ($v'(x) = \\frac{1}{2\\sqrt{x}}$) sont derivables :",
                    "$$g'(x) = 1 \\cdot \\sqrt{x} + (x - 2) \\cdot \\frac{1}{2\\sqrt{x}} = \\frac{2x + x - 2}{2\\sqrt{x}} = \\frac{3x - 2}{2\\sqrt{x}}$$",
                    "Pour tout $x > 0$, $2\\sqrt{x} > 0$, donc $g'(x)$ est du signe de $3x - 2$.",
                    "Or $3x - 2 \\ge 0 \\iff x \\ge \\frac{2}{3}$.",
                    "Ainsi, $g$ est **decroisssante** sur $\\left]0 ; \\frac{2}{3}\\right]$ et **croissante** sur $\\left[\\frac{2}{3} ; +\\infty\\right[$, "
                    "avec un minimum atteint en $x = \\frac{2}{3}$.",
                ],
            },
        },
        "quiz": {
            "q": "Si $f'(3) = 0$, peut-on etre certain que $f$ admet un extremum local en $3$ ?",
            "opts": ["Oui, toujours", "Non, il faut que $f'(x)$ change de signe en $3$", "Seulement si $f(3) > 0$"],
            "ans": 1,
            "exp": "Une derivee nulle en $3$ n'est pas suffisante : il faut que $f'(x)$ **change de signe** autour de $3$.",
        },
    },
    "Fonction exponentielle": {
        "display_title": "Fonction exponentielle",
        "resume": (
            "Utiliser la definition $\\exp' = \\exp$ avec $\\exp(0) = 1$, les regles de calcul "
            "sur les exposants et la derivation de $x \\mapsto e^{u(x)}$."
        ),
        "notions": [
            "Connaitre les valeurs et proprietes de base : $e^0 = 1$, $e^1 = e$, $e^x > 0$ sur $\\mathbb{R}$",
            "Appliquer $e^{a+b} = e^a e^b$, $e^{a-b} = \\frac{e^a}{e^b}$ et $(e^a)^n = e^{na}$",
            "Resoudre equations et inequations par stricte croissance de $\\exp$",
            "Deriver $x \\mapsto e^{u(x)}$ avec la formule $u'(x)e^{u(x)}$",
        ],
        "formulas": [
            ("Proprietes algebriques", "e^{a+b} = e^a e^b, \\quad e^{a-b} = \\frac{e^a}{e^b}, \\quad (e^a)^n = e^{na}"),
            ("Signe & monotonie", "\\forall x \\in \\mathbb{R}, \\; e^x > 0 \\qquad e^a < e^b \\iff a < b"),
            ("Derivation composee", "[e^{u(x)}]' = u'(x)e^{u(x)}"),
        ],
        "reflex": (
            "Comme $e^X > 0$ pour tout reel $X$, tu peux toujours simplifier ou ignorer le "
            "signe de $e^X$ dans un tableau de signes."
        ),
        "pitfall": (
            "Ne jamais ecrire $e^{a+b} = e^a + e^b$, et ne pas oublier de multiplier par $u'(x)$ "
            "lors de la derivation de $e^{u(x)}$."
        ),
        "exercises": {
            "Facile": {
                "title": "Simplification et equation exponentielle",
                "statement": (
                    "Simplifier $A = \\frac{e^{3x} \\cdot e^{-x}}{e^x}$, puis resoudre dans "
                    "$\\mathbb{R}$ l'equation $e^{2x - 1} = e^3$."
                ),
                "guide": [
                    "Etape 1 : Additionne et soustrais les exposants pour simplifier $A$.",
                    "Etape 2 : Utilise l'egalite des exposants pour $e^{2x - 1} = e^3$.",
                ],
                "draft": [
                    "Pour tout $x \\in \\mathbb{R}$ :",
                    "$$A = e^{3x + (-x) - x} = e^x$$",
                    "De plus, comme la fonction exponentielle est strictement croissante sur $\\mathbb{R}$ :",
                    "$$e^{2x - 1} = e^3 \\iff 2x - 1 = 3 \\iff 2x = 4 \\iff x = 2$$",
                    "L'ensemble solution est $\\mathcal{S} = \\{2\\}$.",
                ],
            },
            "Moyen": {
                "title": "Etude des variations d'un produit avec exponentielle",
                "statement": (
                    "Soit $f$ definie sur $\\mathbb{R}$ par $f(x) = (x - 1)e^{-x}$. "
                    "Calculer $f'(x)$ et etudier le sens de variation de $f$."
                ),
                "guide": [
                    "Etape 1 : Deriver $(x - 1)e^{-x}$ comme un produit $u \\cdot v$ avec $v'(x) = -e^{-x}$.",
                    "Etape 2 : Factorise par $e^{-x}$.",
                    "Etape 3 : Conclus avec le signe de $2 - x$.",
                ],
                "draft": [
                    "Sur $\\mathbb{R}$, $f$ est derivable en tant que produit de fonctions derivables :",
                    "$$f'(x) = 1 \\cdot e^{-x} + (x - 1)(-e^{-x}) = (1 - x + 1)e^{-x} = (2 - x)e^{-x}$$",
                    "Comme $e^{-x} > 0$ pour tout $x \\in \\mathbb{R}$, $f'(x)$ a le signe de $2 - x$.",
                    "$f$ est donc **croissante** sur $]-\\infty ; 2]$ et **decroisssante** sur $[2 ; +\\infty[$, "
                    "avec un maximum egal a $f(2) = e^{-2}$.",
                ],
            },
            "Difficile": {
                "title": "Changement de variable et inequation (DS AEFE)",
                "statement": (
                    "Resoudre dans $\\mathbb{R}$ l'inequation $e^{2x} - 3e^x + 2 \\le 0$."
                ),
                "guide": [
                    "Etape 1 : Pose $X = e^x$ en precisant que $X > 0$.",
                    "Etape 2 : Factorise $X^2 - 3X + 2$ et resous $X^2 - 3X + 2 \\le 0$ pour $X > 0$.",
                    "Etape 3 : Reviens a $x$ en encadrant $e^x$.",
                ],
                "draft": [
                    "Posons $X = e^x > 0$. L'inequation s'ecrit :",
                    "$$X^2 - 3X + 2 \\le 0 \\iff (X - 1)(X - 2) \\le 0$$",
                    "Pour $X > 0$, ce produit est negatif ou nul lorsque $1 \\le X \\le 2$, soit $1 \\le e^x \\le 2$.",
                    "Par stricte croissance de la fonction exponentielle (avec $e^0 = 1$ et $e^{\\ln 2} = 2$) :",
                    "$$0 \\le x \\le \\ln 2$$",
                    "L'ensemble solution est $\\mathcal{S} = [0 ; \\ln 2]$.",
                ],
            },
        },
        "quiz": {
            "q": "Quelle est la derivee sur $\\mathbb{R}$ de $h(x) = e^{-3x}$ ?",
            "opts": ["$-3e^{-3x}$", "$e^{-3x}$", "$3e^{-3x}$"],
            "ans": 0,
            "exp": "Avec $u(x) = -3x$, $u'(x) = -3$, donc $[e^{-3x}]' = -3e^{-3x}$.",
        },
    },
    "Suites numeriques": {
        "display_title": "Suites numeriques",
        "resume": (
            "Etudier le sens de variation d'une suite, manipuler suites arithmetiques et "
            "geometriques, calculer des sommes et etudier des suites auxiliaires."
        ),
        "notions": [
            "Calculer les termes d'une suite explicite ou definie par recurrence $u_{n+1} = f(u_n)$",
            "Etudier les variations avec $u_{n+1} - u_n$ ou $\\frac{u_{n+1}}{u_n}$ (si termes $> 0$)",
            "Utiliser les formules du terme general et de la somme (arithmetique / geometrique)",
            "Demontrer qu'une suite auxiliaire $v_n$ est geometrique ou arithmetique",
        ],
        "formulas": [
            ("Suite arithmetique", "u_n = u_0 + nr, \\qquad S = \\text{nb de termes} \\times \\frac{\\text{premier} + \\text{dernier}}{2}"),
            ("Suite geometrique", "u_n = u_0 \\cdot q^n, \\qquad S = \\text{premier} \\times \\frac{1 - q^{\\text{nb de termes}}}{1 - q} \\; (q \\neq 1)"),
            ("Variations", "u_{n+1} - u_n > 0 \\implies \\text{croissante}"),
        ],
        "reflex": (
            "Compte toujours **le nombre de termes** : de l'indice $p$ a l'indice $n$ "
            "(avec $n \\ge p$), il y a $n - p + 1$ termes."
        ),
        "pitfall": (
            "Verifier l'indice de depart ($u_0$ ou $u_1$) avant d'ecrire $u_n$, et verifier "
            "que les termes sont strictement positifs avant d'utiliser un quotient."
        ),
        "exercises": {
            "Facile": {
                "title": "Sens de variation d'une suite explicite",
                "statement": (
                    "Soit $(u_n)_{n \\ge 0}$ definie par $u_n = 3n - n^2$. "
                    "Etudier le sens de variation de la suite $(u_n)$."
                ),
                "guide": [
                    "Etape 1 : Calcule $u_{n+1}$ en remplacant $n$ par $n + 1$.",
                    "Etape 2 : Calcule $u_{n+1} - u_n$ et reduis l'expression.",
                    "Etape 3 : Determine le signe de $u_{n+1} - u_n$ selon $n$.",
                ],
                "draft": [
                    "Pour tout entier naturel $n$ :",
                    "$$u_{n+1} - u_n = \\big[3(n + 1) - (n + 1)^2\\big] - (3n - n^2) = (3n + 3 - n^2 - 2n - 1) - 3n + n^2 = 2 - 2n$$",
                    "On a $2 - 2n \\ge 0 \\iff n \\le 1$, et $2 - 2n < 0$ pour tout $n \\ge 2$.",
                    "La suite $(u_n)$ est donc **strictement decroisssante a partir du rang $n = 1$**.",
                ],
            },
            "Moyen": {
                "title": "Somme des termes d'une suite geometrique",
                "statement": (
                    "Soit $(v_n)_{n \\ge 0}$ une suite geometrique de premier terme $v_0 = 16$ "
                    "et de raison $q = 0,5$. Calculer $S = v_0 + v_1 + \\dots + v_6$."
                ),
                "guide": [
                    "Etape 1 : Compte le nombre de termes de $v_0$ a $v_6$.",
                    "Etape 2 : Applique la formule de la somme d'une suite geometrique.",
                ],
                "draft": [
                    "De $v_0$ a $v_6$, il y a $6 - 0 + 1 = 7$ termes.",
                    "$$S = v_0 \\times \\frac{1 - q^7}{1 - q} = 16 \\times \\frac{1 - (0,5)^7}{1 - 0,5} = 32 \\times \\left(1 - \\frac{1}{128}\\right) = \\frac{127}{4} = 31,75$$",
                ],
            },
            "Difficile": {
                "title": "Suite auxiliaire geometrique (DS AEFE)",
                "statement": (
                    "Soit $(u_n)$ definie par $u_0 = 1$ et, pour tout $n \\ge 0$, "
                    "$u_{n+1} = \\frac{1}{3}u_n + 2$. On pose $v_n = u_n - 3$. "
                    "Montrer que $(v_n)$ est geometrique et exprimer $u_n$ en fonction de $n$."
                ),
                "guide": [
                    "Etape 1 : Exprime $v_{n+1} = u_{n+1} - 3$ en fonction de $u_n$.",
                    "Etape 2 : Factorise par $\\frac{1}{3}$ pour faire apparaitre $v_n$.",
                    "Etape 3 : Deduire l'expression explicite de $v_n$ puis de $u_n$.",
                ],
                "draft": [
                    "Pour tout $n \\ge 0$ :",
                    "$$v_{n+1} = u_{n+1} - 3 = \\frac{1}{3}u_n + 2 - 3 = \\frac{1}{3}u_n - 1 = \\frac{1}{3}(u_n - 3) = \\frac{1}{3}v_n$$",
                    "La suite $(v_n)$ est donc **geometrique** de raison $q = \\frac{1}{3}$ et de premier terme $v_0 = u_0 - 3 = -2$.",
                    "On en deduit $v_n = -2 \\left(\\frac{1}{3}\\right)^n$, puis :",
                    "$$u_n = v_n + 3 = 3 - 2 \\left(\\frac{1}{3}\\right)^n$$",
                ],
            },
        },
        "quiz": {
            "q": "Combien y a-t-il de termes dans la somme $u_2 + u_3 + \\dots + u_{10}$ ?",
            "opts": ["8 termes", "9 termes", "10 termes"],
            "ans": 1,
            "exp": "Il y a $10 - 2 + 1 = 9$ termes.",
        },
    },
    "Trigonometrie & Produit scalaire": {
        "display_title": "Trigonometrie & Produit scalaire",
        "resume": (
            "Reperer les angles sur le cercle trigonometrique, resoudre des equations simples, "
            "calculer un produit scalaire et appliquer Al-Kashi."
        ),
        "notions": [
            "Passer des degres aux radians et retrouver cosinus/sinus des angles usuels",
            "Utiliser $\\cos^2 x + \\sin^2 x = 1$ et les angles associes",
            "Calculer un produit scalaire par norme/cosinus, projection, coordonnees ou identite",
            "Appliquer le theoreme d'Al-Kashi dans un triangle quelconque",
        ],
        "formulas": [
            ("Produit scalaire", "\\vec{u} \\cdot \\vec{v} = \\|\\vec{u}\\|\\|\\vec{v}\\|\\cos(\\vec{u}, \\vec{v}) = xx' + yy'"),
            ("Identite de polarisation", "\\vec{u} \\cdot \\vec{v} = \\frac{1}{2}\\left(\\|\\vec{u} + \\vec{v}\\|^2 - \\|\\vec{u}\\|^2 - \\|\\vec{v}\\|^2\\right)"),
            ("Theoreme d'Al-Kashi", "a^2 = b^2 + c^2 - 2bc\\cos\\widehat{A}"),
        ],
        "reflex": (
            "Sur le cercle trigonometrique, l'axe des abscisses correspond au **cosinus** "
            "et l'axe des ordonnees au **sinus**."
        ),
        "pitfall": (
            "Ne pas oublier la periodicite $+ 2k\\pi$ ($k \\in \\mathbb{Z}$) lors de la "
            "resolution d'equations trigonometriques."
        ),
        "exercises": {
            "Facile": {
                "title": "Produit scalaire et orthogonalite",
                "statement": (
                    "Dans un repere orthonorme, on donne $\\vec{u}(3 ; -2)$ et $\\vec{v}(4 ; 6)$. "
                    "Calculer $\\vec{u} \\cdot \\vec{v}$ et verifier si les vecteurs sont orthogonaux."
                ),
                "guide": [
                    "Etape 1 : Calcule $xx' + yy'$.",
                    "Etape 2 : Conclure a l'aide de la caracterisation par produit scalaire nul.",
                ],
                "draft": [
                    "$$\\vec{u} \\cdot \\vec{v} = 3 \\times 4 + (-2) \\times 6 = 12 - 12 = 0$$",
                    "Le produit scalaire est nul, donc les vecteurs $\\vec{u}$ et $\\vec{v}$ **sont orthogonaux**.",
                ],
            },
            "Moyen": {
                "title": "Calcul d'une longueur avec Al-Kashi",
                "statement": (
                    "Dans un triangle $ABC$, on a $AB = 5$, $AC = 7$ et $\\widehat{BAC} = \\frac{\\pi}{3}$. "
                    "Calculer la longueur $BC$."
                ),
                "guide": [
                    "Etape 1 : Ecris la relation d'Al-Kashi exprimee en $BC^2$.",
                    "Etape 2 : Remplace $\\cos\\left(\\frac{\\pi}{3}\\right)$ par $\\frac{1}{2}$.",
                ],
                "draft": [
                    "D'apres le theoreme d'Al-Kashi dans le triangle $ABC$ :",
                    "$$BC^2 = AB^2 + AC^2 - 2 \\cdot AB \\cdot AC \\cos\\left(\\frac{\\pi}{3}\\right) = 25 + 49 - 2 \\times 5 \\times 7 \\times \\frac{1}{2} = 74 - 35 = 39$$",
                    "Comme $BC > 0$, on obtient $BC = \\sqrt{39}$.",
                ],
            },
            "Difficile": {
                "title": "Ensemble de points caracterise par un produit scalaire (DS AEFE)",
                "statement": (
                    "Soient $A$ et $B$ deux points distincts du plan. Determiner l'ensemble des points $M$ "
                    "tels que $\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = 0$."
                ),
                "guide": [
                    "Etape 1 : Interprete $\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = 0$ en termes d'angle droit.",
                    "Etape 2 : Relie le sommet d'un angle droit s'appuyant sur $[AB]$ au cercle de diametre $[AB]$.",
                ],
                "draft": [
                    "Si $M = A$ ou $M = B$, l'un des vecteurs est nul donc $\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = 0$.",
                    "Pour $M \\notin \\{A, B\\}$, $\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = 0$ equivaut a ce que "
                    "les droites $(MA)$ et $(MB)$ soient perpendiculaires.",
                    "L'ensemble des points $M$ cherches est donc **le cercle de diametre $[AB]$**.",
                ],
            },
        },
        "quiz": {
            "q": "Quelle est la valeur de $\\cos\\left(\\frac{5\\pi}{6}\\right)$ ?",
            "opts": ["$-\\frac{\\sqrt{3}}{2}$", "$\\frac{\\sqrt{3}}{2}$", "$-\\frac{1}{2}$"],
            "ans": 0,
            "exp": "Comme $\\frac{5\\pi}{6} = \\pi - \\frac{\\pi}{6}$, on a $\\cos\\left(\\frac{5\\pi}{6}\\right) = -\\cos\\left(\\frac{\\pi}{6}\\right) = -\\frac{\\sqrt{3}}{2}$.",
        },
    },
    "Probabilites conditionnelles & Variables aleatoires": {
        "display_title": "Probabilites conditionnelles & Variables aleatoires",
        "resume": (
            "Exploiter un arbre pondere, appliquer probabilites conditionnelles et totales, "
            "et calculer esperance, variance et ecart-type."
        ),
        "notions": [
            "Lire et completer un arbre pondere (somme des branches issues d'un noeud = $1$)",
            "Calculer $P(A \\cap B) = P(A) \\times P_A(B)$",
            "Appliquer la formule des probabilites totales",
            "Calculer $E(X)$, $V(X)$ et $\\sigma(X)$ pour une variable aleatoire discrete",
        ],
        "formulas": [
            ("Probabilite conditionnelle", "P_A(B) = \\frac{P(A \\cap B)}{P(A)} \\; (P(A) > 0), \\qquad P(A \\cap B) = P(A)P_A(B)"),
            ("Probabilites totales", "P(B) = \\sum P(A_i \\cap B)"),
            ("Esperance & variance", "E(X) = \\sum x_i p_i, \\qquad V(X) = E(X^2) - [E(X)]^2, \\qquad \\sigma(X) = \\sqrt{V(X)}"),
        ],
        "reflex": (
            "Le long d'une branche d'arbre, on **multiplie** ; entre plusieurs branches "
            "disjointes menant a un meme evenement, on **additionne**."
        ),
        "pitfall": (
            "Ne jamais confondre $P_A(B)$ (probabilite de $B$ sachant $A$) et $P_B(A)$ "
            "(probabilite de $A$ sachant $B$)."
        ),
        "exercises": {
            "Facile": {
                "title": "Intersection sur un arbre pondere",
                "statement": (
                    "Dans une urne, $40\\%$ des boules sont rouges ($R$) et $60\\%$ sont bleues ($B$). "
                    "Parmi les boules rouges, $25\\%$ portent un numero gagnant ($G$). Calculer $P(R \\cap G)$."
                ),
                "guide": [
                    "Etape 1 : Identifie $P(R) = 0,4$ et $P_R(G) = 0,25$.",
                    "Etape 2 : Multiplie les deux probabilites.",
                ],
                "draft": [
                    "On a $P(R) = 0,4$ et $P_R(G) = 0,25$.",
                    "$$P(R \\cap G) = P(R) \\times P_R(G) = 0,4 \\times 0,25 = 0,1$$",
                ],
            },
            "Moyen": {
                "title": "Esperance d'une variable aleatoire",
                "statement": (
                    "Une variable aleatoire $X$ prend les valeurs $-2$, $1$ et $5$ avec les "
                    "probabilites respectives $0,2$, $0,5$ et $0,3$. Calculer $E(X)$."
                ),
                "guide": [
                    "Etape 1 : Verifie que la somme des probabilites vaut $1$.",
                    "Etape 2 : Calcule $\\sum x_i p_i$.",
                ],
                "draft": [
                    "La somme des probabilites vaut $0,2 + 0,5 + 0,3 = 1$.",
                    "$$E(X) = (-2) \\times 0,2 + 1 \\times 0,5 + 5 \\times 0,3 = -0,4 + 0,5 + 1,5 = 1,6$$",
                ],
            },
            "Difficile": {
                "title": "Probabilite conditionnelle inversee (DS AEFE)",
                "statement": (
                    "Deux urnes $U_1$ et $U_2$ sont choisies au hasard avec probabilite $0,5$ chacune. "
                    "$U_1$ contient $3$ boules rouges et $1$ noire ; $U_2$ contient $1$ boule rouge et $3$ noires. "
                    "On tire une boule rouge : quelle est la probabilite qu'elle provienne de $U_1$ ?"
                ),
                "guide": [
                    "Etape 1 : Calcule $P(R)$ par la formule des probabilites totales.",
                    "Etape 2 : Calcule $P_R(U_1) = \\frac{P(U_1 \\cap R)}{P(R)}$.",
                ],
                "draft": [
                    "On a $P(U_1) = P(U_2) = 0,5$, $P_{U_1}(R) = \\frac{3}{4}$ et $P_{U_2}(R) = \\frac{1}{4}$.",
                    "D'apres la formule des probabilites totales :",
                    "$$P(R) = P(U_1)P_{U_1}(R) + P(U_2)P_{U_2}(R) = 0,5 \\times \\frac{3}{4} + 0,5 \\times \\frac{1}{4} = 0,375 + 0,125 = 0,5$$",
                    "On en deduit la probabilite conditionnelle recherchee :",
                    "$$P_R(U_1) = \\frac{P(U_1 \\cap R)}{P(R)} = \\frac{0,375}{0,5} = 0,75$$",
                ],
            },
        },
        "quiz": {
            "q": "Si $P(A) = 0,5$, $P(B) = 0,4$ et $A \\cap B = \\emptyset$, que vaut $P(A \\cup B)$ ?",
            "opts": ["$0,9$", "$0,2$", "$0,1$"],
            "ans": 0,
            "exp": "Comme $A$ et $B$ sont disjoints, $P(A \\cup B) = P(A) + P(B) = 0,5 + 0,4 = 0,9$.",
        },
    },
}


# ==============================================================================
# GRAPHIQUES VISUELS PAR CHAPITRE
# ==============================================================================
def render_visual(chapter_key: str):
    fig, ax = plt.subplots(figsize=(6.2, 3.2), dpi=120)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FCFBF9")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#9AA5B4")
    ax.spines["bottom"].set_color("#9AA5B4")
    ax.tick_params(colors="#334155", labelsize=9)

    if chapter_key == "Second degre":
        x = np.linspace(-1.5, 5.5, 300)
        y = (x - 1) * (x - 3)
        ax.plot(x, y, color="#1E3A5F", linewidth=2.3, label="P(x) = (x - 1)(x - 3)")
        ax.axhline(0, color="#64748B", linewidth=1)
        ax.scatter([1, 3, 2], [0, 0, -1], color=["#C85A32", "#C85A32", "#2A6F54"], zorder=5)
        ax.annotate("Sommet (2 ; -1)", xy=(2, -1), xytext=(2.45, -1.55), fontsize=8.5, color="#2A6F54")
        ax.set_title("Parabole (a > 0) et racines", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    elif chapter_key == "Derivation & Etude de fonctions":
        x = np.linspace(-1.0, 3.2, 300)
        y = 0.4 * (x - 1) ** 3 - 1.5 * (x - 1) + 1
        tang = -1.5 * (x - 1) + 1
        ax.plot(x, y, color="#1E3A5F", linewidth=2.3, label="Courbe C_f")
        ax.plot(x, tang, "--", color="#C85A32", linewidth=1.8, label="Tangente en x = 1")
        ax.scatter([1], [1], color="#C85A32", zorder=5)
        ax.set_ylim(-2.2, 4.0)
        ax.set_title("Tangente et pente f '(a)", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    elif chapter_key == "Fonction exponentielle":
        x = np.linspace(-2.5, 2.2, 300)
        ax.plot(x, np.exp(x), color="#1E3A5F", linewidth=2.3, label="y = exp(x)")
        ax.plot(x, np.exp(-x), "--", color="#2A6F54", linewidth=2.0, label="y = exp(-x)")
        ax.axhline(0, color="#64748B", linewidth=0.9)
        ax.scatter([0], [1], color="#C85A32", zorder=5)
        ax.set_ylim(-0.4, 7.2)
        ax.set_title("Exponentielles croissante et decroisssante", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    elif chapter_key == "Suites numeriques":
        n = np.arange(0, 9)
        u_n = 3 - 2 * (0.5**n)
        ax.plot(n, u_n, "o-", color="#1E3A5F", linewidth=2.2, markersize=6, label="u_n = 3 - 2(0,5)^n")
        ax.axhline(3, linestyle=":", color="#C85A32", linewidth=1.5, label="Palier = 3")
        ax.set_ylim(0, 3.7)
        ax.set_xlabel("Rang n", fontsize=9, color="#334155")
        ax.set_title("Evolution d'une suite terme a terme", fontsize=10.5, color="#162238", pad=10)
        ax.legend(frameon=False, fontsize=8.5)

    else:
        labels = ["P(A ∩ B)", "P(A ∩ B̄)", "P(Ā ∩ B)", "P(Ā ∩ B̄)"]
        vals = [0.24, 0.36, 0.16, 0.24]
        colors = ["#1E3A5F", "#4A77A8", "#2A6F54", "#94A3B8"]
        ax.bar(labels, vals, color=colors, width=0.52)
        ax.set_ylim(0, 0.48)
        ax.set_title("Repartition des probabilites (somme = 1)", fontsize=10.5, color="#162238", pad=10)

    plt.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ==============================================================================
# BARRE LATERALE : CHAPITRES & VALIDATION DES NOTIONS
# ==============================================================================
chapter_keys = list(CHAPTERS.keys())
chapter_titles = [CHAPTERS[k]["display_title"] for k in chapter_keys]

with st.sidebar:
    st.markdown("### Chapitres — Spe 1ere")
    selected_title = st.radio(
        "Selectionne un chapitre :",
        chapter_titles,
        label_visibility="collapsed",
    )
    selected_chapter = chapter_keys[chapter_titles.index(selected_title)]
    chapter_data = CHAPTERS[selected_chapter]

    st.divider()
    st.markdown("### Validation des notions")
    checked_count = 0
    for idx, notion in enumerate(chapter_data["notions"]):
        if st.checkbox(notion, key=f"notion_{selected_chapter}_{idx}"):
            checked_count += 1

    total_notions = len(chapter_data["notions"])
    st.progress(checked_count / total_notions)
    st.caption(f"{checked_count} / {total_notions} notions cochees")


# ==============================================================================
# CORPS PRINCIPAL
# ==============================================================================
st.markdown(
    f"""
    <div class="hero-banner">
        <span class="pill-tag">Premiere Generale • Specialite Mathematiques</span>
        <span class="pill-tag">Preparation DS AEFE & Bac</span>
        <h1 style="margin: 8px 0 6px 0; font-size: 2.05rem;">{chapter_data["display_title"]}</h1>
        <p style="margin: 0; color: #334155; font-size: 1rem;">{chapter_data["resume"]}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab_fiche, tab_exos, tab_quiz = st.tabs([
    "1. Fiche Visuelle & Notions",
    "2. Exercices Guides & Redaction Type",
    "3. Mini-Quiz Express",
])

# ------------------------------------------------------------------------------
# ONGLET 1 : FORMULES, REPERE VISUEL & REFLEXES
# ------------------------------------------------------------------------------
with tab_fiche:
    col_g, col_d = st.columns([1.25, 1])

    with col_g:
        st.markdown('<div class="soft-card">', unsafe_allow_html=True)
        st.markdown("### Formules essentielles")
        for label, latex_expr in chapter_data["formulas"]:
            st.markdown('<div class="formula-box">', unsafe_allow_html=True)
            st.markdown(f"**{label}**")
            st.latex(latex_expr)
            st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown(
            f'<div class="tip-box"><strong>Reflexe visuel :</strong> {chapter_data["reflex"]}</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            f'<div class="warn-box"><strong>Piege classique en DS :</strong> {chapter_data["pitfall"]}</div>',
            unsafe_allow_html=True,
        )

    with col_d:
        st.markdown('<div class="soft-card">', unsafe_allow_html=True)
        st.markdown("### Repere visuel")
        render_visual(selected_chapter)
        st.markdown("</div>", unsafe_allow_html=True)

        if checked_count < total_notions:
            st.info(
                "Conseil : valide les notions dans le menu de gauche avant de passer aux "
                "exercices difficiles pour bien ancrer les automatismes."
            )
        else:
            st.success("Toutes les notions de ce chapitre sont cochees : tu peux passer aux exercices !")

# ------------------------------------------------------------------------------
# ONGLET 2 : EXERCICES PROGRESSIFS, GUIDAGE ET REDACTION TYPE
# ------------------------------------------------------------------------------
with tab_exos:
    st.markdown("### Exercices progressifs (Facile / Moyen / Difficile)")
    diff_choice = st.segmented_control(
        "Choisis le niveau :",
        options=["Facile", "Moyen", "Difficile"],
        default="Moyen",
        key=f"seg_{selected_chapter}",
    )

    ex = chapter_data["exercises"][diff_choice]
    step_key = f"step_{selected_chapter}_{diff_choice}"
    draft_key = f"draft_{selected_chapter}_{diff_choice}"

    if step_key not in st.session_state:
        st.session_state[step_key] = 0
    if draft_key not in st.session_state:
        st.session_state[draft_key] = False

    st.markdown('<div class="soft-card">', unsafe_allow_html=True)
    st.markdown(f"**{ex['title']}** — *Niveau {diff_choice}*")
    st.markdown(ex["statement"])
    st.markdown("</div>", unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("Etape guidee suivante", key=f"b_step_{selected_chapter}_{diff_choice}", use_container_width=True):
            if st.session_state[step_key] < len(ex["guide"]):
                st.session_state[step_key] += 1
    with c2:
        if st.button("Afficher / masquer la redaction type", key=f"b_draft_{selected_chapter}_{diff_choice}", use_container_width=True):
            st.session_state[draft_key] = not st.session_state[draft_key]
    with c3:
        if st.button("Reinitialiser", key=f"b_rst_{selected_chapter}_{diff_choice}", use_container_width=True):
            st.session_state[step_key] = 0
            st.session_state[draft_key] = False

    for i in range(st.session_state[step_key]):
        st.markdown(f'<div class="tip-box">{ex["guide"][i]}</div>', unsafe_allow_html=True)

    if st.session_state[draft_key]:
        st.markdown('<div class="redaction-box">', unsafe_allow_html=True)
        st.markdown("**Idee de redaction propre :**")
        for block in ex["draft"]:
            if block.startswith("$$") and block.endswith("$$"):
                st.latex(block[2:-2].strip())
            else:
                st.markdown(block)
        st.markdown("</div>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# ONGLET 3 : MINI-QUIZ EXPRESS
# ------------------------------------------------------------------------------
with tab_quiz:
    st.markdown("### Mini-Quiz de verification")
    quiz = chapter_data["quiz"]

    st.markdown('<div class="soft-card">', unsafe_allow_html=True)
    st.markdown(f"**Question :** {quiz['q']}")
    ans = st.radio(
        "Selectionne une reponse :",
        quiz["opts"],
        index=None,
        key=f"q_radio_{selected_chapter}",
    )

    if st.button("Valider ma reponse", key=f"q_btn_{selected_chapter}"):
        if ans is None:
            st.warning("Choisis d'abord une proposition.")
        elif quiz["opts"].index(ans) == quiz["ans"]:
            st.success(f"Exact ! {quiz['exp']}")
        else:
            st.error(f"A revoir : {quiz['exp']}")
    st.markdown("</div>", unsafe_allow_html=True)
