"""9FR0 Paper 1 practice helpers and Section C (translation into English).
Listening is in bank/q_listen.py (transcripts read aloud on the site by the browser's French voice), reading in bank/q_read.py.
Answers to listening and reading are given in French, as Pearson's mark schemes do; any wording that conveys the point scores."""
from gen.model import Q, P


def mc(text, options, right, why="", d=2):
    """A 'cochez la bonne case' item: four options, one mark.  The options are shuffled (seeded by the question text, so the
    order is stable between builds) and the key follows the right answer."""
    import random, zlib
    good = options["ABCD".index(right)]
    options = options[:]
    random.Random(zlib.crc32(text.encode("utf-8"))).shuffle(options)
    right = "ABCD"[options.index(good)]
    opts = "<br>".join(f"<b>{l}</b> {o}" for l, o in zip("ABCD", options))
    return P(f"{text}<br>{opts}", 1, [f"{right}" + (f" – {why}" if why else "")], d=d, lines=1)


def S(text, marks, pts, d=3, lines=None):
    return P(text, marks, pts, d=d, lines=lines if lines is not None else 2 * marks)


def TR(id, topic, also, intro, sections, d=4, into="en"):
    """A points-based translation: `sections` are (source text, accepted rendering) pairs, one mark each."""
    src = " ".join(a for a, _ in sections)
    pts = [f"{a.strip()} → {b}" for a, b in sections]
    note = ("Note: one mark for each correct section. Every word must be rendered; tenses and meaning must be kept. Accept any natural "
            "alternative that conveys the same meaning.") if into == "en" else \
           ("Note: one mark for each correct section. Verb endings, agreements of adjectives and past participles must be correct; "
            "non-grammatical accent and spelling slips are tolerated unless they cause ambiguity (ou / où, a / à).")
    return Q(id, topic, [P(f"{intro}<br><br>{src}", len(sections), pts + [note], d=d, lines=16)], also=also, kind="trans_" + into,
             title="Translation into English" if into == "en" else "Translation into French")


