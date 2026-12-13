"""A* deep dives for Edexcel A-level French (9FR0): Occupation timeline, translation walkthrough,
grammar for AO3 and an annotated literary essay paragraph."""
from _svg import *
from _langkit import translation, timeline

TL = timeline([
    (1939.67, "Déclaration de guerre;|‘drôle de guerre’", "grey", 1, 0),
    (1940.47, "Appel du|18 juin", "blue", 1, 1),
    (1940.48, "Armistice|(22 juin)", "red", 1, 3),
    (1940.82, "Pleins pouvoirs à Pétain (juil.);|Montoire (oct.)", "orange", 2, 2),
    (1942.54, "Rafle du Vél' d'Hiv|(16–17 juil.)", "red", 2, 3),
    (1942.86, "Zone sud|occupée", "red", 2, 1),
    (1943.12, "STO", "orange", 2, 4),
    (1943.4, "CNR, Jean Moulin|(27 mai)", "blue", 3, 0),
    (1944.43, "Débarquement|(6 juin)", "green", 4, 3),
    (1944.65, "Libération de Paris|(25 août)", "green", 4, 1),
], [(1939.67, 1940.36, "", "grey"), (1940.47, 1944.65, "Occupation et Vichy", "orange"),
    (1944.65, 1945.4, "Libération", "green")], y0=1939, y1=1946, title="La France, 1939–1945", tick=1)
TL_CAPS = [
    "<b>1939–40</b>: après la ‘drôle de guerre’, l'offensive allemande de mai 1940 entraîne la défaite en six semaines. Le 18 juin, de Gaulle lance son appel depuis Londres ; le 22 juin, l'armistice coupe la France en deux zones.",
    "<b>Vichy</b>: le 10 juillet 1940, l'Assemblée vote les pleins pouvoirs à Pétain. Montoire (octobre 1940) ouvre la collaboration d'État ; le statut des Juifs, la rafle du Vél' d'Hiv par la police française (1942), puis le STO (1943) montrent un régime de plus en plus impliqué. En novembre 1942, toute la France est occupée.",
    "<b>La Résistance s'unifie</b>: Jean Moulin réunit les mouvements dans le Conseil national de la Résistance (27 mai 1943), avant d'être arrêté en juin 1943.",
    "<b>1944</b>: débarquement en Normandie (6 juin) et libération de Paris (25 août). Débat pour l'essai : la France fut-elle ‘un pays de résistants’ ? Le mythe gaulliste a été remis en question à partir des années 1970.",
]

TR = translation(
    [("If the government", "blue"), ("had invested more,", "purple"), ("young people", "green"), ("would not have had to", "orange"), ("leave the country.", "red")],
    [("Si le gouvernement", "blue"), ("avait investi davantage,", "purple"), ("les jeunes", "green"), ("n'auraient pas dû", "orange"), ("quitter le pays.", "red")],
    [(0, 0, 1), (1, 1, 2), (2, 2, 3), (3, 3, 4), (4, 4, 5)], "English → French, one structure at a time")
TR_CAPS = [
    "<b>Si</b> + subject: an impossible past condition is coming.",
    "After si, French uses the <b>plus-que-parfait</b> (avait investi), never a conditional and never a subjunctive. A very common error.",
    "General groups take the definite article: <b>les jeunes</b>.",
    "<b>would not have had to</b> → conditionnel passé of devoir: <b>n'auraient pas dû</b>. Ne…pas wraps around the auxiliary; the ending agrees with les jeunes.",
    "Infinitive after devoir: <b>quitter le pays</b> (quitter needs a direct object; ‘partir du pays’ would also work).",
]

