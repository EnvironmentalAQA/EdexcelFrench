"""Pearson Edexcel A level French (9FR0) topic tree, from the specification.

Papers:
  9FR0/01 Listening, reading and translation (80 marks, 2 hours, 40%): Section A listening 30 · Section B reading 30 ·
          Section C translation into English 20.  Themes 1-4.
  9FR0/02 Written response to works and translation (120 marks, 2 h 40, 30%): Section A translation into French 20 ·
          two 50-mark essays (300-350 words) - two literary texts, or one literary text and one film.
  9FR0/03 Speaking (72 marks, 21-23 minutes, 30%): Task 1 discussion on a theme from a stimulus card (30) · Task 2 independent
          research project presentation and discussion (42).
`kw` (regex, weight) pairs sort the real Pearson questions into topics within each section.
"""

import re

SECTIONS = [
    {"n": 1, "name": "Thème 1 · Les changements dans la société française", "short": "Société française", "papers": (1, 3), "letter": "1", "group": "Themes"},
    {"n": 2, "name": "Thème 2 · La culture politique et artistique dans les pays francophones", "short": "Culture", "papers": (1, 3), "letter": "2", "group": "Themes"},
    {"n": 3, "name": "Thème 3 · L’immigration et la société multiculturelle française", "short": "Immigration", "papers": (1, 3), "letter": "3", "group": "Themes"},
    {"n": 4, "name": "Thème 4 · L’Occupation et la Résistance", "short": "Occupation", "papers": (1, 3), "letter": "4", "group": "Themes"},
    {"n": 5, "name": "Translation and grammar", "short": "Translation", "papers": (1, 2), "letter": "T", "group": "Skills"},
    {"n": 6, "name": "Literary texts", "short": "Literary texts", "papers": (2,), "letter": "L", "group": "Set works"},
    {"n": 7, "name": "Films", "short": "Films", "papers": (2,), "letter": "F", "group": "Set works"},
    {"n": 8, "name": "Speaking", "short": "Speaking", "papers": (3,), "letter": "S", "group": "Skills"},
]
MODULES = SECTIONS
OPTIONS = {}
OPTION_NAME = {}
OPTION_GROUP = {}
HEADING = {}      # gen/pastidx.secs_of maps the printed section letter (A/B/C) instead

