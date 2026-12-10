"""9FR0 Paper 3 practice: Task 1 stimulus cards (one per sub-theme, set out like Pearson's) and Task 2 research-project prompts."""
from gen.model import Q, P

T1 = ["Level 5 (25–30): Takes the lead throughout; detailed, well-developed and justified opinions; perceptive analysis with precise facts, figures "
      "and examples from France or the French-speaking world; a wide range of complex language, highly accurate; fluent and spontaneous.",
      "Level 4 (19–24): Develops most answers with relevant examples and some analysis; frequent complex language with mostly accurate grammar; "
      "interaction sustained with occasional hesitation.",
      "Level 3 (13–18): Some developed answers, some analysis but often general knowledge; some variation of language; errors sometimes hinder; "
      "relies on the examiner to move on.",
      "Level 2 (7–12): Short, mostly descriptive answers with limited justification; repetitive language and frequent errors; limited interaction.",
      "Level 1 (1–6): Very limited, often irrelevant responses; minimal language.",
      "Note: Pearson marks Task 1 on three grids – knowledge and understanding of society and culture (AO4), accuracy and range of language (AO3) and "
      "interaction (AO1). The combined bands above summarise them; 0 marks for no rewardable language.",
      "Note: the candidate must say which statement they have chosen, answer the two printed questions and then discuss the wider theme, asking for "
      "the examiner's opinion and checking understanding."]
T2 = ["Level 6 (36–42): A clear, well-structured presentation that summarises at least two written sources and the key findings; discussion shows "
      "detailed, analytical and evaluative knowledge of the research; wide range of complex language, highly accurate; takes the lead and "
      "interacts naturally.",
      "Level 5 (29–35): Clear presentation with relevant findings; answers mostly developed with analysis; frequent complex language; good interaction.",
      "Level 4 (22–28): Presentation covers the sources with some findings; some analysis and justification; some complex language; errors occasionally hinder.",
      "Level 3 (15–21): Presentation mostly descriptive; knowledge of the research general; limited variation of language.",
      "Level 2 (8–14): Brief or poorly organised presentation; limited knowledge; frequent errors.",
      "Level 1 (1–7): Very limited presentation and responses.",
      "Note: Pearson marks Task 2 on four grids – independent research presentation (AO2), knowledge and understanding of society and culture (AO4), "
      "accuracy and range of language (AO3) and interaction (AO1). The combined bands above summarise them.",
      "Note: the research must be on a French-speaking country or community; it may relate to a theme but must not be based on a set work studied "
      "for Paper 2. The candidate gives the examiner a form listing the title, key findings and sources beforehand."]


def card(id, topic, theme, sub, a, a_cons, b, b_cons, qa, qb, content, d=4):
    text = (f"<b>Thème : {theme}</b><br><i>{sub}</i><br>Choisissez UNE des déclarations suivantes (A ou B) et préparez-vous à discuter de ce thème.<br><br>"
            f"<b>A.</b> {a}<br>Vous devez considérer :<br>• {a_cons[0]}<br>• {a_cons[1]}<br><br>"
            f"<b>B.</b> {b}<br>Vous devez considérer :<br>• {b_cons[0]}<br>• {b_cons[1]}")
    ms = T1 + [f"Note: teacher-examiner questions for A – 1 {qa[0]} 2 {qa[1]}", f"Note: teacher-examiner questions for B – 1 {qb[0]} 2 {qb[1]}"] + \
        [f"AO4: {c}" for c in content]
    return Q(id, topic, [P(text, 30, ms, d=d, lines=8)], also=["speaking-task1"], kind="card", title="Stimulus card")


def irp(id, title, ideas, sources, content, d=4):
    text = (f"<b>{title}</b><br>Prepare a two-minute presentation of your independent research project, referring to at least two written "
            "sources you have used. Then answer follow-up questions and discuss your research as a whole.<br><br>Ideas the examiner may raise:<br>"
            + "<br>".join(f"• {x}" for x in ideas) + "<br><br>Possible written sources: " + "; ".join(sources))
    return Q(id, "irp", [P(text, 42, T2 + [f"AO4: {c}" for c in content], d=d, lines=8)], kind="irp", title="Independent research project")


TH = {1: "Les changements dans la société française", 2: "La culture politique et artistique dans les pays francophones",
      3: "L’immigration et la société multiculturelle française", 4: "L’Occupation et la Résistance"}