DEEP = [
    dict(topic="france-occupee", title="L'Occupation : la chronologie",
         intro="Theme 4 is tested in Paper 1 (listening and reading) and in the speaking discussion (the Paper 2 essays are on your works). Speaking answers need <b>precise dates</b> and a judgement. Step through the years from defeat to Liberation.",
         blocks=[
             ("anim", "La France 1939–1945", TL, TL_CAPS),
             ("table", ["Pour évaluer", "Exemple"], [
                 ["Il serait faux de prétendre que…", "Il serait faux de prétendre que tous les Français aient résisté."],
                 ["Force est de constater que…", "Force est de constater que la police française a organisé la rafle."],
                 ["Bien que + subjonctif", "Bien que Vichy se soit présenté comme un ‘bouclier’, il a collaboré activement."],
             ]),
         ]),
    dict(topic="resistance", title="La Résistance dans son contexte",
         intro="Place the Resistance within the full chronology of the Occupation.",
         blocks=[
             ("anim", "La France 1939–1945", TL, TL_CAPS),
             ("table", ["Forme de résistance", "Exemples"], [
                 ["Extérieure", "La France libre de De Gaulle ; l'appel du 18 juin ; Radio Londres"],
                 ["Intérieure", "Mouvements (Combat, Libération, Francs-Tireurs) ; journaux clandestins ; maquis (après le STO)"],
                 ["Unification", "Jean Moulin et le CNR (1943) ; programme du CNR (1944)"],
             ]),
         ]),
    dict(topic="trans-fr", title="Translation into French: a worked sentence",
         intro="Watch a typical exam sentence translated chunk by chunk, with the structure each chunk tests.",
         blocks=[
             ("anim", "Translating a conditional sentence", TR, TR_CAPS),
             ("table", ["English trigger", "French structure", "Example"], [
                 ["It is necessary that…", "il faut que + subjonctif", "Il faut que les jeunes <b>puissent</b> voter."],
                 ["although", "bien que + subjonctif", "Bien qu'il <b>soit</b> riche, il travaille."],
                 ["when + future idea", "quand + futur", "Quand je <b>finirai</b> mes études, je voyagerai."],
                 ["It was built", "passif or on", "Il <b>a été construit</b> / <b>On l'a construit</b> en 1990."],
             ]),
         ]),
    dict(topic="grammar", title="Subjunctive and si-clauses: the A* patterns",
         intro="AO3 rewards a <b>range</b> of complex structures used accurately. These are the patterns examiners look for.",
         blocks=[
             ("table", ["Si-clause type", "Si + …", "Main clause", "Example"], [
                 ["1: real", "présent", "futur / présent / impératif", "Si j'étudie, je réussirai."],
                 ["2: unlikely", "imparfait", "conditionnel présent", "Si j'avais de l'argent, je voyagerais."],
                 ["3: impossible past", "plus-que-parfait", "conditionnel passé", "Si j'avais étudié, j'aurais réussi."],
             ]),
             ("table", ["Trigger", "Example with subjunctive"], [
                 ["Wish / necessity: vouloir que, il faut que", "Je veux qu'il <b>vienne</b>."],
                 ["Emotion: être content que, avoir peur que", "J'ai peur qu'il ne <b>soit</b> trop tard."],
                 ["Doubt: douter que, ne pas penser que", "Je ne pense pas que ce <b>soit</b> juste."],
                 ["Conjunctions: bien que, pour que, avant que, à moins que", "Avant qu'il ne <b>parte</b>…"],
                 ["Past subjunctive for a completed action", "Je suis content qu'elle <b>ait réussi</b>."],
             ]),
         ]),
    dict(topic="etranger", title="Un paragraphe de haut niveau, annoté",
         intro="The literary essay is marked for critical analysis (AO4) and language (AO3). Here is a top-band paragraph and why it scores.",
         blocks=[
             ("essay", "Analysez la manière dont Camus présente l'indifférence de Meursault. (Un paragraphe)", [
                 ("Dès l'incipit, « Aujourd'hui, maman est morte. Ou peut-être hier, je ne sais pas », Camus présente un narrateur dont l'indifférence choque le lecteur : la phrase courte et l'hésitation sur la date suggèrent que la mort de sa mère ne compte pas plus qu'un détail.", "AO4: a precise quotation analysed for both language and effect. AO3: relative dont."),
                 ("Pourtant, il serait réducteur de voir en Meursault un simple monstre. Le passé composé et les phrases juxtaposées traduisent plutôt un homme qui refuse de mentir sur ses sentiments, ce qui explique pourquoi la société le condamne.", "Counter-argument and a point about style (tense, syntax), linked to the theme of honesty."),
                 ("À la fin du roman, lorsqu'il s'ouvre « à la tendre indifférence du monde », l'indifférence devient une forme de lucidité absurde : bien qu'il soit condamné, Meursault se sent heureux. Si Camus avait voulu faire de lui un criminel ordinaire, il n'aurait pas donné tant d'importance à ce dernier moment de paix.", "Evaluation across the whole novel. Bien que + subjunctive and a type 3 si-clause show AO3 range."),
             ], "Top band: a developed argument, quotations analysed closely, and varied, accurate complex language."),
         ]),
]