QUESTIONS = [
    TR("TE-01", "trans-en", ["festivals"], "Translate the following text about a festival in Nice into English.", [
        ("Chaque année en février,", "Every year in February"), ("des milliers de touristes", "thousands of tourists"), ("viennent à Nice", "come to Nice"),
        ("pour assister au Carnaval,", "to attend / watch the Carnival"), ("une fête qui existe", "a festival which has existed"), ("depuis le Moyen Âge.", "since the Middle Ages"),
        ("Pendant deux semaines,", "For two weeks"), ("des chars décorés", "decorated floats"), ("défilent dans les rues", "parade through the streets"),
        ("et les spectateurs se lancent", "and the spectators throw at each other"), ("des fleurs et des confettis.", "flowers and confetti"),
        ("Le thème change tous les ans", "The theme changes every year"), ("et les artistes", "and the artists"), ("se moquent souvent", "often make fun of"),
        ("des hommes politiques.", "politicians"), ("Bien que la fête coûte cher", "Although the festival is expensive"), ("à la ville,", "for the city"),
        ("elle rapporte beaucoup plus", "it brings in much more"), ("aux hôtels et aux restaurants", "for hotels and restaurants"), ("de la région.", "in the region")], d=3),
    TR("TE-02", "trans-en", ["travail"], "Translate the following text about working from home into English.", [
        ("Depuis la crise sanitaire,", "Since the health crisis"), ("le télétravail", "working from home / teleworking"), ("est devenu une habitude", "has become a habit"),
        ("pour des millions de salariés.", "for millions of employees"), ("Beaucoup apprécient", "Many appreciate / like"), ("de ne plus perdre de temps", "no longer wasting time"),
        ("dans les transports", "on transport / commuting"), ("et de pouvoir s’occuper", "and being able to look after"), ("de leurs enfants.", "their children"),
        ("Cependant,", "However"), ("certains se sentent isolés", "some feel isolated"), ("et regrettent", "and miss / regret"), ("les échanges avec leurs collègues.", "contact with their colleagues"),
        ("Les entreprises,", "Companies"), ("quant à elles,", "for their part"), ("craignent que", "fear that"), ("les jeunes employés", "young employees"),
        ("n’apprennent pas", "do not / will not learn"), ("aussi vite", "as quickly"), ("qu’au bureau.", "as in the office")], d=4),
    TR("TE-03", "trans-en", ["resistance"], "Translate the following text about a résistante into English.", [
        ("Lucie Aubrac", "Lucie Aubrac"), ("était professeure d’histoire", "was a history teacher"), ("lorsque la guerre a éclaté.", "when the war broke out"),
        ("Dès 1940,", "As early as 1940"), ("elle a refusé", "she refused"), ("d’accepter la défaite", "to accept the defeat"), ("et a fondé,", "and founded"),
        ("avec son mari,", "with her husband"), ("un mouvement de résistance", "a resistance movement"), ("à Lyon.", "in Lyon"), ("En 1943,", "In 1943"),
        ("alors qu’elle était enceinte,", "while she was pregnant"), ("elle a organisé l’attaque", "she organised the attack (on)"), ("d’un camion allemand", "a German lorry"),
        ("pour libérer son mari,", "to free her husband"), ("qui avait été arrêté", "who had been arrested"), ("par la Gestapo.", "by the Gestapo"),
        ("Après la Libération,", "After the Liberation"), ("elle a passé sa vie", "she spent her life"), ("à témoigner dans les écoles.", "bearing witness / talking in schools")], d=4),
    TR("TE-04", "trans-en", ["medias"], "Translate the following text about young people and the news into English.", [
        ("Les jeunes Français", "Young French people"), ("ne lisent presque plus", "hardly read any more"), ("les journaux papier", "printed newspapers"),
        ("et s’informent surtout", "and get their information mainly"), ("sur les réseaux sociaux.", "on social networks / media"), ("Selon une étude récente,", "According to a recent study"),
        ("un sur trois", "one in three"), ("fait davantage confiance", "trusts more"), ("aux influenceurs", "influencers"), ("qu’aux journalistes.", "than journalists"),
        ("Pour lutter contre", "To fight / combat"), ("les fausses informations,", "fake news / false information"), ("le ministère a lancé", "the ministry has launched"),
        ("des ateliers", "workshops"), ("dans les lycées", "in secondary schools / sixth forms"), ("où les élèves apprennent", "where pupils learn"),
        ("à vérifier", "to check"), ("les sources", "sources"), ("avant de partager", "before sharing"), ("un article.", "an article")], d=3),
    TR("TE-05", "trans-en", ["famille"], "Translate the following text about families into English.", [
        ("En France,", "In France"), ("plus de la moitié des enfants", "more than half of children"), ("naissent hors mariage,", "are born outside marriage"),
        ("ce qui aurait choqué", "which would have shocked"), ("nos grands-parents.", "our grandparents"), ("Le PACS,", "The PACS / civil partnership"), ("créé en 1999,", "created in 1999"),
        ("attire aujourd’hui", "today attracts"), ("presque autant de couples", "almost as many couples"), ("que le mariage.", "as marriage"), ("Les familles recomposées", "Blended / step-families"),
        ("sont aussi de plus en plus nombreuses :", "are also more and more common / numerous"), ("un enfant sur dix", "one child in ten"), ("vit avec un beau-parent.", "lives with a step-parent"),
        ("Pour les sociologues,", "For sociologists"), ("la famille n’a pas disparu,", "the family has not disappeared"), ("elle s’est simplement transformée", "it has simply changed / been transformed"),
        ("et reste", "and remains"), ("une valeur essentielle", "an essential value"), ("pour les Français.", "for French people")], d=4),
    TR("TE-06", "trans-en", ["integration"], "Translate the following text about the suburbs into English.", [
        ("Dans certaines banlieues,", "In some suburbs"), ("le taux de chômage des jeunes", "the youth unemployment rate"), ("dépasse 30 %.", "exceeds 30%"),
        ("Beaucoup d’habitants", "Many residents"), ("ont le sentiment", "feel / have the feeling"), ("d’être oubliés", "that they have been forgotten"), ("par l’État", "by the State"),
        ("et victimes de discriminations", "and victims of discrimination"), ("quand ils cherchent un emploi.", "when they look for a job"), ("Des associations locales", "Local associations / charities"),
        ("organisent", "organise"), ("des cours de soutien scolaire", "extra lessons / homework support"), ("et aident les jeunes", "and help young people"),
        ("à rédiger leur CV.", "write their CV"), ("Pourtant,", "Yet / However"), ("les médias ne parlent des cités", "the media only talk about the estates"),
        ("que lorsqu’il y a", "when there are"), ("des violences,", "violent incidents"), ("ce qui renforce", "which reinforces"), ("les préjugés.", "prejudices")], d=4),
    TR("TE-07", "trans-en", ["musique"], "Translate the following text about French-language music into English.", [
        ("Depuis 1994,", "Since 1994"), ("les radios françaises", "French radio stations"), ("doivent diffuser", "must broadcast"), ("au moins 40 % de chansons", "at least 40% (of) songs"),
        ("en langue française.", "in the French language"), ("Cette loi devait protéger", "This law was meant to protect"), ("la chanson française", "French song"),
        ("face à la musique anglo-saxonne.", "against / in the face of English-language music"), ("Aujourd’hui,", "Today"), ("grâce au rap,", "thanks to rap"),
        ("les jeunes écoutent", "young people listen to"), ("plus de musique en français", "more music in French"), ("que jamais,", "than ever"), ("mais surtout", "but mainly / above all"),
        ("sur les plateformes de streaming,", "on streaming platforms"), ("où les quotas", "where quotas"), ("ne s’appliquent pas.", "do not apply"), ("Certains artistes", "Some artists"),
        ("trouvent la règle", "find the rule"), ("dépassée.", "outdated")], d=4),
    TR("TE-08", "trans-en", ["vichy"], "Translate the following text about the Vichy regime into English.", [
        ("Après la défaite de juin 1940,", "After the defeat of June 1940"), ("le maréchal Pétain", "Marshal Pétain"), ("a signé l’armistice", "signed the armistice"),
        ("avec l’Allemagne.", "with Germany"), ("Le nouveau gouvernement", "The new government"), ("s’est installé à Vichy,", "settled / was set up in Vichy"),
        ("une petite ville thermale", "a small spa town"), ("de la zone libre.", "in the free zone"), ("Il a remplacé", "It replaced"), ("la devise républicaine", "the republican motto"),
        ("par « Travail, Famille, Patrie »", "with 'Work, Family, Fatherland'"), ("et a voté", "and passed"), ("des lois contre les Juifs", "laws against Jews"),
        ("sans que les Allemands", "without the Germans"), ("le lui aient demandé.", "having asked it to"), ("Pendant longtemps,", "For a long time"),
        ("la France a refusé", "France refused"), ("de reconnaître", "to recognise / acknowledge"), ("sa responsabilité", "its responsibility"), ("dans la déportation.", "in the deportation")], d=5),
    TR("TE-09", "trans-en", ["education"], "Translate the following text about the baccalauréat into English.", [
        ("Le baccalauréat,", "The baccalauréat"), ("créé par Napoléon", "created by Napoleon"), ("en 1808,", "in 1808"), ("a été profondément réformé", "has been profoundly / thoroughly reformed"),
        ("en 2021.", "in 2021"), ("Les élèves choisissent désormais", "Pupils now choose"), ("des spécialités", "specialist subjects"), ("au lieu des anciennes séries,", "instead of the old streams"),
        ("et le contrôle continu", "and continuous assessment"), ("compte pour 40 %", "counts for 40%"), ("de la note finale.", "of the final mark"), ("Le grand oral,", "The 'grand oral' / final oral exam"),
        ("une épreuve nouvelle,", "a new exam"), ("oblige les candidats", "forces / obliges candidates"), ("à défendre un projet", "to defend a project"), ("devant un jury.", "in front of a panel / jury"),
        ("Si certains professeurs", "While / If some teachers"), ("saluent cette modernisation,", "welcome this modernisation"), ("d’autres craignent", "others fear"),
        ("une hausse des inégalités.", "a rise in inequality")], d=4),
    TR("TE-10", "trans-en", ["extreme-droite"], "Translate the following text about an election into English.", [
        ("Lors des dernières élections,", "In / At the last elections"), ("le Rassemblement National", "the Rassemblement National / National Rally"),
        ("a obtenu", "obtained / won"), ("son meilleur résultat", "its best result"), ("depuis sa création.", "since it was founded"), ("Ses électeurs", "Its voters"),
        ("sont souvent des ouvriers", "are often workers"), ("ou des habitants", "or inhabitants"), ("des zones rurales", "of rural areas"), ("qui se sentent abandonnés.", "who feel abandoned"),
        ("Le parti a changé de nom", "The party changed its name"), ("en 2018", "in 2018"), ("pour faire oublier", "to make people forget"), ("l’image de son fondateur,", "the image of its founder"),
        ("mais ses adversaires affirment", "but its opponents claim"), ("que ses idées", "that its ideas"), ("sur l’immigration", "on immigration"), ("n’ont pas changé.", "have not changed"),
        ("Des milliers de personnes", "Thousands of people"), ("ont manifesté contre lui.", "demonstrated against it")], d=4),
    TR("TE-11", "trans-en", ["immigration-positive"], "Translate the following text about immigrant entrepreneurs into English.", [
        ("Arrivé du Sénégal", "Having arrived from Senegal"), ("à l’âge de dix-neuf ans,", "at the age of nineteen"), ("Moussa a d’abord travaillé", "Moussa first worked"),
        ("dans un restaurant", "in a restaurant"), ("pour payer ses études.", "to pay for his studies"), ("Dix ans plus tard,", "Ten years later"), ("il dirige", "he runs"),
        ("une entreprise de livraison", "a delivery company"), ("qui emploie quarante personnes.", "which employs forty people"), ("D’après une étude,", "According to a study"),
        ("les immigrés créent", "immigrants create / set up"), ("plus d’entreprises", "more businesses"), ("que la moyenne nationale.", "than the national average"),
        ("« La France m’a donné ma chance,", "'France gave me my chance'"), ("explique-t-il,", "he explains"), ("et je veux", "and I want"), ("rendre ce que j’ai reçu", "to give back what I received"),
        ("en embauchant", "by hiring"), ("des jeunes", "young people"), ("de mon quartier. »", "from my neighbourhood")], d=3),
    TR("TE-12", "trans-en", ["france-occupee"], "Translate the following text about daily life under the Occupation into English.", [
        ("Sous l’Occupation,", "Under the Occupation"), ("les Parisiens", "Parisians"), ("devaient faire la queue", "had to queue"), ("pendant des heures", "for hours"),
        ("pour obtenir", "to obtain / get"), ("un peu de pain.", "a little bread"), ("Les tickets de rationnement", "Ration tickets / coupons"), ("ne suffisaient pas", "were not enough"),
        ("et ceux qui en avaient les moyens", "and those who could afford it"), ("achetaient au marché noir.", "bought on the black market"), ("Le couvre-feu", "The curfew"),
        ("interdisait de sortir", "made it forbidden to go out"), ("après minuit", "after midnight"), ("et les soldats allemands", "and German soldiers"), ("défilaient", "marched / paraded"),
        ("chaque jour", "every day"), ("sur les Champs-Élysées.", "on the Champs-Élysées"), ("Beaucoup de familles", "Many families"), ("n’ont eu de nouvelles", "had no news"),
        ("de leurs prisonniers qu’en 1945.", "of their prisoners until 1945")], d=4),
]
