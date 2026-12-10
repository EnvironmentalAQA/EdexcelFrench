"""9FR0 Paper 1 Section B practice: reading (original articles and extracts).  Answers in French; candidates may use words from the
text but must not copy whole sections that include irrelevant material."""
from gen.model import Q
from bank.q_paper1 import mc, S


def R(id, topic, title, intro, text, parts, also=()):
    return Q(id, topic, parts, title=title, kind="read", also=list(also), intro=f"{intro}<br><br><i>{text}</i>")


COCHEZ = "Cochez la bonne case pour compléter chaque phrase."
REP = "Répondez aux questions en français."

QUESTIONS = [
    R("R-01", "famille", "Les grands-parents, piliers de la famille", f"Lisez cet article. {REP}",
      "En France, plus de la moitié des grands-parents gardent régulièrement leurs petits-enfants. Sans eux, de nombreux parents ne pourraient pas "
      "travailler à temps plein, car les places en crèche sont rares et chères. Mais le rôle des grands-parents a changé : ils sont plus jeunes, "
      "souvent encore actifs, et ils refusent l’image du papy en pantoufles. Beaucoup voyagent, font du sport et utilisent les réseaux sociaux "
      "pour rester en contact avec leurs petits-enfants. Les sociologues parlent même d’une « génération pivot », qui aide à la fois ses enfants "
      "et ses propres parents très âgés.",
      [S("(a) Pourquoi les grands-parents sont-ils indispensables pour beaucoup de parents ?", 2, ["ils gardent les petits-enfants (pour que les parents travaillent)",
                                                                                                  "les places en crèche sont rares / chères"], d=2),
       S("(b) En quoi les grands-parents d’aujourd’hui sont-ils différents ? Donnez deux détails.", 2, ["plus jeunes / encore actifs", "voyagent / font du sport",
                                                                                                         "utilisent les réseaux sociaux"], d=3),
       S("(c) Qu’est-ce que la « génération pivot » ?", 1, ["ils aident leurs enfants et leurs propres parents âgés"], d=4)]),
    R("R-02", "education", "Le harcèlement scolaire", f"Lisez cet article. {COCHEZ}",
      "Un élève sur dix est victime de harcèlement scolaire en France. Moqueries, insultes, exclusion du groupe : les violences continuent "
      "désormais le soir sur les réseaux sociaux, si bien que la victime n’a plus aucun répit. Depuis 2022, le harcèlement scolaire est un délit "
      "puni par la loi, et chaque établissement doit appliquer un programme de prévention, le programme pHARe. Des élèves volontaires sont formés "
      "comme « ambassadeurs » pour repérer les situations et alerter les adultes. Pour les associations, il faut surtout libérer la parole : trop "
      "de victimes se taisent par honte ou par peur.",
      [mc("(i) Le harcèlement touche …", ["un élève sur dix.", "la moitié des élèves.", "uniquement les lycéens.", "très peu d’élèves."], "A", d=1),
       mc("(ii) Avec les réseaux sociaux, …", ["le harcèlement ne s’arrête jamais.", "le harcèlement a disparu.", "les victimes sont mieux protégées.", "les parents surveillent tout."], "A", d=2),
       mc("(iii) Depuis 2022, …", ["le harcèlement scolaire est un délit.", "les portables sont autorisés en classe.", "les écoles ferment le mercredi.", "les ambassadeurs sont payés."], "A", d=2),
       mc("(iv) Selon les associations, il faut surtout …", ["encourager les victimes à parler.", "punir les parents.", "interdire internet.", "changer d’école."], "A", d=3)]),
    R("R-03", "travail", "Les jeunes et l’apprentissage", f"Lisez cet article. {REP}",
      "Longtemps considéré comme une voie réservée aux mauvais élèves, l’apprentissage connaît un succès sans précédent : plus de huit cent mille "
      "contrats ont été signés l’an dernier, contre trois cent mille en 2017. L’État verse une aide de plusieurs milliers d’euros aux entreprises qui "
      "embauchent un apprenti. Les jeunes, eux, apprécient d’être payés pendant leurs études et d’acquérir une véritable expérience. Lucas, "
      "apprenti boulanger, ne regrette rien : « Au lycée, je m’ennuyais. Ici, j’apprends un métier et je sais que j’aurai un emploi. » Certains "
      "économistes s’inquiètent toutefois du coût de ces aides pour les finances publiques.",
      [S("(a) Comment l’image de l’apprentissage a-t-elle changé ?", 1, ["avant c’était pour les mauvais élèves, maintenant c’est un succès / très populaire"], d=3),
       S("(b) Pourquoi les entreprises embauchent-elles plus d’apprentis ?", 1, ["l’État leur verse une aide (financière)"], d=2),
       S("(c) Quels avantages l’apprentissage offre-t-il aux jeunes ? Donnez deux détails.", 2, ["être payé pendant les études", "acquérir de l’expérience", "trouver un emploi"], d=2),
       S("(d) Pourquoi certains économistes sont-ils inquiets ?", 1, ["les aides coûtent cher à l’État / aux finances publiques"], d=3)]),
    R("R-04", "musique", "Les quotas à la radio", f"Lisez cet article. {COCHEZ}",
      "Depuis 1996, les radios françaises doivent consacrer au moins quarante pour cent de leur programmation musicale à des chansons d’expression "
      "française, dont la moitié de nouveaux talents. À l’époque, l’objectif était de défendre la chanson française face à la domination des "
      "artistes américains et britanniques. Aujourd’hui, les radios musicales pour les jeunes protestent : selon elles, le public écoute surtout "
      "du rap et de la musique électronique internationale sur les plateformes, où il n’existe aucune règle. Elles demandent donc plus de souplesse.",
      [mc("(i) Les radios doivent diffuser …", ["au moins 40 % de chansons en français.", "uniquement des chansons françaises.", "20 % de musique classique.", "seulement des nouveaux talents."], "A", d=2),
       mc("(ii) La loi voulait …", ["protéger la chanson française.", "interdire la musique américaine.", "promouvoir l’anglais.", "réduire la publicité."], "A", d=2),
       mc("(iii) Les plateformes de streaming …", ["ne sont soumises à aucun quota.", "doivent respecter les mêmes quotas.", "sont interdites en France.", "ne diffusent pas de rap."], "A", d=3),
       mc("(iv) Les radios pour les jeunes veulent …", ["que la règle soit plus souple.", "plus de quotas.", "fermer.", "diffuser uniquement de la chanson française."], "A", d=3)]),
    R("R-05", "medias", "La désinformation", f"Lisez cet article. {REP}",
      "Pendant la pandémie, les fausses informations ont circulé plus vite que le virus : remèdes miracles, théories du complot, faux témoignages. "
      "Une étude du MIT a montré qu’une information fausse a soixante-dix pour cent de chances de plus d’être partagée qu’une information vraie, "
      "car elle provoque souvent la peur ou la colère. En France, la loi de 2018 contre la manipulation de l’information permet à un juge de faire "
      "retirer rapidement de fausses nouvelles pendant les campagnes électorales. Mais pour beaucoup de spécialistes, la meilleure arme reste "
      "l’éducation aux médias dès le collège.",
      [S("(a) Quels exemples de fausses informations sont cités ? Donnez deux exemples.", 2, ["remèdes miracles", "théories du complot", "faux témoignages"], d=2),
       S("(b) Pourquoi les fausses informations sont-elles plus partagées ?", 1, ["elles provoquent la peur / la colère (des émotions fortes)"], d=3),
       S("(c) Que permet la loi de 2018 ?", 1, ["à un juge de faire retirer (rapidement) les fausses nouvelles pendant les élections"], d=4),
       S("(d) Quelle solution les spécialistes préfèrent-ils ?", 1, ["l’éducation aux médias (au collège)"], d=3)]),
    R("R-06", "festivals", "La galette des rois", f"Lisez cet article. {COCHEZ}",
      "Début janvier, les boulangeries françaises vendent plus de trente millions de galettes des rois. La tradition, liée à la fête chrétienne de "
      "l’Épiphanie, consiste à cacher une petite figurine, la fève, dans la pâte. Le plus jeune de la famille se met sous la table et désigne qui "
      "reçoit chaque part. Celui ou celle qui trouve la fève devient roi ou reine et porte une couronne en papier. Aujourd’hui, la fête n’a plus "
      "grand-chose de religieux : on partage la galette au bureau, à l’école, entre amis. Même le président de la République reçoit chaque année "
      "une galette géante, mais sans fève : il ne peut pas devenir roi !",
      [mc("(i) La galette des rois est liée à …", ["l’Épiphanie.", "Noël.", "Pâques.", "la fête nationale."], "A", d=1),
       mc("(ii) Le plus jeune …", ["décide qui reçoit chaque part.", "mange la galette en premier.", "cache la fève.", "porte toujours la couronne."], "A", d=2),
       mc("(iii) Aujourd’hui, la fête est …", ["surtout un moment de partage, plus que religieux.", "interdite dans les écoles.", "uniquement religieuse.", "célébrée en été."], "A", d=3),
       mc("(iv) La galette du président n’a pas de fève parce que …", ["un président ne peut pas devenir roi.", "il est allergique.", "elle est trop grande.", "c’est interdit par la loi."], "A", d=3)]),
    R("R-07", "immigration-positive", "Les médecins venus d’ailleurs", f"Lisez cet article. {REP}",
      "Dans les campagnes françaises, les médecins manquent cruellement. Pour remplir les « déserts médicaux », de nombreuses communes ont "
      "recruté des médecins venus de Roumanie, d’Algérie ou de Tunisie. À Saint-Amand, petit village de l’Indre, le docteur Benali est arrivé il "
      "y a cinq ans. « Les habitants devaient faire quarante kilomètres pour voir un médecin. Maintenant, je reçois trente patients par jour. » "
      "Pourtant, les médecins diplômés hors de l’Union européenne doivent passer des examens difficiles et attendre parfois des années avant "
      "d’obtenir le droit d’exercer pleinement, avec un salaire inférieur à celui de leurs collègues français.",
      [S("(a) Qu’est-ce qu’un « désert médical » ?", 1, ["une zone (rurale) où il n’y a pas assez de médecins"], d=2),
       S("(b) Comment le docteur Benali a-t-il changé la vie des habitants ?", 1, ["ils ne font plus 40 km pour voir un médecin / il reçoit 30 patients par jour"], d=3),
       S("(c) Quelles difficultés rencontrent les médecins diplômés hors UE ? Donnez deux détails.", 2, ["examens difficiles", "attendre des années (pour exercer)", "salaire inférieur"], d=3)]),
    R("R-08", "integration", "Apprendre le français", f"Lisez cet article. {REP}",
      "Depuis 2016, les étrangers qui s’installent durablement en France signent un contrat d’intégration républicaine. Ils s’engagent à suivre "
      "une formation civique sur les valeurs de la République – liberté, égalité, laïcité – et, si nécessaire, jusqu’à six cents heures de cours "
      "de français. Amina, réfugiée afghane, suit ses cours trois matins par semaine. « Au début, je ne pouvais même pas acheter du pain seule. "
      "Aujourd’hui je comprends les médecins et je parle avec les professeurs de mes enfants. » Pour les associations, les cours restent "
      "insuffisants : beaucoup de femmes, qui gardent leurs enfants, ne peuvent pas y assister.",
      [S("(a) À quoi s’engagent les étrangers qui signent le contrat ? Donnez deux détails.", 2, ["une formation civique (sur les valeurs de la République)", "des cours de français (jusqu’à 600 heures)"], d=2),
       S("(b) Comment la vie d’Amina a-t-elle changé ? Donnez deux détails.", 2, ["elle peut acheter du pain seule", "elle comprend les médecins", "elle parle avec les professeurs de ses enfants"], d=2),
       S("(c) Pourquoi beaucoup de femmes ne peuvent-elles pas suivre les cours ?", 1, ["elles gardent leurs enfants"], d=3)]),
    R("R-09", "extreme-droite", "Pourquoi les jeunes votent RN", f"Lisez cet article. {REP}",
      "Aux dernières élections européennes, le Rassemblement National est arrivé en tête chez les moins de vingt-cinq ans, une première. Pour le "
      "politologue Luc Morel, plusieurs facteurs expliquent ce phénomène. D’abord, le parti est très présent sur TikTok, où son président, Jordan "
      "Bardella, compte des millions d’abonnés. Ensuite, les jeunes des petites villes se sentent oubliés : services publics qui ferment, emplois "
      "rares, loyers trop chers. Enfin, ils n’ont pas connu l’époque où le Front National de Jean-Marie Le Pen faisait scandale par ses propos "
      "racistes. « Pour eux, le RN est un parti comme les autres », conclut le politologue.",
      [S("(a) Qu’est-ce qui s’est passé pour la première fois aux élections européennes ?", 1, ["le RN est arrivé en tête chez les moins de 25 ans"], d=3),
       S("(b) Quel rôle jouent les réseaux sociaux ?", 1, ["le parti / Bardella est très présent sur TikTok avec des millions d’abonnés"], d=3),
       S("(c) Pourquoi les jeunes des petites villes se sentent-ils oubliés ? Donnez deux raisons.", 2, ["services publics qui ferment", "peu d’emplois", "loyers trop chers"], d=3),
       S("(d) Pourquoi le RN ne choque-t-il plus les jeunes ?", 1, ["ils n’ont pas connu les scandales / propos racistes de Jean-Marie Le Pen"], d=4)]),
    R("R-10", "france-occupee", "Extrait d’un journal intime, 1942", f"Lisez cet extrait d’un journal imaginaire. {REP}",
      "Paris, 8 juin 1942. Ce matin, pour la première fois, j’ai porté l’étoile jaune pour aller au lycée. Maman l’avait cousue hier soir sur mon "
      "manteau, sans rien dire. Dans le métro, une dame âgée m’a souri et m’a serré la main ; un homme, lui, m’a regardé avec dégoût. En classe, "
      "Hélène s’est assise à côté de moi comme d’habitude, mais deux filles ont changé de place. On n’a plus le droit d’aller au cinéma, ni à la "
      "piscine, ni dans les jardins publics. Papa dit qu’il faut garder la tête haute. Moi, j’ai peur de ce qui viendra après.",
      [S("(a) Qu’est-ce qui a changé pour l’auteure ce jour-là ?", 1, ["elle a porté l’étoile jaune (pour la première fois)"], d=2),
       S("(b) Décrivez deux réactions différentes des gens dans le métro.", 2, ["une dame lui a souri / serré la main", "un homme l’a regardée avec dégoût"], d=2),
       S("(c) Quelles interdictions sont mentionnées ? Donnez deux exemples.", 2, ["le cinéma", "la piscine", "les jardins publics"], d=2),
       S("(d) Comment l’auteure se sent-elle à la fin ?", 1, ["elle a peur (de l’avenir)"], d=3)]),
    R("R-11", "vichy", "La propagande de Vichy", f"Lisez cet article. {COCHEZ}",
      "Affiches, films, chansons, portraits dans toutes les écoles : le régime de Vichy a construit un véritable culte autour du maréchal Pétain. "
      "Les enfants chantaient « Maréchal, nous voilà ! » chaque matin en classe. La propagande présentait la défaite de 1940 comme la conséquence "
      "de la décadence de la République et désignait des coupables : les juifs, les communistes et les francs-maçons. Elle exaltait le retour à la "
      "terre et les valeurs traditionnelles. Peu à peu, avec les pénuries et le STO, la population a cessé d’y croire.",
      [mc("(i) Le culte de Pétain passait par …", ["des affiches, des films et des chansons.", "des élections libres.", "des journaux étrangers.", "la radio de Londres."], "A", d=2),
       mc("(ii) Selon la propagande, la défaite était due …", ["à la décadence de la République.", "à l’armée allemande.", "à de Gaulle.", "aux Britanniques."], "A", d=3),
       mc("(iii) La propagande désignait comme coupables …", ["les juifs, les communistes et les francs-maçons.", "les paysans.", "les soldats.", "les enfants."], "A", d=3),
       mc("(iv) La population a cessé de croire à la propagande à cause …", ["des pénuries et du STO.", "de la victoire de 1940.", "des vacances.", "de la télévision."], "A", d=3)]),
    R("R-12", "resistance", "La Libération de Paris", f"Lisez cet article. {REP}",
      "Le 19 août 1944, alors que les Alliés approchent, les résistants parisiens se soulèvent. Les policiers en grève occupent la préfecture, des "
      "barricades apparaissent dans les rues. Pendant six jours, les combats font des centaines de morts. Hitler a ordonné de détruire la ville, "
      "mais le général allemand von Choltitz n’exécute pas cet ordre. Le 25 août, la 2e division blindée du général Leclerc entre dans Paris, et "
      "le lendemain, de Gaulle descend les Champs-Élysées devant une foule immense. Dans son discours, il déclare : « Paris libéré par lui-même ».",
      [S("(a) Comment les Parisiens se sont-ils soulevés ? Donnez deux détails.", 2, ["les policiers en grève ont occupé la préfecture", "des barricades dans les rues", "combats contre les Allemands"], d=2),
       S("(b) Quel ordre Hitler avait-il donné, et qu’est-il devenu ?", 2, ["détruire Paris", "von Choltitz ne l’a pas exécuté"], d=3),
       S("(c) Pourquoi de Gaulle insiste-t-il sur « Paris libéré par lui-même » ?", 1, ["pour montrer que les Français / résistants se sont libérés eux-mêmes (pas seulement les Alliés) / fierté nationale"], d=5)]),
    R("R-13", "famille", "Vivre seul", f"Lisez cet article. {COCHEZ}",
      "Un Français sur cinq vit seul, deux fois plus qu’en 1975. Ce phénomène touche surtout les personnes âgées, souvent veuves, mais aussi de plus "
      "en plus de jeunes actifs dans les grandes villes, qui choisissent de retarder la vie en couple. Pour certains, la solitude est un choix de "
      "liberté ; pour d’autres, elle est subie et devient un véritable problème de santé publique. Des initiatives se multiplient, comme la "
      "colocation intergénérationnelle : un étudiant loue une chambre à bas prix chez une personne âgée en échange de petits services et de compagnie.",
      [mc("(i) Le nombre de personnes vivant seules …", ["a doublé depuis 1975.", "a baissé depuis 1975.", "est resté stable.", "concerne seulement les jeunes."], "A", d=2),
       mc("(ii) Les jeunes actifs qui vivent seuls …", ["retardent la vie en couple.", "habitent à la campagne.", "sont tous au chômage.", "vivent chez leurs parents."], "A", d=3),
       mc("(iii) Pour certaines personnes, la solitude …", ["pose un problème de santé.", "est toujours un choix.", "n’existe pas.", "est interdite."], "A", d=3),
       mc("(iv) Dans la colocation intergénérationnelle, l’étudiant …", ["paie peu en échange de compagnie et de services.", "paie très cher.", "vit avec d’autres étudiants.", "travaille à temps plein."], "A", d=2)]),
    R("R-14", "education", "Extrait de roman : le premier jour", f"Lisez cet extrait d’un roman imaginaire. {REP}",
      "Quand je suis entré dans la cour du lycée Henri-IV, j’ai compris tout de suite que je n’étais pas à ma place. Les autres élèves se "
      "connaissaient déjà ; ils parlaient de leurs vacances à New York ou au ski, de leurs parents avocats ou médecins. Moi, je venais de Bobigny, "
      "et mon père conduisait un bus. Mon professeur de collège avait insisté pour que je postule : « Tu as le niveau, Karim, ne laisse personne te "
      "dire le contraire. » Ce premier jour, pourtant, j’ai eu envie de reprendre le RER et de rentrer chez moi.",
      [S("(a) Pourquoi Karim pense-t-il qu’il n’est pas à sa place ? Donnez deux raisons.", 2, ["les autres se connaissaient déjà", "ils parlent de vacances à New York / au ski",
                                                                                                 "leurs parents sont avocats / médecins (milieu favorisé)"], d=3),
       S("(b) Qu’est-ce qui montre que Karim vient d’un milieu modeste ?", 1, ["il vient de Bobigny / son père conduit un bus"], d=2),
       S("(c) Quel rôle son professeur de collège a-t-il joué ?", 1, ["il l’a encouragé à postuler / lui a dit qu’il avait le niveau"], d=2),
       S("(d) Comment Karim se sent-il à la fin de l’extrait ?", 1, ["il a envie de rentrer chez lui / découragé / mal à l’aise"], d=3)]),
    R("R-15", "travail", "Le droit à la déconnexion", f"Lisez cet article. {REP}",
      "Depuis 2017, les salariés français ont un « droit à la déconnexion » : les entreprises de plus de cinquante employés doivent fixer des règles "
      "pour que leurs salariés ne soient pas obligés de répondre aux courriels le soir, le week-end ou pendant les vacances. Certaines entreprises "
      "bloquent même leurs serveurs de messagerie après vingt heures. L’objectif est de lutter contre le stress et le burn-out. Pourtant, selon un "
      "sondage, plus de la moitié des cadres continuent de consulter leurs messages en dehors des heures de travail, par peur d’être mal vus.",
      [S("(a) Qu’est-ce que le « droit à la déconnexion » ?", 1, ["ne pas être obligé de répondre aux courriels en dehors du travail (soir, week-end, vacances)"], d=2),
       S("(b) Quelle mesure certaines entreprises ont-elles prise ?", 1, ["bloquer les serveurs de messagerie après 20 heures"], d=2),
       S("(c) Quel est l’objectif de la loi ?", 1, ["lutter contre le stress / le burn-out"], d=2),
       S("(d) Pourquoi la loi n’est-elle pas toujours respectée ?", 1, ["les cadres ont peur d’être mal vus / continuent par peur"], d=3)]),
    R("R-16", "musique", "La musique africaine à Paris", f"Lisez cet article. {COCHEZ}",
      "Paris est devenue l’une des capitales mondiales des musiques africaines. Des artistes venus du Mali, du Congo ou de Côte d’Ivoire y ont "
      "enregistré leurs albums depuis les années 1980. Aujourd’hui, l’afropop et le coupé-décalé remplissent les salles parisiennes, et la "
      "chanteuse franco-malienne Aya Nakamura est l’artiste francophone la plus écoutée dans le monde. Pourtant, certains critiques lui reprochent "
      "son langage, mélange d’argot, de français et de mots africains. Pour ses fans, c’est au contraire la preuve que la langue française est vivante.",
      [mc("(i) Depuis les années 1980, Paris …", ["attire des artistes africains pour enregistrer.", "interdit la musique africaine.", "n’a pas de salles de concert.", "exporte du jazz."], "A", d=2),
       mc("(ii) Aya Nakamura est …", ["l’artiste francophone la plus écoutée au monde.", "une chanteuse d’opéra.", "inconnue hors de France.", "une chanteuse belge."], "A", d=2),
       mc("(iii) On lui reproche …", ["son langage.", "ses vêtements.", "ses prix.", "son âge."], "A", d=2),
       mc("(iv) Pour ses fans, son langage montre que …", ["le français est une langue vivante.", "le français est en danger.", "l’anglais domine.", "il faut parler correctement."], "A", d=3)]),
    R("R-17", "medias", "La presse écrite en crise", f"Lisez cet article. {REP}",
      "En vingt ans, les ventes des quotidiens nationaux ont chuté de moitié. Les kiosques ferment les uns après les autres, et de nombreux journaux "
      "régionaux ont réduit leurs effectifs. Pour survivre, les journaux misent sur les abonnements numériques : Le Monde compte aujourd’hui plus "
      "de cinq cent mille abonnés en ligne, davantage que ses lecteurs papier. Mais la gratuité de l’information sur internet a habitué le public "
      "à ne pas payer, et la publicité est captée en grande partie par Google et Facebook.",
      [S("(a) Comment les ventes de journaux ont-elles évolué ?", 1, ["elles ont chuté de moitié (en 20 ans)"], d=2),
       S("(b) Donnez deux conséquences de cette crise.", 2, ["les kiosques ferment", "les journaux régionaux réduisent leurs effectifs / licencient"], d=2),
       S("(c) Quelle stratégie Le Monde a-t-il adoptée ?", 1, ["les abonnements numériques / en ligne"], d=2),
       S("(d) Pourquoi est-il difficile de faire payer les lecteurs ?", 1, ["ils sont habitués à l’information gratuite sur internet"], d=3),
       S("(e) Pourquoi les journaux gagnent-ils moins d’argent grâce à la publicité ?", 1, ["la publicité va à Google et Facebook"], d=3)]),
    R("R-18", "festivals", "Le carnaval en Martinique", f"Lisez cet article. {REP}",
      "En Martinique, le carnaval dure cinq jours, juste avant le mercredi des Cendres. Le dimanche gras, des milliers de personnes défilent en "
      "costumes colorés au rythme des tambours. Le mardi, tout le monde s’habille en rouge et noir pour les « diables rouges », et le mercredi, on "
      "porte du noir et du blanc pour l’enterrement de Vaval, le roi du carnaval, une grande marionnette qu’on brûle le soir. Héritée de "
      "l’esclavage, la fête était autrefois un moment où les esclaves pouvaient se moquer de leurs maîtres.",
      [S("(a) Quand a lieu le carnaval ?", 1, ["avant le mercredi des Cendres / pendant cinq jours (février-mars)"], d=2),
       S("(b) Quelles couleurs porte-t-on le mardi et le mercredi ?", 2, ["le mardi : rouge et noir", "le mercredi : noir et blanc"], d=2),
       S("(c) Qui est Vaval et que lui arrive-t-il ?", 2, ["le roi du carnaval / une grande marionnette", "on le brûle (le mercredi soir)"], d=2),
       S("(d) Quel rôle la fête jouait-elle à l’époque de l’esclavage ?", 1, ["les esclaves pouvaient se moquer de leurs maîtres"], d=3)]),
    R("R-19", "integration", "Les sans-papiers", f"Lisez cet article. {COCHEZ}",
      "On estime entre trois cent mille et six cent mille le nombre d’étrangers vivant en France sans titre de séjour. Beaucoup travaillent dans "
      "des secteurs où les patrons manquent de main-d’œuvre : restauration, bâtiment, aide à domicile. Ils paient souvent des impôts, mais vivent "
      "dans la peur d’un contrôle. En 2023, plusieurs centaines de travailleurs sans papiers ont fait grève pour réclamer leur régularisation. Une "
      "loi votée en 2024 permet sous conditions de régulariser ceux qui travaillent dans des métiers en tension.",
      [mc("(i) Les sans-papiers sont …", ["entre 300 000 et 600 000.", "plus de deux millions.", "moins de 10 000.", "tous des étudiants."], "A", d=1),
       mc("(ii) Beaucoup travaillent …", ["dans des secteurs qui manquent de travailleurs.", "dans la fonction publique.", "dans les banques.", "à l’étranger."], "A", d=2),
       mc("(iii) En 2023, certains sans-papiers …", ["ont fait grève pour être régularisés.", "ont quitté la France.", "ont obtenu la nationalité.", "ont créé un parti."], "A", d=2),
       mc("(iv) La loi de 2024 …", ["permet de régulariser certains travailleurs.", "interdit toute régularisation.", "supprime les contrôles.", "donne le droit de vote."], "A", d=3)]),
    R("R-20", "extreme-droite", "La société civile face au racisme", f"Lisez cet article. {REP}",
      "Fondée en 1984, l’association SOS Racisme s’est fait connaître avec son badge en forme de main jaune et son slogan « Touche pas à mon pote ». "
      "Elle organise des concerts, intervient dans les écoles et réalise des « testings » : de faux candidats, aux profils identiques mais aux noms "
      "différents, se présentent à l’entrée des discothèques ou envoient des CV, pour prouver les discriminations. Ces opérations ont permis de faire "
      "condamner plusieurs établissements. Selon l’association, les actes racistes ont pourtant augmenté ces dernières années.",
      [S("(a) Comment SOS Racisme s’est-elle fait connaître ? Donnez deux détails.", 2, ["un badge en forme de main (jaune)", "le slogan « Touche pas à mon pote »"], d=2),
       S("(b) Expliquez ce qu’est un « testing ».", 2, ["de faux candidats aux profils identiques mais aux noms différents", "pour prouver la discrimination (discothèques / CV)"], d=4),
       S("(c) Quel résultat les testings ont-ils obtenu ?", 1, ["plusieurs établissements ont été condamnés"], d=3)]),
    R("R-21", "france-occupee", "Le marché noir", f"Lisez cet article. {REP}",
      "Sous l’Occupation, les Allemands prélevaient une grande partie de la production agricole française. Les rations officielles ne dépassaient "
      "pas mille deux cents calories par jour, à peine la moitié des besoins d’un adulte. Pour survivre, les citadins cultivaient des légumes dans "
      "les jardins publics, élevaient des lapins sur leur balcon ou allaient à vélo chercher de la nourriture à la campagne. Le marché noir "
      "permettait aux plus riches de manger à leur faim, mais les prix étaient dix fois plus élevés qu’en boutique.",
      [S("(a) Pourquoi la nourriture manquait-elle ?", 1, ["les Allemands prenaient une grande partie de la production agricole"], d=2),
       S("(b) Que représentaient les rations officielles ?", 1, ["1 200 calories / la moitié des besoins d’un adulte"], d=2),
       S("(c) Comment les citadins essayaient-ils de survivre ? Donnez deux exemples.", 2, ["cultiver des légumes dans les jardins publics", "élever des lapins sur le balcon", "aller à la campagne à vélo"], d=2),
       S("(d) Pourquoi le marché noir était-il injuste ?", 1, ["seuls les riches pouvaient payer / prix dix fois plus élevés"], d=3)]),
    R("R-22", "resistance", "Jean Moulin", f"Lisez cet article. {COCHEZ}",
      "Préfet de Chartres en 1940, Jean Moulin refuse de signer un document accusant faussement des soldats africains de l’armée française de "
      "crimes. Révoqué par Vichy, il rejoint de Gaulle à Londres en 1941. Parachuté en France, il a pour mission d’unir les mouvements de "
      "résistance, très divisés politiquement. Il y parvient en mai 1943 en créant le Conseil national de la Résistance. Mais un mois plus tard, "
      "il est arrêté à Caluire, près de Lyon, et meurt sous la torture. Ses cendres sont transférées au Panthéon en 1964.",
      [mc("(i) En 1940, Jean Moulin était …", ["préfet.", "soldat.", "ministre.", "journaliste."], "A", d=1),
       mc("(ii) Il a été révoqué parce qu’il …", ["a refusé de signer un faux document.", "a volé de l’argent.", "a rejoint les Allemands.", "était malade."], "A", d=3),
       mc("(iii) Sa mission était de …", ["réunir les mouvements de résistance.", "négocier avec Hitler.", "libérer Paris.", "diriger Vichy."], "A", d=2),
       mc("(iv) En 1964, …", ["ses cendres ont été transférées au Panthéon.", "il a été libéré.", "il est devenu président.", "on a découvert qu’il était vivant."], "A", d=2)]),
    R("R-23", "vichy", "La France reconnaît", f"Lisez cet article. {REP}",
      "Pendant cinquante ans, la position officielle était que « Vichy n’était pas la France » : le vrai État français était la France libre de "
      "de Gaulle, et la République n’avait donc rien à se reprocher. Le 16 juillet 1995, lors de la commémoration de la rafle du Vél d’Hiv, Jacques "
      "Chirac rompt avec cette idée : « La France, ce jour-là, accomplissait l’irréparable. » Ce discours a ouvert la voie à l’indemnisation des "
      "victimes et à l’enseignement plus précis de cette période à l’école.",
      [S("(a) Quelle était la position officielle pendant cinquante ans ?", 2, ["Vichy n’était pas la France", "la République n’avait rien à se reprocher / la vraie France était la France libre"], d=4),
       S("(b) Qu’a reconnu Jacques Chirac en 1995 ?", 1, ["la responsabilité de la France dans la rafle / la déportation"], d=3),
       S("(c) Quelles conséquences ce discours a-t-il eues ? Donnez deux détails.", 2, ["l’indemnisation des victimes", "un meilleur enseignement de cette période à l’école"], d=3)]),
    R("R-24", "immigration-positive", "La cuisine, terre de métissage", f"Lisez cet article. {COCHEZ}",
      "Le couscous, le kebab, les nems : la cuisine française d’aujourd’hui est le fruit de plusieurs vagues d’immigration. Les Italiens ont "
      "apporté la pizza à Marseille au début du vingtième siècle, les Maghrébins le couscous après la guerre, les Vietnamiens leurs restaurants à "
      "Paris dans les années 1970. Des chefs issus de l’immigration, comme Mory Sacko, d’origine malienne et sénégalaise, mélangent aujourd’hui les "
      "traditions françaises et africaines et obtiennent des étoiles au guide Michelin.",
      [mc("(i) Les Italiens ont apporté la pizza …", ["au début du vingtième siècle.", "en 2000.", "au Moyen Âge.", "après 1970."], "A", d=2),
       mc("(ii) Le couscous est arrivé …", ["avec l’immigration maghrébine après la guerre.", "avec les Vietnamiens.", "avec les Italiens.", "au dix-huitième siècle."], "A", d=2),
       mc("(iii) Mory Sacko …", ["mélange les cuisines française et africaine.", "refuse la cuisine française.", "est un chef vietnamien.", "a fermé son restaurant."], "A", d=2),
       mc("(iv) Le texte montre que l’immigration …", ["a enrichi la cuisine française.", "a détruit la gastronomie.", "n’a eu aucun effet.", "est récente."], "A", d=3)]),
    R("R-25", "education", "La réforme des rythmes scolaires", f"Lisez cet article. {REP}",
      "En 2013, le gouvernement a imposé la semaine de quatre jours et demi à l’école primaire, avec le mercredi matin travaillé, pour alléger les "
      "journées des enfants, qui étaient parmi les plus longues d’Europe. Les après-midi devaient être consacrés à des activités culturelles et "
      "sportives. Mais les communes ont eu du mal à financer et à organiser ces activités, et beaucoup de parents se sont plaints de la fatigue des "
      "enfants. En 2017, les communes ont obtenu le droit de revenir à quatre jours ; aujourd’hui, presque toutes l’ont fait.",
      [S("(a) Pourquoi le gouvernement a-t-il changé les rythmes en 2013 ?", 1, ["pour alléger les journées des enfants (parmi les plus longues d’Europe)"], d=3),
       S("(b) À quoi les après-midi devaient-ils servir ?", 1, ["des activités culturelles et sportives"], d=2),
       S("(c) Quels problèmes la réforme a-t-elle posés ? Donnez deux détails.", 2, ["difficile à financer / organiser pour les communes", "fatigue des enfants (selon les parents)"], d=3),
       S("(d) Quelle est la situation aujourd’hui ?", 1, ["presque toutes les communes sont revenues à quatre jours"], d=3)]),
    R("R-26", "travail", "Le chômage des jeunes", f"Lisez cet article. {COCHEZ}",
      "En France, près d’un jeune actif de moins de vingt-cinq ans sur cinq est au chômage, un taux supérieur à la moyenne européenne. Les jeunes "
      "sans diplôme sont les plus touchés. Beaucoup enchaînent les stages et les contrats courts avant de trouver un CDI, souvent vers trente ans. "
      "Le gouvernement a créé le « contrat d’engagement jeune », qui verse jusqu’à cinq cents euros par mois aux jeunes qui suivent un parcours "
      "intensif d’accompagnement vers l’emploi.",
      [mc("(i) Le chômage des jeunes en France est …", ["supérieur à la moyenne européenne.", "le plus bas d’Europe.", "inexistant.", "égal à zéro chez les diplômés."], "A", d=2),
       mc("(ii) Les plus touchés sont …", ["les jeunes sans diplôme.", "les ingénieurs.", "les médecins.", "les retraités."], "A", d=2),
       mc("(iii) Beaucoup de jeunes obtiennent un CDI …", ["vers trente ans.", "dès dix-huit ans.", "jamais.", "après cinquante ans."], "A", d=3),
       mc("(iv) Le contrat d’engagement jeune …", ["offre de l’argent en échange d’un accompagnement vers l’emploi.", "oblige à faire l’armée.", "supprime les stages.", "est réservé aux étudiants."], "A", d=3)]),
    R("R-27", "medias", "La télévision publique", f"Lisez cet article. {REP}",
      "France Télévisions, le groupe de télévision publique, a longtemps été financé par la redevance audiovisuelle, une taxe payée par tous les "
      "foyers qui possédaient un téléviseur. En 2022, le gouvernement l’a supprimée pour augmenter le pouvoir d’achat. Désormais, l’audiovisuel "
      "public est financé par une partie de la TVA. Les journalistes s’inquiètent : sans ressource propre, ils craignent de dépendre davantage du "
      "gouvernement et de perdre leur indépendance.",
      [S("(a) Qu’est-ce que la redevance audiovisuelle ?", 1, ["une taxe payée par les foyers qui avaient un téléviseur"], d=2),
       S("(b) Pourquoi a-t-elle été supprimée ?", 1, ["pour augmenter le pouvoir d’achat"], d=2),
       S("(c) Comment la télévision publique est-elle financée aujourd’hui ?", 1, ["par une partie de la TVA"], d=3),
       S("(d) Pourquoi les journalistes sont-ils inquiets ?", 1, ["ils craignent de dépendre du gouvernement / perdre leur indépendance"], d=4)]),
    R("R-28", "resistance", "Extrait de roman : le message", f"Lisez cet extrait d’un roman imaginaire. {REP}",
      "Louise glissa le message dans la poignée de son vélo et partit vers Grenoble. À la sortie du village, deux soldats allemands avaient installé "
      "un barrage. Son cœur battait si fort qu’elle eut peur qu’ils l’entendent. « Papiers ! » Elle sourit, tendit sa fausse carte d’identité et "
      "expliqua qu’elle allait voir sa grand-mère malade. Le plus jeune des soldats regarda longuement la photo, puis le panier rempli d’œufs. "
      "« Pour la grand-mère ? » Elle hocha la tête. Il prit deux œufs, rit, et lui fit signe de passer.",
      [S("(a) Où Louise avait-elle caché le message ?", 1, ["dans la poignée de son vélo"], d=2),
       S("(b) Qu’est-ce qui montre qu’elle avait peur ?", 1, ["son cœur battait très fort / elle avait peur qu’ils l’entendent"], d=2),
       S("(c) Comment a-t-elle trompé les soldats ? Donnez deux détails.", 2, ["une fausse carte d’identité", "elle a dit qu’elle allait voir sa grand-mère malade", "elle a souri"], d=3),
       S("(d) Comment la scène se termine-t-elle ?", 1, ["le soldat a pris deux œufs et l’a laissée passer"], d=2)]),
]