QUESTIONS = [
    card("SP-01", "famille", TH[1], "Les changements dans les structures familiales",
         "Le mariage n’a plus d’avenir en France.", ["Votre opinion sur le mariage chez les jeunes Français.", "Les nouvelles formes de couple."],
         "Les familles recomposées sont aussi heureuses que les familles traditionnelles.", ["Les difficultés des familles recomposées.", "Les avantages de ces familles."],
         ["Pourquoi y a-t-il moins de mariages en France ?", "Que pensez-vous du PACS ?"], ["Quelles difficultés un enfant peut-il rencontrer dans une famille recomposée ?", "Qu’est-ce qui rend une famille heureuse, selon vous ?"],
         ["About 240,000 marriages and 200,000 PACS a year; average age at first marriage over 35.", "Same-sex marriage legal since 2013 ('mariage pour tous').",
          "Over 60% of births outside marriage; about 1.5 million children in blended families.", "Divorce by mutual consent without a judge since 2017."]),
    card("SP-02", "education", TH[1], "L’éducation",
         "L’école française favorise les enfants des milieux aisés.", ["Les inégalités à l’école.", "Les mesures prises pour les réduire."],
         "Le baccalauréat ne sert plus à rien.", ["La valeur du bac aujourd’hui.", "Les autres façons de réussir."],
         ["Pourquoi l’origine sociale influence-t-elle la réussite scolaire ?", "Que fait l’État pour aider les élèves défavorisés ?"],
         ["Que pensez-vous du bac réformé ?", "L’apprentissage est-il une bonne alternative ?"],
         ["PISA: France one of the OECD countries where social background most affects results.", "REP/REP+ priority zones; halved class sizes (CP/CE1) since 2017.",
          "Bac reform 2021: specialities, continuous assessment 40%, grand oral; over 90% pass rate.", "Apprenticeship boom: over 800,000 contracts a year."]),
    card("SP-03", "travail", TH[1], "Le monde du travail",
         "Les 35 heures ont été une bonne idée pour la France.", ["Votre opinion sur le temps de travail.", "L’équilibre entre vie professionnelle et vie privée."],
         "Les femmes ont aujourd’hui les mêmes chances que les hommes au travail.", ["L’égalité salariale.", "Les obstacles pour les femmes."],
         ["Faut-il travailler plus ou moins ?", "Que pensez-vous de la semaine de quatre jours ?"], ["Pourquoi les femmes gagnent-elles moins ?", "Comment améliorer la situation ?"],
         ["35-hour week (lois Aubry 1998–2000); RTT days.", "Droit à la déconnexion 2017; telework since the pandemic.",
          "Pay gap about 15% (24% overall); Index de l’égalité since 2019.", "Retirement age reform 2023 (62→64) and strikes."]),
    card("SP-04", "musique", TH[2], "La musique",
         "Le rap est la vraie voix de la jeunesse française.", ["L’importance du rap pour les jeunes.", "Les critiques du rap."],
         "Il faut protéger la chanson française.", ["Les quotas à la radio.", "L’influence de la musique anglo-saxonne."],
         ["Pourquoi le rap est-il si populaire ?", "Les paroles de rap sont-elles trop violentes ?"], ["Les quotas sont-ils encore utiles ?", "Quels artistes francophones écoutez-vous ?"],
         ["Rap the most streamed genre; France second biggest rap market.", "1994 Loi Toubon/quotas: 40% French songs on radio.",
          "Artists: Stromae, Aya Nakamura, Angèle, PNL, Orelsan.", "Fête de la Musique since 1982."]),
    card("SP-05", "medias", TH[2], "Les médias",
         "Les réseaux sociaux sont dangereux pour la démocratie.", ["Les fausses informations.", "Le rôle des réseaux sociaux dans la politique."],
         "La liberté de la presse est menacée en France.", ["L’indépendance des médias.", "Les attaques contre les journalistes."],
         ["Comment lutter contre les fake news ?", "Faut-il interdire les réseaux sociaux aux moins de 15 ans ?"], ["Qui possède les médias en France ?", "Que représente Charlie Hebdo ?"],
         ["2018 law against information manipulation during elections.", "2023 law: parental consent under 15 for social media.",
          "Media concentration: billionaires (Bolloré, Arnault) own many outlets.", "Charlie Hebdo attack 2015, 'Je suis Charlie'."]),
    card("SP-06", "festivals", TH[2], "Les festivals et les traditions",
         "Les festivals sont essentiels à l’économie française.", ["L’impact économique des festivals.", "Des exemples de festivals."],
         "Les traditions régionales sont en train de disparaître.", ["L’importance des traditions locales.", "La mondialisation."],
         ["Quel festival aimeriez-vous visiter ?", "Les festivals coûtent-ils trop cher ?"], ["Quelles traditions françaises connaissez-vous ?", "Comment les préserver ?"],
         ["Cannes (May), Avignon (July), Vieilles Charrues, Fête de la Musique.", "Culture worth about 2–3% of GDP; tourism.",
          "Regional traditions: Bretagne (fest-noz), Provence, carnival of Nice / Dunkirk.", "UNESCO: French gastronomic meal (2010), Paris bistros."]),
    card("SP-07", "immigration-positive", TH[3], "L’impact positif de l’immigration",
         "La France ne serait pas la France sans l’immigration.", ["L’apport culturel de l’immigration.", "Des exemples de personnalités."],
         "L’économie française a besoin des immigrés.", ["Les secteurs qui dépendent des travailleurs étrangers.", "Le vieillissement de la population."],
         ["Comment l’immigration a-t-elle enrichi la culture française ?", "Quels Français célèbres sont issus de l’immigration ?"],
         ["Dans quels métiers manque-t-on de travailleurs ?", "L’immigration peut-elle payer les retraites ?"],
         ["About 7 million immigrants (10% of population).", "Mbappé, Zidane, Omar Sy, Marie Curie, Aznavour.",
          "Shortage sectors: health, building, catering, care.", "Couscous among favourite dishes; rap and raï."]),
    card("SP-08", "integration", TH[3], "Répondre aux défis de l’immigration et de l’intégration",
         "L’intégration en France est un échec.", ["La situation dans les banlieues.", "Les discriminations."],
         "La laïcité aide à l’intégration.", ["La loi de 2004.", "La place des religions en France."],
         ["Pourquoi certains quartiers sont-ils marginalisés ?", "Comment lutter contre la discrimination ?"], ["Qu’est-ce que la laïcité ?", "Que pensez-vous de l’interdiction du voile à l’école ?"],
         ["2005 riots; 2023 riots after Nahel's death.", "Testing shows CVs with Arab names get fewer replies.",
          "1905 law separating Church and State; 2004 law on religious symbols; 2010 face-veil ban.", "Contrat d’intégration républicaine; French lessons."]),
    card("SP-09", "extreme-droite", TH[3], "L’extrême droite",
         "Le Rassemblement National est devenu un parti comme les autres.", ["L’évolution du parti.", "Ses électeurs."],
         "Les jeunes doivent s’engager contre le racisme.", ["Les associations antiracistes.", "Le rôle des jeunes."],
         ["Pourquoi le RN attire-t-il plus d’électeurs ?", "Qu’est-ce que la dédiabolisation ?"], ["Quelles actions contre le racisme connaissez-vous ?", "Les jeunes s’intéressent-ils à la politique ?"],
         ["Front National founded 1972; Le Pen in second round 2002; renamed RN 2018.", "Marine Le Pen 41.5% in 2022; RN first in 2024 European elections.",
          "Jordan Bardella and TikTok.", "SOS Racisme (1984), 'Touche pas à mon pote'."]),
    card("SP-10", "france-occupee", TH[4], "La France occupée",
         "Les Français ont surtout essayé de survivre pendant l’Occupation.", ["La vie quotidienne.", "Les difficultés de la population."],
         "Il est important d’enseigner l’histoire de la rafle du Vél d’Hiv.", ["La persécution des juifs.", "Le devoir de mémoire."],
         ["Comment était la vie quotidienne sous l’Occupation ?", "Qu’est-ce que la ligne de démarcation ?"], ["Que s’est-il passé en juillet 1942 ?", "Pourquoi faut-il se souvenir ?"],
         ["Defeat June 1940; demarcation line; whole country occupied Nov 1942.", "Rationing (1,200 calories), black market, curfew.",
          "Vél d’Hiv round-up 16–17 July 1942 by French police; about 76,000 Jews deported from France.", "Chirac 1995 speech."]),
    card("SP-11", "vichy", TH[4], "Le régime de Vichy",
         "Pétain a protégé les Français.", ["La politique de Vichy.", "La collaboration."],
         "Vichy n’était pas la France.", ["La responsabilité de l’État français.", "La mémoire de Vichy."],
         ["Pourquoi les Français faisaient-ils confiance à Pétain ?", "Qu’est-ce que la collaboration ?"], ["La France doit-elle s’excuser ?", "Comment parler de cette période aujourd’hui ?"],
         ["Armistice 22 June 1940; full powers to Pétain 10 July.", "Révolution nationale: Travail, Famille, Patrie.",
          "Statut des juifs Oct 1940 – not demanded by Germany; STO 1943; Milice.", "Pétain sentenced to death 1945, commuted."]),
    card("SP-12", "resistance", TH[4], "La Résistance",
         "Sans la Résistance, la France n’aurait pas été libérée.", ["Le rôle de la Résistance.", "Le rôle des Alliés."],
         "Les femmes ont joué un rôle essentiel dans la Résistance.", ["Exemples de résistantes.", "La reconnaissance de leur rôle."],
         ["Que faisaient les résistants ?", "Qui était Jean Moulin ?"], ["Pourquoi le rôle des femmes a-t-il été oublié ?", "Quelles résistantes connaissez-vous ?"],
         ["De Gaulle’s appeal 18 June 1940; Free French.", "Jean Moulin and the CNR (1943); maquis, sabotage before D-Day.",
          "Lucie Aubrac, Germaine Tillion, Josephine Baker; only 6 women of 1,038 Compagnons de la Libération.", "Women's vote 1944; Liberation of Paris August 1944."]),
    irp("IRP-01", "Le rôle de la Francophonie dans le monde",
        ["How many people speak French and where?", "What does the OIF do?", "Is French growing or declining?", "Your conclusion on its future."],
        ["Organisation internationale de la Francophonie report", "Le Monde article on French in Africa"],
        ["Around 320 million speakers; future growth in Africa.", "OIF: 88 member states and governments.", "Competition from English; Rwanda's switch to English as official language."]),
    irp("IRP-02", "Le Québec et la défense de la langue française",
        ["The Charte de la langue française (loi 101).", "Bill 96 (2022).", "Attitudes of young Québécois."],
        ["Office québécois de la langue française", "Le Devoir"],
        ["Loi 101 (1977): French in work, schools, signs.", "Referendums 1980 and 1995.", "Debate over anglicisms and immigrant integration."]),
    irp("IRP-03", "Les gilets jaunes : une révolte sociale ?",
        ["Causes (fuel tax).", "Methods and violence.", "Government response (grand débat)."],
        ["Le Figaro", "Libération"],
        ["Began November 2018 against carbon tax.", "Roundabouts occupation; Saturday protests.", "Macron's measures: €10bn, minimum wage increase."]),
    irp("IRP-04", "Le Sénégal : une démocratie africaine",
        ["Independence and Senghor.", "Elections and transitions.", "2024 crisis."], ["Jeune Afrique", "RFI"],
        ["Independence 1960; Senghor poet-president.", "Peaceful alternations 2000, 2012.", "2024 election of Bassirou Diomaye Faye after postponement crisis."]),
    irp("IRP-05", "Le cinéma de banlieue",
        ["La Haine and successors.", "Les Misérables (Ladj Ly 2019).", "Representation of young people."], ["Les Inrockuptibles", "Télérama"],
        ["Banlieue films as social commentary.", "Les Misérables César winner.", "Debate on stereotypes vs realism."]),
    irp("IRP-06", "La Martinique et l’héritage de l’esclavage",
        ["Abolition 1848 and Victor Schœlcher.", "Aimé Césaire and négritude.", "Chlordecone scandal."], ["France-Antilles", "Le Monde"],
        ["Slavery abolished 1848.", "Césaire: négritude, mayor of Fort-de-France.", "Loi Taubira 2001 recognises slavery as a crime against humanity."]),
    irp("IRP-07", "Le Tour de France et l’identité nationale",
        ["History since 1903.", "Economic impact.", "Doping scandals."], ["L’Équipe", "Ouest-France"],
        ["Created 1903 by L’Auto newspaper.", "Millions of roadside spectators; tourism.", "Festina 1998, Armstrong."]),
    irp("IRP-08", "Les femmes politiques en France",
        ["Parity law.", "Women leaders.", "Remaining obstacles."], ["Le Monde", "Haut Conseil à l’égalité"],
        ["Parity law 2000.", "Édith Cresson PM 1991; Élisabeth Borne 2022.", "Assemblée about 37% women."]),
]