PAPERS = {
    1: {"code": "9FR0/01", "name": "Paper 1", "long": "Listening, reading and translation", "marks": 80, "time": "2 hours", "minutes": 120,
        "sections": (1, 2, 3, 4, 5), "layout": "Section A: listening (30 marks); Section B: reading (30 marks); Section C: translation into English (20 marks)."},
    2: {"code": "9FR0/02", "name": "Paper 2", "long": "Written response to works and translation", "marks": 120, "time": "2 hours 40 minutes", "minutes": 160,
        "sections": (5, 6, 7), "layout": "Section A: translation into French (20 marks); Sections B and C: two 50-mark essays of 300–350 words "
                                         "(two literary texts, or one literary text and one film)."},
    3: {"code": "9FR0/03", "name": "Paper 3", "long": "Speaking", "marks": 72, "time": "21–23 minutes (+5 min preparation)", "minutes": 23,
        "sections": (1, 2, 3, 4, 8), "layout": "Task 1: discussion on a theme from a stimulus card (30 marks); Task 2: presentation and discussion of "
                                                "your independent research project (42 marks)."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

LIT = [  # (slug, title, author) - the 9FR0 literary texts, in Pearson's order
    ("boule-de-suif", "Boule de Suif et autres contes de la guerre", "Guy de Maupassant"),
    ("la-place", "La Place", "Annie Ernaux"),
    ("ble-en-herbe", "Le Blé en herbe", "Colette"),
    ("chateau-de-ma-mere", "Le Château de ma mère", "Marcel Pagnol"),
    ("gone-du-chaaba", "Le Gone du Chaâba", "Azouz Begag"),
    ("mains-sales", "Les Mains sales", "Jean-Paul Sartre"),
    ("petits-enfants", "Les Petits Enfants du siècle", "Christiane Rochefort"),
    ("tartuffe", "Le Tartuffe", "Molière"),
    ("etranger", "L’Étranger", "Albert Camus"),
    ("no-et-moi", "No et moi", "Delphine de Vigan"),
    ("therese-desqueyroux", "Thérèse Desqueyroux", "François Mauriac"),
    ("si-longue-lettre", "Une si longue lettre", "Mariama Bâ"),
    ("sac-de-billes", "Un sac de billes", "Joseph Joffo"),
]
FILMS = [
    ("au-revoir-les-enfants", "Au revoir les enfants", "Louis Malle"),
    ("chocolat", "Chocolat", "Claire Denis"),
    ("cleo", "Cléo de 5 à 7", "Agnès Varda"),
    ("deux-jours", "Deux jours, une nuit", "Jean-Pierre et Luc Dardenne"),
    ("entre-les-murs", "Entre les murs", "Laurent Cantet"),
    ("intouchables", "Intouchables", "Olivier Nakache et Éric Toledano"),
    ("la-haine", "La Haine", "Mathieu Kassovitz"),
    ("vie-en-rose", "La Vie en rose", "Olivier Dahan"),
    ("dernier-metro", "Le Dernier Métro", "François Truffaut"),
    ("choristes", "Les Choristes", "Christophe Barratier"),
    ("400-coups", "Les 400 coups", "François Truffaut"),
    ("long-dimanche", "Un long dimanche de fiançailles", "Jean-Pierre Jeunet"),
]
WORKS = [s for s, _, _ in LIT + FILMS]
WORK_TITLE = {s: f"{t} ({a})" for s, t, a in LIT + FILMS}
# words that identify each work in Pearson's stems (titles are printed with varying capitals and apostrophes)
WORK_KW = {"boule-de-suif": r"boule de suif|maupassant", "la-place": r"la place|ernaux", "ble-en-herbe": r"bl[ée] en herbe|colette",
           "chateau-de-ma-mere": r"ch[âa]teau de ma m[èe]re|pagnol", "gone-du-chaaba": r"gone du cha|begag", "mains-sales": r"mains sales|sartre",
           "petits-enfants": r"petits enfants du si|rochefort", "tartuffe": r"tartuffe|moli[èe]re", "etranger": r"tranger|camus",
           "no-et-moi": r"no et moi|vigan", "therese-desqueyroux": r"desqueyroux|mauriac", "si-longue-lettre": r"si longue lettre|mariama",
           "sac-de-billes": r"sac de billes|joffo", "au-revoir-les-enfants": r"au revoir les enfants|malle", "chocolat": r"chocolat|claire denis",
           "cleo": r"cl[ée]o de 5|varda", "deux-jours": r"deux jours|dardenne", "entre-les-murs": r"entre les murs|cantet",
           "intouchables": r"intouchables|nakache|toledano", "la-haine": r"la haine|kassovitz", "vie-en-rose": r"vie en rose|dahan",
           "dernier-metro": r"dernier m[ée]tro", "choristes": r"choristes|barratier", "400-coups": r"400 coups",
           "long-dimanche": r"long dimanche|jeunet"}

_T = [
    ("1.1", "famille", "Les changements dans les structures familiales", 1,
     "Changing family structures in France: attitudes to marriage, the PACS (1999) and cohabitation, divorce, same-sex marriage (2013), single-parent and "
     "blended families (familles recomposées), the falling marriage rate and the birth rate.",
     [(r"famill|mariage|pacs|divorc|couple|enfants|parents|grands-parents|monoparental|recompos|naissance|papa|maman", 5)]),
    ("1.2", "education", "L’éducation", 1,
     "Education: the French school system (école, collège, lycée, baccalauréat, grandes écoles), school reforms and rhythms, inequality and the "
     "zones d’éducation prioritaire, secularism (laïcité) in schools, student life and pressures.",
     [(r"[ée]cole|[ée]l[èe]ve|lyc[ée]e|coll[èe]ge|bac(calaur[ée]at)?\b|enseign|professeur|scolaire|[ée]tudiant|universit|[ée]ducation|devoirs", 5)]),
    ("1.3", "travail", "Le monde du travail", 1,
     "The world of work: youth unemployment, the 35-hour week, work–life balance, gender equality and the pay gap, strikes and unions, new "
     "technology and teleworking.",
     [(r"travail|emploi|ch[ôo]mage|salari|entreprise|syndicat|gr[èe]ve|m[ée]tier|bureau|t[ée]l[ée]travail|35 heures|patron|retraite", 5)]),
    ("2.1", "musique", "La musique", 2,
     "Music in France and the francophone world: chanson française, rap and its role for young people, Fête de la Musique, quotas for French-language "
     "songs on the radio, artists such as Stromae and Aya Nakamura.",
     [(r"musique|chanson|chanteu|rap\b|concert|album|stromae|artiste|festival de musique|f[êe]te de la musique|clip", 6)]),
    ("2.2", "medias", "Les médias", 2,
     "The media: the press, television and radio, social networks and young people, freedom of expression (Charlie Hebdo), fake news, the media in "
     "francophone countries.",
     [(r"m[ée]dias|journal|presse|t[ée]l[ée]|radio|r[ée]seaux sociaux|internet|num[ée]rique|charlie|libert[ée] d.expression|fausses nouvelles|information", 6)]),
    ("2.3", "festivals", "Les festivals et les traditions", 2,
     "Festivals and traditions: national festivals (14 juillet), regional and religious traditions, Carnaval (Nice, Martinique), the Festival de Cannes "
     "and Avignon, the Printemps de Bourges, gastronomy and their economic and cultural importance.",
     [(r"festival|f[êe]te|tradition|carnaval|14 juillet|cannes|avignon|bourges|c[ée]l[ée]br|patrimoine|gastronom", 6)]),
    ("3.1", "immigration-positive", "L’impact positif de l’immigration sur la société française", 3,
     "The positive impact of immigration: the contribution of immigrants to the economy and public services, cultural enrichment (food, music, sport, "
     "language), figures from immigrant backgrounds.",
     [(r"immigr|[ée]tranger|enrichi|apport|diversit|contribu|origine", 5)]),
    ("3.2", "integration", "Répondre aux défis de l’immigration et l’intégration en France", 3,
     "The challenges of immigration and integration: the banlieues and marginalisation, discrimination in housing and jobs, communautarisme, "
     "laïcité and the headscarf debate, government integration policies, sans-papiers and asylum.",
     [(r"int[ée]gr|banlieue|cit[ée]|discrimin|marginal|communaut|voile|la[ïi]cit|sans-papiers|r[ée]fugi[ée]|asile|migrant", 6)]),
    ("3.3", "extreme-droite", "L’extrême droite", 3,
     "The rise of the far right: the Front National / Rassemblement National, Jean-Marie and Marine Le Pen, its policies, support from young people "
     "and the working class, opposition and public attitudes.",
     [(r"extr[êe]me droite|front national|rassemblement national|le pen|racis|x[ée]nophob|[ée]lection|vote|parti", 7)]),
    ("4.1", "france-occupee", "La France occupée", 4,
     "Occupied France: the defeat of 1940, the demarcation line, daily life under the Occupation (rationing, curfew, the black market), collaboration "
     "and denunciation, the persecution of the Jews and the Vel d’Hiv round-up (1942).",
     [(r"occup|allemand|ligne de d[ée]marcation|1940|rationnement|march[ée] noir|d[ée]nonc|juifs|vel d.hiv|rafle|nazi|guerre", 7)]),
    ("4.2", "vichy", "Le régime de Vichy", 4,
     "The Vichy regime: Pétain and the armistice, the Révolution nationale (Travail, Famille, Patrie), Laval, collaboration with Germany, propaganda, "
     "anti-Semitic laws, the STO (forced labour).",
     [(r"vichy|p[ée]tain|laval|collabor|r[ée]volution nationale|travail, famille|sto\b|propagande|mar[ée]chal", 8)]),
    ("4.3", "resistance", "La Résistance", 4,
     "The Resistance: de Gaulle’s appeal of 18 June 1940 and the Free French, Jean Moulin and the CNR, the maquis, sabotage and clandestine press, "
     "women in the Resistance, the Liberation (1944) and the épuration.",
     [(r"r[ée]sistan|de gaulle|18 juin|jean moulin|maquis|sabotage|clandestin|lib[ée]ration|france libre|1944|[ée]puration", 8)]),
    ("T.1", "trans-en", "Translation into English", 5,
     "Paper 1 Section C: translating a French passage of about 100 words into English (20 marks, one per section of language).",
     [(r"translate", 8)]),
    ("T.2", "trans-fr", "Translation into French", 5,
     "Paper 2 Section A: translating an English passage into French (20 marks, one per section) - accuracy of grammar is essential.",
     [(r"traduisez", 8)]),
    ("T.3", "grammar", "Grammar for A level", 5,
     "The grammar Pearson lists for A level: the subjunctive, conditional and compound tenses, the passive, the past historic (recognition), pronouns "
     "(y, en, order), relative pronouns (dont, lequel), si-clauses, agreement of the past participle.",
     [(r"\bgrammar\b", 1)]),
]
for i, (slug, title, author) in enumerate(LIT, 1):
    _T.append((f"L.{i}", slug, title, 6, f"{title} by {author} - plot, characters, themes, context and the writer's techniques.",
               [(WORK_KW[slug], 20)]))
for i, (slug, title, author) in enumerate(FILMS, 1):
    _T.append((f"F.{i}", slug, title, 7, f"{title}, directed by {author} - plot, characters, themes, context and cinematography.",
               [(WORK_KW[slug], 20)]))
_T += [
    ("S.1", "speaking-task1", "Task 1: discussion on a theme", 8,
     "A stimulus card with two statements (A or B) on a sub-theme; 5 minutes' preparation; 6–7 minutes' discussion: the two printed questions, "
     "then the wider theme.",
     [(r"stimulus|d[ée]claration", 5)]),
    ("S.2", "irp", "Task 2: independent research project", 8,
     "Your own research on a French-speaking country or community: a 2-minute presentation drawing on at least two written sources, then "
     "follow-up questions and a wider discussion (about 10–11 minutes).",
     [(r"research|recherche", 5)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": None, "group": s["group"], "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
