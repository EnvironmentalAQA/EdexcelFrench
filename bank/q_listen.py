"""9FR0 Paper 1 Section A practice: listening.  `audio` is the transcript: the site reads it aloud in the browser's French voice
(▶ Écouter), and the mark scheme prints it.  Answers in French; any wording that conveys the point scores."""
from gen.model import Q
from bank.q_paper1 import mc, S

COCHEZ = "Cochez la bonne case pour compléter chaque phrase."
REP = "Répondez aux questions en français."

QUESTIONS = [
    Q("L-01", "famille", [
        mc("(i) Selon le reportage, en France …", ["le nombre de mariages augmente.", "il y a presque autant de PACS que de mariages.",
                                                   "le PACS est réservé aux couples homosexuels.", "le divorce est interdit."], "B", "200 000 PACS pour 240 000 mariages"),
        mc("(ii) Claire et Julien ont choisi le PACS parce que …", ["c’est moins cher qu’un mariage religieux.", "leurs parents l’ont exigé.",
                                                                    "c’est plus simple et plus facile à rompre.", "ils veulent adopter un enfant."], "C", d=2),
        mc("(iii) Pour le sociologue, le PACS montre que …", ["les Français ne croient plus au couple.", "les couples veulent de la liberté et de la protection.",
                                                              "la religion est plus importante qu’avant.", "les jeunes se marient plus tôt."], "B", d=3),
        mc("(iv) Le sociologue pense que le mariage …", ["va disparaître.", "reste un symbole fort pour beaucoup.", "est devenu obligatoire.", "coûte trop cher."], "B", d=3),
    ], title="Le PACS a 25 ans", kind="listen", intro=f"Écoutez ce reportage sur le PACS. {COCHEZ}",
      audio="Créé en 1999, le pacte civil de solidarité, ou PACS, devait surtout protéger les couples homosexuels, qui ne pouvaient pas se marier. "
            "Vingt-cinq ans plus tard, il est devenu un véritable concurrent du mariage : on compte chaque année environ deux cent mille PACS pour "
            "deux cent quarante mille mariages, et plus de quatre-vingt-quinze pour cent des pacsés sont des couples hétérosexuels. Claire et Julien, "
            "trente ans, se sont pacsés l’an dernier. « Pour nous, c’était plus simple : un rendez-vous à la mairie, pas de grande fête, et si un jour "
            "ça ne marche plus, la séparation est beaucoup plus facile qu’un divorce. » Pour le sociologue Marc Bernard, le succès du PACS montre que "
            "les couples veulent à la fois la liberté et une protection juridique. « Mais le mariage ne va pas disparaître : pour beaucoup, il reste "
            "un symbole très fort d’engagement. »"),
    Q("L-02", "education", [
        S("(a) Quel changement le ministre a-t-il annoncé ?", 1, ["l’interdiction des téléphones portables au collège / pendant toute la journée"], d=2),
        S("(b) Pourquoi le gouvernement prend-il cette mesure ? Donnez deux raisons.", 2, ["les élèves se concentrent mal / sont distraits",
                                                                                         "le harcèlement en ligne / le cyberharcèlement", "les élèves ne se parlent plus pendant la récréation"], d=3),
        S("(c) Que pense Inès de la mesure ?", 1, ["elle est contente / elle parle plus avec ses amis / elle joue au foot à la récré"], d=3),
        S("(d) Quel problème pratique les parents mentionnent-ils ?", 1, ["ils ne peuvent pas joindre leurs enfants (en cas d’urgence) / sur le trajet"], d=3),
    ], title="Le portable interdit au collège", kind="listen", intro=f"Écoutez ce reportage sur l’école. {REP}",
      audio="Depuis la rentrée, dans des centaines de collèges, les élèves doivent déposer leur téléphone portable dans un casier en arrivant le "
            "matin et ne le récupèrent qu’à la sortie. Le ministre de l’Éducation a annoncé que cette « pause numérique » serait étendue à tous les "
            "collèges du pays. Selon lui, les élèves se concentrent de plus en plus mal en classe, le cyberharcèlement explose, et pendant la "
            "récréation, plus personne ne se parle. Inès, en quatrième, était d’abord furieuse. « Maintenant, je trouve ça bien : on discute, on joue "
            "au foot, on rigole ensemble. » Certains parents sont plus inquiets : « Comment joindre mon fils s’il y a une urgence sur le trajet ? » "
            "demande une mère d’élève."),
    Q("L-03", "travail", [
        S("(a) Qu’est-ce que la semaine de quatre jours ?", 1, ["on travaille 35 heures en quatre jours (au lieu de cinq)"], d=2),
        S("(b) Quels avantages les salariés de l’entreprise ont-ils remarqués ? Donnez deux détails.", 2, ["plus de temps avec leur famille / pour leurs loisirs",
                                                                                                        "moins de stress / de fatigue", "moins de trajets / économie d’essence"], d=3),
        S("(c) Qu’est-ce qui a surpris le patron ?", 1, ["la productivité a augmenté / l’absentéisme a baissé"], d=3),
        S("(d) Pourquoi certains syndicats sont-ils sceptiques ? Donnez deux raisons.", 2, ["les journées sont trop longues (dix heures)", "ce n’est pas possible dans tous les métiers / hôpitaux / commerces",
                                                                                          "risque de fatigue"], d=4),
    ], title="La semaine de quatre jours", kind="listen", intro=f"Écoutez ce reportage sur le travail. {REP}",
      audio="Dans cette entreprise informatique de Nantes, on ne travaille plus le vendredi. Depuis un an, les soixante salariés font leurs trente-cinq "
            "heures en quatre jours. Le bilan est très positif. « J’ai enfin du temps pour mes enfants et pour le sport, » explique Sophie, "
            "développeuse. « Je suis beaucoup moins stressée et je fais un trajet de moins par semaine. » Le patron, lui, a eu une bonne surprise : la "
            "productivité a augmenté et l’absentéisme a presque disparu. Mais certains syndicats restent sceptiques. Pour eux, des journées de dix "
            "heures risquent d’épuiser les salariés, et le modèle est impossible dans les hôpitaux ou les commerces, qui doivent rester ouverts."),
    Q("L-04", "musique", [
        mc("(i) Stromae est …", ["un chanteur français né à Paris.", "un chanteur belge d’origine rwandaise.", "un rappeur canadien.", "un compositeur de musique classique."], "B", d=1),
        mc("(ii) Son album « Multitude » …", ["parle de sujets graves sur une musique dansante.", "est entièrement en anglais.", "n’a pas eu de succès.", "est son premier album."], "A", d=2),
        mc("(iii) En 2023, Stromae …", ["a fait une tournée mondiale.", "a annulé ses concerts pour raisons de santé.", "a arrêté définitivement la musique.", "a gagné l’Eurovision."], "B", d=3),
        mc("(iv) Selon la journaliste, Stromae est important parce qu’il …", ["parle ouvertement de la santé mentale.", "chante uniquement pour les jeunes.",
                                                                               "refuse de donner des interviews.", "critique les autres artistes."], "A", d=3),
        mc("(v) Ses chansons sont écoutées …", ["seulement en Belgique.", "partout dans le monde, même par ceux qui ne parlent pas français.",
                                               "surtout par les personnes âgées.", "uniquement à la radio."], "B", d=2),
    ], title="Stromae", kind="listen", intro=f"Écoutez ce portrait d’un artiste. {COCHEZ}",
      audio="Né à Bruxelles d’une mère belge et d’un père rwandais tué pendant le génocide, Paul Van Haver, alias Stromae, est devenu l’un des "
            "artistes francophones les plus célèbres au monde. Sa recette : des mélodies électroniques sur lesquelles on a envie de danser, et des "
            "textes très sombres sur la maladie, la solitude ou le suicide. Son album « Multitude », sorti en 2022, a connu un énorme succès. Mais en "
            "2023, épuisé, il a dû annuler toute sa tournée pour raisons de santé. Pour la journaliste Léa Martin, c’est justement son honnêteté qui "
            "le rend unique : « Il parle ouvertement de la dépression et de la santé mentale, ce qui aide énormément de jeunes. » Ses chansons sont "
            "écoutées des États-Unis jusqu’au Japon, même par des gens qui ne comprennent pas un mot de français."),
    Q("L-05", "medias", [
        S("(a) Combien de temps les adolescents passent-ils sur les écrans par jour ?", 1, ["plus de quatre heures (et demie)"], d=2),
        S("(b) Quels risques la psychologue mentionne-t-elle ? Donnez deux détails.", 2, ["troubles du sommeil", "anxiété / dépression / mauvaise image de soi", "harcèlement"], d=3),
        S("(c) Quelle loi a été votée ?", 1, ["les moins de 15 ans ont besoin de l’accord des parents pour s’inscrire sur un réseau social"], d=4),
        S("(d) Pourquoi la loi est-elle difficile à appliquer ?", 1, ["on ne peut pas vérifier l’âge / les jeunes mentent sur leur âge"], d=4),
    ], title="Les ados et les réseaux sociaux", kind="listen", intro=f"Écoutez ce reportage sur les réseaux sociaux. {REP}",
      audio="Les adolescents français passent en moyenne plus de quatre heures et demie par jour devant un écran, dont une grande partie sur les "
            "réseaux sociaux. Pour la psychologue Anne Dupuis, les conséquences sont inquiétantes : « Beaucoup dorment mal parce qu’ils regardent "
            "leur téléphone jusqu’à deux heures du matin. Et la comparaison permanente avec des images parfaites provoque de l’anxiété et une "
            "mauvaise image de soi. » En 2023, le Parlement a voté une loi qui oblige les moins de quinze ans à obtenir l’accord de leurs parents "
            "pour s’inscrire sur un réseau social. Mais la mesure est difficile à appliquer : aujourd’hui, rien n’empêche un enfant de mentir sur "
            "son âge en un clic."),
    Q("L-06", "festivals", [
        S("(a) Quand a lieu la Fête de la Musique ?", 1, ["le 21 juin / le premier jour de l’été"], d=1),
        S("(b) Quel était l’objectif de Jack Lang en 1982 ?", 1, ["que tout le monde fasse de la musique / encourager les musiciens amateurs à jouer dans la rue"], d=3),
        S("(c) Pourquoi la fête est-elle unique ? Donnez deux raisons.", 2, ["elle est gratuite", "tout le monde peut jouer / amateurs et professionnels", "dans la rue / partout"], d=3),
        S("(d) Quel problème les habitants signalent-ils ?", 1, ["le bruit / les déchets / l’alcool tard dans la nuit"], d=2),
        S("(e) Comment la fête a-t-elle évolué au niveau international ?", 1, ["elle est célébrée dans plus de 120 pays"], d=3),
    ], title="La Fête de la Musique", kind="listen", intro=f"Écoutez ce reportage sur une fête. {REP}",
      audio="Chaque 21 juin, le jour le plus long de l’année, la France entière se transforme en salle de concert. La Fête de la Musique a été créée "
            "en 1982 par le ministre de la Culture Jack Lang, qui voulait que tout le monde, amateurs comme professionnels, puisse jouer dans la rue. "
            "Le principe n’a pas changé : tous les concerts sont gratuits et chacun peut sortir sa guitare ou sa batterie sur le trottoir. Tout le "
            "monde n’est pas ravi : chaque année, des habitants se plaignent du bruit jusqu’à l’aube et des déchets laissés dans les rues. Mais le "
            "succès est mondial : la fête est aujourd’hui célébrée dans plus de cent vingt pays."),
    Q("L-07", "immigration-positive", [
        mc("(i) Selon le rapport, les immigrés …", ["coûtent plus qu’ils ne rapportent.", "contribuent à l’économie autant qu’ils coûtent ou davantage.",
                                                    "ne paient pas d’impôts.", "ne travaillent que dans l’agriculture."], "B", d=3),
        mc("(ii) Dans les hôpitaux, …", ["un médecin sur quatre a un diplôme étranger.", "il n’y a aucun médecin étranger.", "les médecins étrangers sont interdits.",
                                         "les infirmières sont toutes françaises."], "A", d=2),
        mc("(iii) Karim, chef d’entreprise, …", ["a créé une boulangerie qui emploie douze personnes.", "est au chômage.", "veut retourner au Maroc.", "travaille seul."], "A", d=2),
        mc("(iv) L’économiste pense que la France …", ["aura besoin de travailleurs étrangers à cause du vieillissement.", "doit fermer ses frontières.",
                                                        "a trop de jeunes.", "n’a pas besoin d’immigration."], "A", d=3),
    ], title="L’apport des immigrés", kind="listen", intro=f"Écoutez ce reportage sur l’économie. {COCHEZ}",
      audio="Contrairement à une idée reçue, les immigrés ne sont pas un poids pour les finances publiques. Selon un rapport récent, ils rapportent "
            "à l’État au moins autant qu’ils lui coûtent, grâce aux impôts et aux cotisations qu’ils paient. Dans certains secteurs, ils sont même "
            "indispensables : dans les hôpitaux, un médecin sur quatre a obtenu son diplôme à l’étranger. Karim, arrivé du Maroc à vingt ans, a ouvert "
            "une boulangerie à Lille qui emploie aujourd’hui douze personnes. Pour l’économiste Hélène Roux, la question va devenir encore plus "
            "importante : « Avec le vieillissement de la population, la France aura besoin de travailleurs étrangers pour payer les retraites. »"),
    Q("L-08", "integration", [
        S("(a) Où se trouve le quartier dont on parle ?", 1, ["en banlieue parisienne / Seine-Saint-Denis"], d=2),
        S("(b) Quelles difficultés rencontrent les jeunes du quartier ? Donnez deux détails.", 2, ["chômage (40 %)", "discrimination à l’embauche / à cause de leur adresse ou de leur nom",
                                                                                                 "peu de transports / isolés"], d=3),
        S("(c) Qu’a fait Samira pour obtenir un entretien ?", 1, ["elle a changé de nom / d’adresse sur son CV / elle a envoyé un CV anonyme"], d=4),
        S("(d) Que fait l’association « Ensemble » ? Donnez deux détails.", 2, ["aide aux devoirs / soutien scolaire", "aide à écrire un CV / préparer des entretiens",
                                                                              "organise des stages / met en contact avec des entreprises"], d=3),
    ], title="Trouver du travail en banlieue", kind="listen", intro=f"Écoutez ce reportage sur l’intégration. {REP}",
      audio="Dans ce quartier de Seine-Saint-Denis, au nord de Paris, quarante pour cent des jeunes sont au chômage. Beaucoup dénoncent la "
            "discrimination : avec un nom d’origine africaine ou une adresse en banlieue, il est beaucoup plus difficile d’être convoqué à un entretien. "
            "Samira, vingt-quatre ans, diplômée en commerce, a envoyé cent candidatures sans réponse. « Alors j’ai mis l’adresse de ma tante à Paris "
            "sur mon CV, et j’ai eu trois entretiens en une semaine. » Pour aider les jeunes, l’association « Ensemble » propose de l’aide aux "
            "devoirs, des ateliers pour rédiger un CV et préparer les entretiens, et elle met les jeunes en contact avec des entreprises qui offrent "
            "des stages."),
    Q("L-09", "extreme-droite", [
        S("(a) Qui a fondé le Front National, et quand ?", 2, ["Jean-Marie Le Pen", "en 1972"], d=2),
        S("(b) Pourquoi le parti a-t-il changé de nom en 2018 ?", 1, ["pour paraître moins extrême / changer son image / la « dédiabolisation »"], d=4),
        S("(c) Quels électeurs votent de plus en plus pour le parti ? Donnez deux exemples.", 2, ["les jeunes", "les ouvriers", "les habitants des zones rurales / petites villes"], d=3),
        S("(d) Quelles sont les deux idées principales du parti selon le reportage ?", 2, ["réduire l’immigration", "le pouvoir d’achat / priorité aux Français pour les emplois et les aides"], d=4),
    ], title="La montée de l’extrême droite", kind="listen", intro=f"Écoutez ce reportage politique. {REP}",
      audio="Fondé en 1972 par Jean-Marie Le Pen, le Front National a longtemps été un parti marginal. Tout a changé avec sa fille, Marine Le Pen, "
            "qui a voulu le « dédiaboliser » : elle a exclu son père et, en 2018, le parti a pris le nom de Rassemblement National pour faire oublier "
            "son passé. Aujourd’hui, il attire de plus en plus de jeunes, d’ouvriers et d’habitants des petites villes et des campagnes, qui se sentent "
            "oubliés par Paris. Son programme reste centré sur deux idées : réduire fortement l’immigration et défendre le pouvoir d’achat, avec la "
            "« priorité nationale » pour l’emploi et les aides sociales."),
    Q("L-10", "france-occupee", [
        mc("(i) Le 14 juin 1940, …", ["les Allemands sont entrés dans Paris.", "Paris a été libéré.", "de Gaulle a parlé à la radio.", "Pétain est devenu président."], "A", d=2),
        mc("(ii) La ligne de démarcation …", ["séparait la zone occupée et la zone libre.", "entourait Paris.", "séparait la France et la Belgique.", "a été construite en 1944."], "A", d=2),
        mc("(iii) Pour passer la ligne, il fallait …", ["un laissez-passer allemand.", "un ticket de train.", "une carte d’étudiant.", "un passeport anglais."], "A", d=3),
        mc("(iv) Les passeurs …", ["aidaient des personnes à traverser clandestinement.", "travaillaient pour la Gestapo.", "vendaient des tickets de rationnement.",
                                   "étaient des soldats allemands."], "A", d=3),
    ], title="La ligne de démarcation", kind="listen", intro=f"Écoutez ce document historique. {COCHEZ}",
      audio="Le 14 juin 1940, les troupes allemandes entrent dans Paris. Quelques jours plus tard, l’armistice coupe la France en deux : au nord et "
            "sur la côte atlantique, la zone occupée par l’armée allemande ; au sud, la zone dite libre, gouvernée depuis Vichy. Entre les deux, une "
            "ligne de démarcation de mille deux cents kilomètres. Pour la franchir, il fallait un laissez-passer délivré par les Allemands, très "
            "difficile à obtenir. Des milliers de personnes – juifs, résistants, prisonniers évadés – l’ont donc traversée clandestinement, souvent la "
            "nuit, guidées par des passeurs qui risquaient leur vie."),
    Q("L-11", "vichy", [
        S("(a) Quelle était la devise du régime de Vichy ?", 1, ["Travail, Famille, Patrie"], d=1),
        S("(b) Quel rôle Vichy donnait-il aux femmes ?", 1, ["rester à la maison / être mères / avoir beaucoup d’enfants"], d=3),
        S("(c) Qu’est-ce que le STO ?", 2, ["le Service du travail obligatoire", "les jeunes Français devaient aller travailler en Allemagne"], d=3),
        S("(d) Quelle conséquence inattendue le STO a-t-il eue ?", 1, ["beaucoup de jeunes ont rejoint le maquis / la Résistance pour y échapper"], d=4),
    ], title="La Révolution nationale", kind="listen", intro=f"Écoutez ce cours d’histoire. {REP}",
      audio="Au pouvoir à Vichy, le maréchal Pétain lance ce qu’il appelle la Révolution nationale. La devise de la République, « Liberté, Égalité, "
            "Fraternité », est remplacée par « Travail, Famille, Patrie ». Les femmes sont encouragées à rester au foyer et à avoir beaucoup d’enfants. "
            "En février 1943, le régime crée le Service du travail obligatoire, le STO : des centaines de milliers de jeunes Français doivent partir "
            "travailler dans les usines allemandes. Mais la mesure a un effet inattendu : pour y échapper, des milliers de jeunes se cachent dans les "
            "forêts et les montagnes et rejoignent les maquis de la Résistance."),
    Q("L-12", "resistance", [
        S("(a) Où et quand de Gaulle a-t-il lancé son appel ?", 2, ["à Londres / sur la BBC", "le 18 juin 1940"], d=2),
        S("(b) Quel était le message principal de l’appel ?", 1, ["la France n’a pas perdu la guerre / il faut continuer le combat"], d=3),
        S("(c) Combien de personnes l’ont entendu à l’époque, selon l’historien ?", 1, ["très peu (de Français)"], d=3),
        S("(d) Quel rôle Jean Moulin a-t-il joué ?", 2, ["il a unifié les mouvements de résistance", "il a créé / présidé le Conseil national de la Résistance (CNR)"], d=4),
    ], title="L’appel du 18 juin", kind="listen", intro=f"Écoutez ce document sur la Résistance. {REP}",
      audio="Le 18 juin 1940, un général presque inconnu parle au micro de la BBC à Londres. Charles de Gaulle refuse l’armistice : « La France a "
            "perdu une bataille, mais la France n’a pas perdu la guerre. » Il appelle les Français à continuer le combat. Paradoxalement, selon "
            "l’historien Paul Arnaud, très peu de Français ont entendu cet appel le jour même ; c’est plus tard qu’il est devenu un symbole. En 1943, "
            "l’envoyé de de Gaulle, Jean Moulin, réussit à unir les différents mouvements de résistance au sein du Conseil national de la Résistance, "
            "avant d’être arrêté et torturé à mort par la Gestapo."),
    Q("L-13", "famille", [
        S("(a) Combien d’enfants vivent dans une famille recomposée en France ?", 1, ["environ un million / un enfant sur dix"], d=2),
        S("(b) Quelles difficultés Léo a-t-il connues au début ? Donnez deux détails.", 2, ["jalousie envers ses demi-frères / sa demi-sœur", "partager sa chambre",
                                                                                           "il n’acceptait pas l’autorité du compagnon de sa mère"], d=3),
        S("(c) Comment la situation s’est-elle améliorée ?", 1, ["ils ont fait des activités ensemble / des vacances / des règles communes"], d=3),
    ], title="Les familles recomposées", kind="listen", intro=f"Écoutez ce témoignage. {REP}",
      audio="En France, environ un million d’enfants, soit un sur dix, vivent dans une famille recomposée. Léo, seize ans, raconte : « Quand ma mère "
            "s’est installée avec son nouveau compagnon, j’ai dû partager ma chambre avec ses deux fils. J’étais jaloux, et je refusais qu’il me dise "
            "ce que je devais faire : ce n’était pas mon père ! » Peu à peu, la situation s’est améliorée. « On a fixé des règles ensemble, et surtout "
            "on est partis en vacances tous les cinq au Portugal. Maintenant, je les considère comme mes frères. »"),
    Q("L-14", "education", [
        mc("(i) Les grandes écoles …", ["forment les élites du pays.", "sont ouvertes à tous sans concours.", "sont des écoles primaires.", "n’existent qu’à Paris."], "A", d=2),
        mc("(ii) Pour y entrer, la plupart des élèves …", ["suivent deux ans de classes préparatoires.", "passent un entretien en anglais.", "paient des frais très élevés.",
                                                           "doivent avoir 25 ans."], "A", d=2),
        mc("(iii) Selon l’étude, les élèves des grandes écoles …", ["viennent surtout de milieux favorisés.", "sont surtout des enfants d’ouvriers.", "habitent à la campagne.",
                                                                    "sont majoritairement étrangers."], "A", d=3),
        mc("(iv) Sciences Po a décidé de …", ["créer des places pour des lycéens des quartiers prioritaires.", "supprimer son concours.", "fermer ses portes.",
                                              "augmenter ses frais."], "A", d=3),
    ], title="Les grandes écoles", kind="listen", intro=f"Écoutez ce reportage sur l’enseignement supérieur. {COCHEZ}",
      audio="Polytechnique, HEC, l’École normale supérieure : les grandes écoles forment depuis deux siècles les élites françaises. Pour y entrer, "
            "la plupart des étudiants passent deux années très intenses en classe préparatoire avant un concours sélectif. Mais une étude récente "
            "montre que la diversité sociale y est très faible : plus de la moitié des élèves ont des parents cadres ou exerçant une profession "
            "intellectuelle, contre seulement trois pour cent d’enfants d’ouvriers. Pour changer les choses, Sciences Po a créé dès 2001 une voie "
            "d’accès spéciale pour des lycéens venant de quartiers prioritaires."),
    Q("L-15", "travail", [
        S("(a) Qu’est-ce qui s’est passé en 2023 ?", 1, ["des grèves / manifestations contre la réforme des retraites"], d=2),
        S("(b) Quel changement la réforme a-t-elle apporté ?", 1, ["l’âge de départ à la retraite est passé de 62 à 64 ans"], d=3),
        S("(c) Pourquoi le gouvernement voulait-il cette réforme ?", 1, ["pour financer les retraites / parce que les Français vivent plus longtemps / déficit"], d=3),
        S("(d) Pourquoi Martine, aide-soignante, est-elle contre ? Donnez deux raisons.", 2, ["métier physiquement dur / mal au dos", "elle a commencé à travailler à 18 ans",
                                                                                             "elle sera trop fatiguée pour s’occuper des patients"], d=3),
        S("(e) Comment le gouvernement a-t-il fait adopter la loi ?", 1, ["sans vote à l’Assemblée / avec l’article 49.3"], d=5),
    ], title="La réforme des retraites", kind="listen", intro=f"Écoutez ce reportage sur un conflit social. {REP}",
      audio="Au printemps 2023, des millions de Français ont manifesté et fait grève contre la réforme des retraites. Le texte repoussait l’âge "
            "légal de départ de soixante-deux à soixante-quatre ans. Le gouvernement expliquait que, puisque les Français vivent plus longtemps, le "
            "système ne pouvait plus être financé autrement. Martine, aide-soignante de cinquante-cinq ans, était dans la rue : « J’ai commencé à "
            "dix-huit ans, j’ai mal au dos tous les jours. Comment est-ce que je vais soulever des patients à soixante-quatre ans ? » Faute de "
            "majorité, le gouvernement a finalement fait adopter la loi sans vote, grâce à l’article 49.3 de la Constitution."),
    Q("L-16", "musique", [
        S("(a) Quand le rap est-il arrivé en France ?", 1, ["dans les années 1980"], d=2),
        S("(b) De quoi parlaient les premiers rappeurs français ?", 1, ["la vie dans les banlieues / le racisme / les violences policières"], d=3),
        S("(c) Quelle place le rap a-t-il aujourd’hui ? Donnez deux détails.", 2, ["c’est le genre le plus écouté en France", "la France est le deuxième marché du rap après les États-Unis",
                                                                                 "les albums les plus vendus sont des albums de rap"], d=3),
        S("(d) Quelle critique fait-on au rap actuel ?", 1, ["il parle surtout d’argent / de luxe / il a perdu son message politique"], d=4),
    ], title="Le rap français", kind="listen", intro=f"Écoutez cette émission sur la musique. {REP}",
      audio="Arrivé en France dans les années quatre-vingt, le rap a d’abord été la voix des banlieues. Des groupes comme NTM ou IAM dénonçaient le "
            "racisme, le chômage et les violences policières. Quarante ans plus tard, le rap est devenu le genre musical le plus écouté du pays, et la "
            "France est le deuxième marché du rap au monde, derrière les États-Unis. Pourtant, certains critiques regrettent l’évolution : selon eux, "
            "beaucoup de rappeurs actuels ne parlent plus que d’argent, de voitures et de marques de luxe, et le message politique a disparu."),
    Q("L-17", "medias", [
        mc("(i) Le 7 janvier 2015, …", ["des terroristes ont attaqué la rédaction de Charlie Hebdo.", "Charlie Hebdo a été fermé par le gouvernement.",
                                        "un journaliste a gagné un prix.", "une loi sur la presse a été votée."], "A", d=2),
        mc("(ii) Charlie Hebdo est connu pour …", ["ses caricatures satiriques.", "ses articles de sport.", "ses recettes de cuisine.", "son soutien au gouvernement."], "A", d=2),
        mc("(iii) Après l’attentat, …", ["des millions de personnes ont manifesté.", "personne n’a réagi.", "le journal a arrêté de paraître.", "les caricatures ont été interdites."], "A", d=2),
        mc("(iv) Le slogan « Je suis Charlie » exprimait …", ["la défense de la liberté d’expression.", "le soutien aux terroristes.", "une critique de la presse.",
                                                              "le nom d’un nouveau journal."], "A", d=3),
    ], title="Charlie Hebdo", kind="listen", intro=f"Écoutez ce reportage. {COCHEZ}",
      audio="Le 7 janvier 2015, deux terroristes armés entrent dans les locaux de l’hebdomadaire satirique Charlie Hebdo, à Paris, et tuent douze "
            "personnes, dont plusieurs dessinateurs célèbres. Le journal était visé pour avoir publié des caricatures du prophète Mahomet. Quatre "
            "jours plus tard, près de quatre millions de personnes défilent dans toute la France. Le slogan « Je suis Charlie » fait le tour du monde : "
            "il exprime la défense de la liberté d’expression, une valeur essentielle de la République. Une semaine après, le journal paraît à nouveau, "
            "tiré à huit millions d’exemplaires."),
    Q("L-18", "festivals", [
        S("(a) Qu’est-ce qu’on fête le 14 juillet ?", 1, ["la prise de la Bastille (1789) / la fête nationale"], d=1),
        S("(b) Quelles sont les deux traditions principales de la journée ?", 2, ["le défilé militaire sur les Champs-Élysées", "les feux d’artifice / les bals des pompiers"], d=2),
        S("(c) Pourquoi certains critiquent-ils le défilé ?", 1, ["il coûte trop cher / il est trop militaire"], d=3),
        S("(d) Que pense Thomas, qui y assiste chaque année ?", 1, ["c’est un moment d’unité / de fierté nationale"], d=3),
    ], title="Le 14 juillet", kind="listen", intro=f"Écoutez ce reportage sur la fête nationale. {REP}",
      audio="Le 14 juillet, la France célèbre sa fête nationale, en souvenir de la prise de la Bastille en 1789. Le matin, un grand défilé militaire "
            "descend les Champs-Élysées devant le président de la République ; le soir, partout dans le pays, on regarde les feux d’artifice et on "
            "danse aux bals des pompiers. Certains critiquent le défilé, qu’ils trouvent trop militaire et trop coûteux. Ce n’est pas l’avis de "
            "Thomas, venu de Lyon avec ses enfants : « C’est un des rares moments où tous les Français se sentent unis. J’en suis fier. »"),
    Q("L-19", "integration", [
        S("(a) Que dit la loi de 2004 ?", 1, ["les signes religieux ostensibles sont interdits à l’école publique"], d=3),
        S("(b) Qu’est-ce que la laïcité, selon le professeur ?", 2, ["la séparation des Églises et de l’État (1905)", "l’État est neutre / respecte toutes les religions"], d=4),
        S("(c) Pourquoi Yasmine trouve-t-elle la loi injuste ?", 1, ["elle doit enlever son voile / on l’empêche d’exprimer sa foi"], d=3),
        S("(d) Pourquoi son amie Clara soutient-elle la loi ?", 1, ["l’école doit être neutre / protège les élèves des pressions"], d=3),
    ], title="La laïcité à l’école", kind="listen", intro=f"Écoutez ce débat. {REP}",
      audio="Depuis la loi de 2004, les élèves des écoles publiques n’ont plus le droit de porter des signes religieux ostensibles, comme le voile "
            "islamique, la kippa ou une grande croix. Pour Monsieur Garnier, professeur d’histoire, c’est l’application de la laïcité : « Depuis la "
            "loi de 1905, les Églises sont séparées de l’État, et l’État reste neutre face à toutes les religions. » Yasmine, dix-sept ans, n’est pas "
            "d’accord : « Je dois enlever mon voile devant le lycée. On m’empêche d’exprimer ma foi. » Son amie Clara pense le contraire : « L’école "
            "doit rester neutre, ça protège les élèves de toutes les pressions. »"),
    Q("L-20", "france-occupee", [
        S("(a) Qu’est-ce que la rafle du Vél d’Hiv ?", 1, ["l’arrestation de plus de 13 000 juifs à Paris en juillet 1942"], d=3),
        S("(b) Qui a procédé aux arrestations ?", 1, ["la police française"], d=3),
        S("(c) Que s’est-il passé ensuite pour les personnes arrêtées ?", 1, ["elles ont été déportées vers Auschwitz / les camps d’extermination"], d=3),
        S("(d) Qu’a reconnu Jacques Chirac en 1995 ?", 1, ["la responsabilité de l’État français dans la déportation des juifs"], d=4),
    ], title="La rafle du Vél d’Hiv", kind="listen", intro=f"Écoutez ce reportage historique. {REP}",
      audio="Les 16 et 17 juillet 1942, plus de treize mille juifs, dont quatre mille enfants, sont arrêtés à Paris et enfermés au Vélodrome "
            "d’Hiver dans des conditions terribles. Ce ne sont pas des soldats allemands qui les arrêtent, mais la police française, sur ordre du "
            "gouvernement de Vichy. La plupart sont ensuite déportés vers Auschwitz ; moins de cent reviendront. Il a fallu attendre 1995 pour qu’un "
            "président, Jacques Chirac, reconnaisse officiellement la responsabilité de l’État français dans la déportation des juifs."),
    Q("L-21", "resistance", [
        mc("(i) Au début de la guerre, Marie …", ["était étudiante à Lyon.", "travaillait pour Vichy.", "vivait à Londres.", "était soldat."], "A", d=2),
        mc("(ii) Son premier acte de résistance a été de …", ["distribuer des journaux clandestins.", "faire sauter un train.", "cacher des armes.", "tuer un officier."], "A", d=2),
        mc("(iii) Les femmes étaient efficaces comme agents de liaison parce que …", ["les Allemands les soupçonnaient moins.", "elles parlaient allemand.",
                                                                                     "elles avaient des voitures.", "elles étaient payées."], "A", d=3),
        mc("(iv) Après la guerre, …", ["le rôle des femmes a longtemps été oublié.", "toutes les résistantes sont devenues célèbres.", "Marie est devenue ministre.",
                                       "les femmes n’ont pas obtenu le droit de vote."], "A", d=3),
        mc("(v) En 1944, les Françaises …", ["ont obtenu le droit de vote.", "ont perdu le droit de travailler.", "ont été obligées de rester à la maison.", "ont été mobilisées dans l’armée."], "A", d=3),
    ], title="Les femmes dans la Résistance", kind="listen", intro=f"Écoutez ce témoignage. {COCHEZ}",
      audio="En 1941, Marie était étudiante en lettres à Lyon. « J’ai commencé par distribuer des journaux clandestins, cachés dans mon panier à "
            "vélo. » Elle devient ensuite agent de liaison : elle transporte des messages et des faux papiers d’une ville à l’autre. « Les Allemands "
            "se méfiaient moins des jeunes femmes, alors on passait plus facilement les contrôles. » Pourtant, après la guerre, le rôle des femmes "
            "dans la Résistance a longtemps été oublié : sur plus de mille compagnons de la Libération, seules six étaient des femmes. Leur "
            "engagement a cependant pesé : en 1944, les Françaises ont enfin obtenu le droit de vote."),
    Q("L-22", "immigration-positive", [
        S("(a) D’où vient la famille de Kylian Mbappé ?", 2, ["son père est camerounais", "sa mère est d’origine algérienne"], d=2),
        S("(b) Que représentait l’équipe de France de 1998 pour beaucoup de Français ?", 1, ["une France « black, blanc, beur » / unie dans sa diversité"], d=3),
        S("(c) Quelles autres contributions culturelles sont mentionnées ? Donnez deux exemples.", 2, ["la cuisine (couscous, plat préféré des Français)", "la musique (raï, rap)",
                                                                                                     "la langue (mots arabes dans l’argot)"], d=3),
    ], title="Le sport et la diversité", kind="listen", intro=f"Écoutez ce reportage. {REP}",
      audio="Fils d’un père camerounais et d’une mère d’origine algérienne, Kylian Mbappé est devenu le symbole d’une France diverse. Ce n’est pas "
            "nouveau : en 1998, l’équipe de France championne du monde, avec Zinédine Zidane, était surnommée « black, blanc, beur », et beaucoup y "
            "voyaient l’image d’un pays uni dans sa diversité. L’apport de l’immigration dépasse le sport : le couscous est régulièrement élu plat "
            "préféré des Français, le raï et le rap ont transformé la musique, et l’argot des jeunes est plein de mots arabes comme « kiffer » ou "
            "« toubib »."),
    Q("L-23", "extreme-droite", [
        mc("(i) En 2002, Jean-Marie Le Pen …", ["est arrivé au second tour de l’élection présidentielle.", "a gagné l’élection.", "a quitté la politique.", "a fondé le parti."], "A", d=2),
        mc("(ii) Cette élection a provoqué …", ["d’énormes manifestations contre l’extrême droite.", "l’indifférence générale.", "la fin du Front National.", "un changement de Constitution."], "A", d=3),
        mc("(iii) Au second tour, Jacques Chirac …", ["a obtenu plus de 82 % des voix.", "a perdu de peu.", "ne s’est pas présenté.", "a soutenu Le Pen."], "A", d=3),
        mc("(iv) En 2022, Marine Le Pen …", ["a obtenu plus de 41 % au second tour.", "a été élue présidente.", "n’était pas candidate.", "a obtenu 5 %."], "A", d=3),
    ], title="21 avril 2002", kind="listen", intro=f"Écoutez ce document. {COCHEZ}",
      audio="Le 21 avril 2002, c’est le choc : Jean-Marie Le Pen, candidat du Front National, se qualifie pour le second tour de l’élection "
            "présidentielle face à Jacques Chirac. Pendant deux semaines, des centaines de milliers de personnes, dont beaucoup de lycéens, "
            "manifestent dans toute la France contre l’extrême droite. Au second tour, Chirac est réélu avec plus de quatre-vingt-deux pour cent des "
            "voix. Vingt ans plus tard, la situation a bien changé : en 2022, Marine Le Pen obtient plus de quarante et un pour cent au second tour "
            "contre Emmanuel Macron."),
    Q("L-24", "vichy", [
        S("(a) Quel âge avait Pétain en 1940 ?", 1, ["84 ans"], d=2),
        S("(b) Pourquoi beaucoup de Français lui faisaient-ils confiance au début ?", 1, ["c’était le héros de Verdun / de la Première Guerre mondiale"], d=3),
        S("(c) Qu’est-ce qui s’est passé à Montoire en octobre 1940 ?", 1, ["Pétain a rencontré Hitler / poignée de main / a annoncé la collaboration"], d=4),
        S("(d) Comment Pétain a-t-il été puni après la guerre ?", 2, ["condamné à mort", "peine commuée en prison à vie (île d’Yeu)"], d=4),
    ], title="Le maréchal Pétain", kind="listen", intro=f"Écoutez ce portrait historique. {REP}",
      audio="En juin 1940, le maréchal Philippe Pétain a quatre-vingt-quatre ans. Pour beaucoup de Français, c’est le héros de Verdun, le vainqueur "
            "de la Grande Guerre, et ils lui font confiance pour les protéger. Mais en octobre 1940, à Montoire, il serre la main d’Hitler et annonce "
            "qu’il entre « dans la voie de la collaboration ». Après la Libération, il est jugé pour trahison et condamné à mort. Le général de Gaulle "
            "commue sa peine en prison à perpétuité ; il meurt en 1951 sur l’île d’Yeu."),
    Q("L-25", "education", [
        S("(a) Combien d’élèves quittent l’école sans diplôme chaque année ?", 1, ["environ 80 000"], d=2),
        S("(b) Quelles raisons sont données pour le décrochage scolaire ? Donnez deux raisons.", 2, ["difficultés à la maison / familiales", "harcèlement", "manque de motivation / ennui / échec scolaire"], d=3),
        S("(c) Que propose l’école de la deuxième chance ?", 2, ["des cours adaptés / petits groupes", "des stages en entreprise / formation professionnelle"], d=3),
    ], title="Le décrochage scolaire", kind="listen", intro=f"Écoutez ce reportage. {REP}",
      audio="Chaque année en France, environ quatre-vingt mille jeunes quittent le système scolaire sans aucun diplôme. Les causes sont multiples : "
            "difficultés familiales, harcèlement, ou simplement l’ennui et l’impression que l’école ne sert à rien après des années d’échec. À "
            "Marseille, l’école de la deuxième chance accueille ces jeunes. Ici, pas de classes de trente : les cours se font en petits groupes, "
            "adaptés au niveau de chacun, et les élèves alternent avec des stages en entreprise pour trouver un métier."),
    Q("L-26", "medias", [
        S("(a) Qu’est-ce que TV5Monde ?", 1, ["une chaîne de télévision francophone internationale"], d=2),
        S("(b) Dans combien de pays est-elle diffusée ?", 1, ["plus de 200 pays et territoires"], d=2),
        S("(c) Quel rôle joue la radio en Afrique francophone, selon la journaliste ? Donnez deux détails.", 2, ["principal moyen d’information / dans les villages",
                                                                                                              "programmes éducatifs / santé", "accessible même sans électricité / internet"], d=4),
    ], title="Les médias francophones", kind="listen", intro=f"Écoutez ce reportage sur la francophonie. {REP}",
      audio="Créée en 1984, TV5Monde est une chaîne de télévision francophone internationale, diffusée dans plus de deux cents pays et territoires. "
            "Mais en Afrique francophone, c’est encore la radio qui domine. « Dans beaucoup de villages, explique la journaliste sénégalaise Awa "
            "Diop, la radio reste le principal moyen d’information. Elle fonctionne avec des piles, sans électricité ni internet, et elle diffuse aussi "
            "des émissions éducatives sur la santé ou l’agriculture. »"),
    Q("L-27", "travail", [
        mc("(i) En France, les femmes gagnent en moyenne …", ["environ 15 % de moins que les hommes.", "autant que les hommes.", "plus que les hommes.", "la moitié du salaire des hommes."], "A", d=2),
        mc("(ii) Une des raisons de cet écart est que les femmes …", ["travaillent plus souvent à temps partiel.", "font moins d’études.", "ne veulent pas de responsabilités.",
                                                                       "travaillent surtout la nuit."], "A", d=3),
        mc("(iii) Depuis 2019, les entreprises doivent …", ["publier un index de l’égalité.", "payer tout le monde pareil.", "embaucher seulement des femmes.", "fermer le mercredi."], "A", d=3),
        mc("(iv) Pauline pense que …", ["les mentalités évoluent trop lentement.", "le problème est réglé.", "les hommes sont plus compétents.", "l’index est inutile."], "A", d=3),
    ], title="L’égalité salariale", kind="listen", intro=f"Écoutez ce reportage. {COCHEZ}",
      audio="En France, à temps de travail égal, les femmes gagnent encore environ quinze pour cent de moins que les hommes. Une partie de l’écart "
            "s’explique par le temps partiel, beaucoup plus fréquent chez les femmes, qui s’occupent souvent davantage des enfants. Depuis 2019, "
            "toutes les entreprises de plus de cinquante salariés doivent publier chaque année un index de l’égalité entre les femmes et les hommes. "
            "Pour Pauline, ingénieure, c’est un progrès, mais insuffisant : « Les lois existent, mais les mentalités évoluent beaucoup trop "
            "lentement. »"),
    Q("L-28", "festivals", [
        S("(a) Où et quand a lieu le Festival de Cannes ?", 2, ["à Cannes / sur la Côte d’Azur", "en mai"], d=1),
        S("(b) Quel est le prix le plus prestigieux ?", 1, ["la Palme d’or"], d=2),
        S("(c) Pourquoi le festival est-il important pour la ville ? Donnez deux raisons.", 2, ["il attire des milliers de visiteurs / journalistes", "il rapporte beaucoup d’argent (hôtels, restaurants)",
                                                                                              "publicité mondiale pour la ville"], d=3),
        S("(d) Quelle critique a été faite au festival récemment ?", 1, ["peu de femmes réalisatrices récompensées / sélectionnées"], d=4),
    ], title="Le Festival de Cannes", kind="listen", intro=f"Écoutez ce reportage sur un festival. {REP}",
      audio="Chaque année au mois de mai, la petite ville de Cannes, sur la Côte d’Azur, devient la capitale mondiale du cinéma. Pendant douze "
            "jours, des stars, des milliers de journalistes et des dizaines de milliers de professionnels envahissent la Croisette. Le festival "
            "rapporte des millions d’euros aux hôtels et aux restaurants, et offre à la ville une publicité incroyable. Le prix le plus prestigieux "
            "est la Palme d’or. Pourtant, le festival a souvent été critiqué : il a fallu attendre 2021 pour qu’une deuxième femme, Julia Ducournau, "
            "la remporte, et les réalisatrices restent minoritaires dans la sélection."),
]
