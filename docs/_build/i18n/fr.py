"""Sprachkatalog. Medizinische Texte anhand von PRUEFLISTE.md prüfen."""

T = {'maps_hl': 'De',
 'crumb.home': 'Accueil',
 'skip': 'Aller au contenu',
 'brand.aria': 'Dr. Hildegard Muhle, page d’accueil',
 'nav.aria': 'Navigation principale',
 'menu.label': 'Menu',
 'menu.aria': 'Menu',
 'menu.schwerpunkte': 'Domaines de consultation',
 'lang.nav': 'Langue',
 'lang.aria': 'Choisir la langue, langue actuelle : {name}',
 'btn.termin': 'Prendre rendez-vous',
 'btn.termin_kurz': 'Rendez-vous<span class="lg"> au cabinet</span>',
 'telefon': 'Téléphone',
 'fax': 'Fax',
 'email': 'E-mail',
 'sprechzeiten': 'Heures de consultation',
 'anschrift': 'Adresse',
 'faq_h': 'Questions fréquentes',
 'extern_link': ' (lien externe, nouvelle fenêtre)',
 'extern_seite': ' (lien externe, nouvelle fenêtre)',
 'praxis.sprechzeiten': 'Lun.–ven., 9 h–17 h',
 'praxis.sprechzeiten_lang': 'Du lundi au vendredi, de 9 h à 17 h',
 'praxis.termine': 'Sur rendez-vous',
 'praxis.abrechnung': 'Cabinet privé. Facturation selon le barème allemand GOÄ pour les personnes assurées à '
                      'titre privé, bénéficiaires de la Beihilfe ou qui règlent elles-mêmes leurs soins.',
 'NAV': {'funktionelle-medizin.html': 'Médecine fonctionnelle',
         'longevity.html': 'Longévité',
         'leistungen.html': 'Prestations',
         'ueber-mich.html': 'À propos du Dr. Muhle',
         'team.html': 'Équipe',
         'flugmedizin.html': 'Médecine aéronautique',
         'kontakt.html': 'Contact'},
 'SCHWERPUNKTE': {'ernaehrungsmedizin.html': 'Nutrition et médecine Mayr',
                  'hormonmedizin.html': 'Médecine hormonale et métabolique',
                  'schmerzmedizin.html': 'Médecine de la douleur',
                  'osteopathie.html': 'Ostéopathie et médecine manuelle',
                  'akupunktur-tcm.html': 'Acupuncture et MTC',
                  'integrative-onkologie.html': 'Soins de soutien en oncologie intégrative'},
 'foot.claim': 'Cabinet privé de médecine fonctionnelle et de longévité à Baden-Baden.',
 'foot.h_praxis': 'Cabinet',
 'foot.h_medizin': 'Médecine',
 'foot.h_aerztin': 'Le cabinet et le médecin',
 'foot.h_recht': 'Informations légales',
 'foot.alle_leistungen': 'Toutes les prestations',
 'foot.kontakt_anfahrt': 'Contact et accès',
 'foot.chat_btn': 'Ouvrir l’assistant du cabinet',
 'foot.notfall': 'Urgence : 112 · Service médical de garde : 116117',
 'chat.launch': 'Assistant du cabinet',
 'ld.payment': 'Facturation privée selon le barème GOÄ',
 'abb.h2': 'Un rendez-vous commence par un échange.',
 'abb.text': 'Le cabinet fixe les rendez-vous par téléphone, par e-mail ou via son assistant. Un temps '
             'suffisant est prévu pour le premier entretien.',
 'med.h': 'Information médicale',
 'med.notfall': 'En cas d’urgence, appelez le 112. Vous pouvez joindre le service médical de garde au '
                '116117.',
 'js.menu_open': 'Menu',
 'js.menu_close': 'Fermer',
 'js.video_pause': 'Mettre la vidéo en pause',
 'js.video_play': 'Lire la vidéo',
 'js.map_title': 'Carte : {ort}',
 'js.chat_title': 'Assistant du cabinet',
 'js.chat_sub': 'Questions sur le cabinet et demandes de rendez-vous',
 'js.chat_close': 'Fermer l’assistant',
 'js.chat_consent_h': 'Avant de commencer',
 'js.chat_consent': ['Vos messages sont transmis au fournisseur d’IA Anthropic pour qu’il puisse vous '
                     'répondre.',
                     'Veuillez <strong>ne pas saisir d’informations détaillées sur votre santé</strong>. Un '
                     'mot sur le motif de votre demande suffit.',
                     'L’assistant ne donne pas de conseils médicaux et ne fixe pas lui-même les rendez-vous. '
                     'Le cabinet confirme chaque rendez-vous.',
                     'En cas d’urgence, appelez le 112.'],
 'js.chat_more': 'Pour en savoir plus, consultez la <a href="{url}">déclaration de confidentialité</a>.',
 'js.chat_ok': 'J’ai lu les informations et je donne mon accord.',
 'js.chat_start': 'Démarrer l’assistant',
 'js.chat_log': 'Historique de la conversation',
 'js.chat_label': 'Votre message',
 'js.chat_send': 'Envoyer',
 'js.chat_hint': 'Entrée pour envoyer, Maj + Entrée pour ajouter une ligne.',
 'js.chat_you': 'Vous : ',
 'js.chat_bot': 'Assistant : ',
 'js.chat_hello': 'Bonjour. Je réponds à vos questions sur le cabinet, notamment sur les horaires, l’accès '
                  'et les prestations, et je recueille votre demande de rendez-vous. Comment puis-je vous '
                  'aider ?',
 'js.chat_fail': 'Votre message n’a pas pu être traité. Veuillez réessayer plus tard ou appeler le cabinet '
                 'au {tel}.',
 'js.chat_empty': 'Veuillez saisir un message.',
 'js.chat_offline': 'L’assistant n’est pas encore connecté au serveur du cabinet. Veuillez appeler le '
                    'cabinet au {tel} ou écrire à {mail}.',
 'js.chat_wait': 'Réponse en cours de rédaction…',
 'home.title': 'Dr. Muhle | Médecine fonctionnelle à Baden-Baden',
 'home.desc': 'Cabinet privé du Dr. med. Hildegard Muhle à Ludwig-Wilhelm-Platz, Baden-Baden : médecine '
              'fonctionnelle, longévité, naturopathie et médecine aéronautique selon le GOÄ.',
 'home.hero_aria': 'Entrée',
 'home.switch_aria': 'Choisir l’accent',
 'home.modi': [('Médecine fonctionnelle', 'Cause, système et temps.', 'Médecine fonctionnelle à Baden-Baden'),
               ('Longévité', 'Force, sommeil et métabolisme.', 'Médecine de la longévité à Baden-Baden')],
 'home.chaps_aria': 'Les domaines de la pratique',
 'home.kapitel': [('Approche',
                   'Médecine fonctionnelle',
                   "Les problèmes sont considérés dans l'interaction de la nutrition, des hormones, du "
                   'métabolisme, du sommeil et de la charge.'),
                  ('Précautions',
                   'Longévité',
                   'Les années qui se passent sont à l’accent et à la détermination.'),
                  ('Traitement',
                   'Prestations',
                   "Six points clés, de la médecine alimentaire à l'oncologie accompagnée."),
                  ('médecin',
                   'Dr. Hildegard Muhle',
                   "études à Aachen et Munich, stations à NIH à Washington, aujourd'hui dans la pratique "
                   'privée Baden-Baden.'),
                  ('Horaires de conversation aérienne',
                   'Médecine aéronautique',
                   'Les questions de santé autour des vols, personnalisés et avec les documents appropriés '
                   'clarifiés.'),
                  ('Arrivée',
                   'Ludwig-Wilhelm-Platz 7',
                   'Au milieu de Baden-Baden, deux parcs en quelques minutes à pied.')],
 'home.mehr': 'Découvrir',
 'home.mehr_aria': 'Découvrir {title}',
 'home.quali_h': 'Qualifications',
 'home.quali': ['Médecin spécialiste en médecine générale',
                'Méthodes de soins naturels',
                'Acupuncture',
                'Chirothérapie',
                'médecine sportive',
                'Osteopathie'],
 'fm.title': 'Médecine fonctionnelle à Baden-Baden | Dr. Muhle',
 'fm.desc': 'Médecine fonctionnelle dans la pratique privée Dr. Muhle, Baden-BadenCause avant symptôme, '
            'système avant organe, diagnostic justifié au lieu de pauses de test.',
 'fm.h1': 'Médecine fonctionnelle à Baden-Baden',
 'fm.lede': 'Les plaies sont considérées en interaction: la nutrition, la digestion, les hormones, le '
            "métabolisme, l'inflammation, le sommeil et la charge.",
 'fm.prinz_h': 'Six principes',
 'fm.prinz_p': 'Pas une vision du monde, mais un mode de travail.',
 'fm.sys_h': 'Sept systèmes',
 'fm.sys_p': 'Les plaintes sont ordonnées selon les fonctions du corps, pas selon les domaines spécialisés.',
 'fm.ablauf_h': 'déroulement',
 'fm.ablauf_p': 'Du premier entretien au contrôle du cours, en calme et compréhensible.',
 'fm.diag_h': 'Diagnostic avec justification',
 'fm.diag_p': 'Les paquets de test partagés produisent souvent des résultats sans conséquence.',
 'fm.grenzen_h': 'Les frontières',
 'fm.grenzen_p': "Ce qui est la médecine fonctionnelle se révèle aussi en ce qu'elle n'est pas.",
 'fm.grenzen': [('Aucun nom de médecin',
                 '« Médecine fonctionnelle » n’est pas un nom protégé. il décrit ici une manière de '
                 'fonctionner, pas une qualification supplémentaire.'),
                ('Pas de remplacement',
                 'Les lignes directrices de diagnostic et de traitement restent prioritaires et ne sont ni '
                 'remplacées ni retardées.'),
                ('Aucune promesse de guérison',
                 'La qualité des preuves varie selon la procédure et est ouverte dans la conversation.'),
                ('Pas de soins de soi',
                 'Les médicaments prescrits ne sont pas modifiés ou suspendus de manière indépendante.')],
 'lon.title': 'Médecine de la longévité à Baden-Baden | Dr. Muhle',
 'lon.desc': 'L’heure de Longevity Baden-BadenLa santé, la prévention et le diagnostic raisonnable – sans '
             'promesses anti-âge et sans interprétation de l’âge biologique.',
 'lon.h1': 'Médecine de la longévité à Baden-Baden',
 'lon.lede': 'L’essentiel est le domaine de la santé : les années que l’on passe fonctionnellement et '
             'indépendamment.',
 'lon.saeulen_h': 'Sept piliers',
 'lon.saeulen_p': "Les tailles d'influence les plus lourdes sur les années saines sont connues depuis "
                  "longtemps. ils viennent d'abord.",
 'lon.diag_h': 'Diagnostic',
 'lon.diag_p': "On mesure ce qu'une décision porte. la force d'expression se produit par le cours.",
 'lon.abgr_h': 'Une délimitation claire',
 'lon.abgr_p': 'La médecine de longévité ne promet pas des années de vie. elle travaille sur les facteurs '
               'qui peuvent être prouvés.',
 'lon.med': "L'heure de conversation Longevity complète les offres légales de précaution et de précoce et ne "
            'les remplacera pas.',
 'leist.title': 'Prestations du cabinet Dr. Muhle | Baden-Baden',
 'leist.desc': 'Les prestations de la pratique privée Dr. Hildegard Muhle dans Baden-Baden: six points clés '
               'et le spectre entier avec le déroulement, les limites et les risques par procédé.',
 'leist.h1': 'Les prestations de la pratique privée',
 'leist.lede': 'Six points clés et tout le spectre, chacun avec des limites ouvertes.',
 'leist.sp_h': 'Six points principaux',
 'leist.sp_p': "La priorité qui se tient est déterminée en fonction de l'histoire et de la découverte.",
 'leist.mehr': 'En savoir plus',
 'leist.mehr_aria': 'En savoir plus : {name}',
 'leist.ges_h': 'Tout le spectre',
 'leist.ges_p': "Chaque procédure avec le déroulement, les limites et les risques. Il n'est appliqué que ce "
                'qui est justifié par une évaluation médicale.',
 'leist.med': "Les descriptions servent à l'orientation et ne remplacent pas l'examen, le diagnostic ou la "
              'recommandation personnelle du traitement. la médecine orientée ne sera ni remplacée ni '
              'retardée par des procédures complémentaires.',
 'det.einordnung_h': 'Unisance',
 'det.sicherheit_h': 'Sécurité et frontières',
 'det.sicherheit_p': 'Risques, contre-indications et l’état de la science – complètement, à démontrer.',
 'det.quellen_h': "Les sources d'installation",
 'ueber.title': 'Dr. med. Hildegard Muhle | Parcours | Baden-Baden',
 'ueber.desc': 'Dr. med. Hildegard MuhleMédecine générale : le passage de la RWTH Aachen et LMU München À '
               "propos de ce NIH à Washington jusqu'à la pratique privée Baden-Baden.",
 'ueber.lede': 'médecin spécialisé en médecine générale. médecine scolaire, recherche fonctionnelle de cause '
               'et procédures de soins naturels médicaux dans une pratique privée dans Baden-Baden.',
 'ueber.haltung_h': 'attitude',
 'ueber.haltung_lede': 'Ceux qui ont longtemps travaillé dans la clinique, le service d’urgence et la '
                       'pratique connaissent les deux expériences : la médecine qui sauve des vies et '
                       'l’heure de parole où toutes les découvertes sont inédites et l’homme n’est pas '
                       'encore en bonne santé.',
 'ueber.haltung_p': 'Pour la seconde situation, il ne faut pas une nouvelle foi, mais plus de systémique.',
 'ueber.werdegang_h': 'La transition',
 'ueber.werdegang_p': 'De Aachen à Washington Baden-Baden.',
 'ueber.stationen': [('Études et Promotion',
                      'Études médicales à la RWTH Aachen Et celui qui LMU MünchenPromotion à Klinikum '
                      'Großhadern dans la gynécologie et l’aide à l’accouchement.'),
                     ('thérapie naturelle',
                      'Dans le modèle de Munich de TU et LMU, il est arrivé tôt à la thérapie naturelle, '
                      'plus tard même docent pour les procédures naturelles.'),
                     ('NIH, Washington',
                      "collaboration dans une commission d'experts sur la thérapie de la fièvre du cancer."),
                     ('Memorial Sloan-Kettering, New York',
                      'Station dans un grand centre oncologique des États-Unis.'),
                     ('Inde et Chine', 'études sur les systèmes médicaux traditionnels.'),
                     ('Clinique et service de notaire',
                      "Chirurgie et ortopédie, service d'urgence et clinique pour les procédures de guérison "
                      'naturelle, dernier en tant que médecin supérieur à la Max Grundig Klinik Bühlerhöhe.'),
                     ('La pratique privée en Baden-Baden',
                      'Médecine scolaire, recherche fonctionnelle de cause et procédures de guérison '
                      'naturelle sous un toit.')],
 'ueber.quali_h': 'Qualifications',
 'ueber.quali': [('Médecin spécialiste en médecine générale', ''),
                 ('Les noms supplémentaires',
                  'Méthodes de guérison naturelle, homéopathie, acupuncture, médecine sportive, chirurgie'),
                 ('Osteopathie', 'Diplôme de DAAOMême l’ostéopathie infantile'),
                 ('Acupuncture', 'Diplôme de B DÄGfA')],
 'ueber.knows': ['Médecine fonctionnelle',
                 'Longévité',
                 'Méthodes de soins naturels',
                 'Osteopathie',
                 'Acupuncture',
                 'Médecine aéronautique'],
 'team.title': 'Équipe du cabinet Dr. Muhle | Baden-Baden',
 'team.desc': "L'équipe de la pratique privée Dr. Hildegard Muhle dans Baden-Baden: trois employées pour la "
              "téléphonie, la réception, la planification des dates et l'organisation.",
 'team.h1': 'L’équipe de la pratique',
 'team.lede': "Amical sur le téléphone, soigneusement dans l'organisation, calme à la réception.",
 'team.h2': "Au téléphone, à la réception, à l'heure de la conversation",
 'team.p': "Trois employées accompagnent votre date de la première demande jusqu'à la suite.",
 'kontakt.title': 'Contact et accès | Cabinet Dr. Muhle, Baden-Baden',
 'kontakt.desc': 'La pratique privée Dr. Hildegard Muhle, Ludwig-Wilhelm-Platz 7, 76530 Baden-Baden: '
                 'Téléphone 07221 3579543, heures de conversation Mo-Fr 9–17h, stationnement à proximité.',
 'kontakt.h1': 'Contact et accès',
 'kontakt.lede': '{strasse}, {plz} {ort}. {termine}.',
 'kontakt.termin_lede': '{termine}. Un temps suffisant est prévu pour votre premier entretien.',
 'kontakt.mail_hint': 'N’hésitez pas à fournir des informations de santé détaillées par e-mail.',
 'kontakt.chat_p': "Prenez votre décision de date et la conduisez à la pratique. La pratique s'inscrit pour "
                   'confirmer.',
 'kontakt.chat_btn': 'Ouvrir l’assistant du cabinet',
 'kontakt.praxis_h': 'Cabinet',
 'kontakt.sprachen': 'Langue',
 'kontakt.abrechnung': 'La facturation',
 'kontakt.anfahrt_h': 'Arrivée et parking',
 'kontakt.anfahrt_p': 'La pratique est située au centre de la ville, quelques pas de la Lichtentaler Allee.',
 'kontakt.parken': '{adr}, à quelques minutes à pied du cabinet',
 'kontakt.bus_h': 'bus',
 'kontakt.bus_p': 'Arrêt Augustaplatz, quelques minutes à pied',
 'kontakt.barriere_h': 'barrière d’accès',
 'kontakt.notfall_h': 'En cas d’urgence',
 'kontakt.notfall_p': 'Si vos symptômes mettent votre vie en danger, appelez immédiatement le 112. En dehors '
                      'des heures de consultation, appelez le service médical de garde au 116117.',
 'map.h': 'Carte de Google Maps',
 'map.p': 'Le lien ouvre Google Maps dans une nouvelle fenêtre. Google reçoit des données, dont votre '
          'adresse IP. Consultez la <a class="lnk" href="datenschutz.html#maps">déclaration de '
          'confidentialité</a>.',
 'map.load': 'Carte chargée',
 'map.open': 'Ouvrir dans Google Maps',
 'flug.title': 'Médecine aéronautique à Baden-Baden | Dr. Muhle',
 'flug.desc': 'Médecine aérienne en Baden-BadenExamen médical, renouvellement ou renouvellement médical, '
              'expiration, documents accompagnant et formulaires à télécharger.',
 'flug.h1': 'Médecine aérienne en Baden-Baden',
 'flug.lede': "Examinations aériennes et conseils pour les classes d'aptitude:",
 'flug.klassen_aria': "Classes d'aptitude",
 'flug.klassen': ['Classe 1', 'Classe 2', 'LAPL', 'Personnel de cabine'],
 'flug.trust_h': 'Reconnaissance au Luftfahrt-Bundesamt',
 'flug.trust_p': 'Experts en médecine aérienne (AME)',
 'flug.unt_h': 'enquêtes',
 'flug.unt_p': "La nature et la portée s'orientent selon la classe et l'occasion.",
 'flug.unters': [('Première enquête',
                  "Première évaluation d'aptitude pour une classe, même lors de la transition à une classe "
                  'supérieure, par exemple LAPL à la classe 2.'),
                 ('prolongation',
                  "L'examen, tant que le certificat de validité de la même classe est encore valide."),
                 ('Renouveau', 'Étude si la validité du certificat d’exécution a déjà expiré.'),
                 ('Conseils sur les changements',
                  'De nouvelles découvertes, médicaments ou opérations sont ordonnées médicalement.')],
 'flug.ablauf_h': "La fin d'une date",
 'flug.ablauf_p': "Dans trois étapes de la demande d'obtention.",
 'flug.steps': [('Date et demande',
                 "fixer une date et remplir à l'avance la demande d'un certificat de validité."),
                ('enquête',
                 "Conversation, examen physique et test de vue; la portée s'adresse à la classe et à "
                 "l'occasion."),
                ('Trouvez et suivez les étapes',
                 'Le résultat est discuté. si des documents spécialisés supplémentaires sont nécessaires, il '
                 'sera clarifié ensemble.')],
 'flug.mitbringen_h': 'Mélanger',
 'flug.unterlagen': ["Pass de passeport ou carte d'identité valide",
                     'Le dernier certificat d’exigence (Medical) et la licence, si elle est disponible',
                     'Liste actuelle des médicaments ainsi que des résultats pertinents et des rapports '
                     'médicaux',
                     "Les lunettes ou les lentilles de contact et, s'ils sont disponibles, la réglementation "
                     'actuelle des lunettes',
                     'La demande préalablement remplie (Download below)'],
 'flug.formulare_h': 'Formulaire à télécharger',
 'flug.downloads': [('demande', "Demande d'un certificat de validité", '1 page'),
                    ('Questionnaire', 'Le questionnaire « Mental Health »', '2 pages'),
                    ('Guide', "Rapport d'enquête oculaire", '1 page')],
 'flug.pdf_sprache': 'PDF en allemand',
 'flug.stand': 'Mis à jour le {datum}',
 'flug.oeffnen': 'ouvrir',
 'flug.pdf_neu': ' (PDF, nouvelle fenêtre)',
 'flug.faqs': [('Y a-t-il un aéronef dans Baden-Baden?',
                'La pratique privée Dr. Muhle à am Ludwig-Wilhelm-Platz 7 Offre une heure de conversation '
                "médicale de vol. Quelles classes d'aptitude sont examinées, est figurée au sommet de cette "
                'page.'),
               ('Comment puis-je prolonger ma classe médicale 2 ?',
                "Prévoyez un rendez-vous avant l'expiration. apportez le médecin actuel, la licence, une "
                "liste de médicaments et, le cas échéant, votre aide visuelle. L'examen d'extension se fait "
                'tant que le certificat de la même classe est encore valide.'),
               ('Quelle est la différence entre prolongation et rénovation ?',
                "Une prolongation est effectuée avec un certificat d'aptitude encore valide de la même "
                "classe, une renouvellement après l'expiration de la validité."),
               ('Qu’est-ce que le changement dans une classe supérieure ?',
                "Pour la première fois, un certificat d'aptitude d'une classe supérieure est demandé, par "
                'exemple LAPL Celle-ci est considérée comme une première enquête pour cette classe.'),
               ('Quels formulaires dois-je remplir à l’avance?',
                "La demande d'un certificat de validité et, si nécessaire, le questionnaire « Mental Health "
                '». les deux sont disponibles en PDF ci-dessus.'),
               ('Puis-je voler avec de nouveaux médicaments ou après une opération?',
                'Cela ne peut être évalué que individuellement. apportez des résultats et une liste de '
                "médicaments; l'enregistrement se fait dans l'heure de conversation.")],
 'flug.abb_h2': 'Date de l’heure de la conversation médicale.',
 'flug.abb_text': "Préparez la date à temps avant l'expiration de votre médical. Pour des questions sur la "
                  'date appropriée, la pratique vous aidera par téléphone.',
 'recht.impressum': 'Mentions légales',
 'recht.datenschutz': 'Confidentialité',
 'recht.haftung': 'Limitation de responsabilité',
 'recht.hinweis': 'Ce document est disponible en allemand. Le texte allemand fait foi.',
 'recht.impressum_title': 'Mentions légales | Dr. Hildegard Muhle',
 'recht.impressum_desc': 'Mentions légales en allemand du cabinet du Dr. med. Hildegard Muhle, '
                         'Ludwig-Wilhelm-Platz 7, Baden-Baden, avec les informations professionnelles '
                         'prévues au § 5 DDG.',
 'recht.datenschutz_title': 'Confidentialité | Dr. Hildegard Muhle',
 'recht.datenschutz_desc': 'Déclaration de confidentialité en allemand du cabinet Dr. Muhle à Baden-Baden '
                           'sur l’assistant, le lien externe vers Google Maps et vos droits.',
 'recht.haftung_title': 'Limitation de responsabilité | Dr. Muhle',
 'recht.haftung_desc': 'Limitation de responsabilité en allemand du cabinet Dr. Muhle à Baden-Baden : '
                       'information médicale, assistant, contenus, liens et droits d’auteur.',
 'nf.title': 'Page introuvable | Dr. Muhle',
 'nf.desc': 'Cette adresse est introuvable sur le site du cabinet Dr. Hildegard Muhle à Baden-Baden. '
            'Retrouvez la page d’accueil ou les coordonnées du cabinet.',
 'nf.h1': 'Page introuvable',
 'nf.lede': 'Elle a peut-être été déplacée. Vous pouvez continuer à l’aide des liens ci-dessous.',
 'nf.links': ['Aller à l’accueil en français', 'Prestations', 'Contact et accès'],
 'nf.anrufen': 'Ou appelez le {tel}',
 'nf.sprache': 'Aller à l’accueil en français',
 'ALT': {'gespraech': 'Conversation médicale en pratique',
         'praxis-raum': 'Spaces de traitement de la pratique',
         'empfang': 'Réception de la pratique',
         'detail': 'Détails des salles de pratique',
         'labor': 'Échantillons de sang au laboratoire',
         'labor2': 'Laboratoire de travail',
         'mikrobiom': 'Les aliments frais sur une table',
         'ernaehrung': 'Un repas équilibré',
         'mayr': 'Les légumes frais',
         'kraeuter': 'Les herbes guérisées',
         'wasser': "Surface d'eau calme",
         'haende': "Les mains lors d'un examen manuel",
         'akupunktur': "Nadeaux d'acupuncture dans des emballages stériles",
         'schmerz': 'Situation de traitement calme',
         'onko': 'Mystère',
         'hormone': 'Les tubes de laboratoire pour le diagnostic hormonal',
         'bewegung': 'Une promenade dans la nature',
         'schlaf': 'Lieu de retrait calme avec des lignes',
         'wald': 'La forêt noire lumineuse',
         'wald2': 'La nuée au-dessus de la forêt noire',
         'allee': 'Lichtentaler Allee En automne',
         'portrait': 'Dr. Hildegard Muhle',
         'portrait2': 'Dr. Hildegard Muhle Dans la conversation',
         'team1': 'Collaborateur de la pratique',
         'team2': 'Collaborateur de la pratique',
         'team3': 'Collaborateur de la pratique',
         'flug': 'Un avion au-dessus des nuages',
         'cockpit': 'Vue du cockpit',
         'fliegerarzt': 'Examen médical aérien',
         'stadt': "Baden-Baden De l'air",
         'stadt2': 'Regardez les toits de Baden-Baden',
         'stadt3': 'Baden-Baden Entre les collines de la forêt noire',
         'stadt4': 'Baden-Baden avec fondation',
         'hero-poster': ''},
 'SYSTEME': [('l’assimilation',
              'Digestion, réception, microbiome',
              'Ce que le corps prend et exploite décide avec tout le reste.'),
             ('énergie',
              'métabolisme cellulaire, charge, fatigue',
              'La fatigue persistante est un symptôme, pas un diagnostic.'),
             ('Défense & inflammation',
              'système immunitaire, inflammation silencieuse, allergie',
              "L'inflammation est une réaction sensée jusqu'à ce qu'elle reste."),
             ('Biotransformation',
              "Le foie, les reins, l'extraction, l'environnement",
              'Le foie et les reins traitent et se séparent eux-mêmes. la question est ce qui les gêne.'),
             ('Communication',
              'Les hormones, les substances, les règles',
              'Les hormones agissent dans les cercles de règles, jamais comme une valeur unique.'),
             ('Transports',
              'Cœur, circuit, vaisseaux, lymphes',
              'La pression artérielle, les lipides et le sucre reste la base de toute évaluation.'),
             ('Structure et psychologie',
              'Appareil de mouvement, sommeil, stress',
              'Le corps, le sommeil et la charge ne peuvent pas être traités séparément.')],
 'PRINZIPIEN': [('Cause avant symptôme', 'Un symptôme est une indication, pas une explication.'),
                ('Système avant organe',
                 'Les plaintes sont rarement retenues dans les limites spécialisées.'),
                ('Le temps avant le tatouage', "L'histoire détaillée est la découverte la plus importante."),
                ("Mesure de l'humidité", 'Le diagnostic est dûment choisi, pas comme un paquet.'),
                ('Supplément au lieu de remplacer', 'La médecine orientée reste la priorité.'),
                ('Participation au lieu de règlement', 'Les objectifs sont fixés et révisés ensemble.')],
 'ABLAUF': [('Premier entretien',
             "Le cours, l'historique, les médicaments et les résultats disponibles, en détail et en calme.",
             ['Temps', 'Préparation', 'médicaments', 'Objectifs']),
            ('Examen et diagnostic',
             "L'enquête sur l'image de plainte, le laboratoire et d'autres explications uniquement avec une "
             'question claire.',
             ['enquête', 'Un laboratoire justifié', 'Éliminer les signes d’alerte']),
            ('Rencontre de découvertes',
             "Ce que les résultats montrent, ce qu'ils ne montrent pas et combien la déclaration est sûre.",
             ['Résultats dans le contexte', 'Questions ouvertes']),
            ('Plan de traitement',
             'Peu de mesures révisibles, avec des avantages, des risques et des alternatives discutées à '
             "l'avance.",
             ['Des étapes claires', 'Utiliser le risque', 'quotidienne']),
            ('Le cours',
             "L'effet et l'objectif sont régulièrement réévalués, le cas échéant, le diagnostic.",
             ['Contrôle', 'Adaptation'])],
 'FAQ_HOME': [('Qu’est-ce que la médecine fonctionnelle, et qu’est-ce qui n’est pas ?',
               '<p>La médecine fonctionnelle est une approche de travail axée sur le système: les dégâts ne '
               "sont pas seulement attribués à un organe, mais sont considérés dans l'interaction de la "
               "nourriture, de la digestion, des hormones, du métabolisme, de l'inflammation, du sommeil, de "
               "l'exercice et de la charge.</p><p>Il n'est pas son nom de médecin spécialiste, il n'est pas "
               "un substitut pour la médecine orientée et il n'y a pas de promesses de guérison. La qualité "
               'des preuves diffère considérablement en fonction de la question et de la procédure et est '
               'désigné ouvertement dans la conversation.</p>'),
              ('La pratique est-elle une pratique privée ?',
               '<p>Le paiement est effectué conformément à la réglementation des frais pour les médecins '
               '(GOÄPour les assureurs privés, les aides et les auto-payants. si et dans quelle mesure un '
               'porteur de coûts remboursera, dépend du contrat respectif et doit être clarifié à '
               "l'avance.</p>"),
              ('Combien de temps dure une première conversation ?',
               "<p>Une anamnèse fonctionnelle prend beaucoup plus de temps qu'une date de routine. le délai "
               "concret est discuté dans l'accord de date afin que les préhistories, les résultats et les "
               'objectifs soient complètement disponibles.</p>'),
              ('Quels documents dois-je apporter ?',
               '<p>Les lettres et résultats actuels des médecins, les valeurs de laboratoire antérieures, '
               "une liste complète des médicaments ainsi qu'une liste de tous les suppléments alimentaires "
               "et les préparations végétales. Plus l'historique est complète, plus le diagnostic ultérieur "
               'peut être ciblé.</p>'),
              ('La médecine fonctionnelle remplace-t-elle mon traitement antérieur ?',
               '<p>Non. Les diagnostics nécessaires et les traitements guidés ne doivent pas être remplacés '
               'ni retardés. Les médicaments prescrits ne doivent pas être modifiés ou suspendus de manière '
               'indépendante. Les mesures complémentaires sont coordonnées avec les médecins traitant.</p>'),
              ('Les valeurs de laboratoire sont-elles fixées en paquets majeurs ?',
               '<p>Non. le diagnostic est justifié et sélectionné en fonction de la question. Les paquets de '
               'tests réguliers génèrent souvent des résultats sans conséquence du traitement et de '
               'nouvelles incertitudes. Les procédures de test non validées ne sont pas utilisées comme base '
               'de diagnostic.</p>')],
 'LONGEVITY_SAEULEN': [('Force et résistance',
                        'mouvement',
                        "La force musculaire et la résistance font partie des tailles d'influence les plus "
                        'recherchées pour les années suivantes.'),
                       ('métabolisme et nutrition',
                        'métabolisme',
                        'La pression artérielle, le sucre sanguin et le métabolisme des graisses déterminent '
                        'plus que tout supplément alimentaire.'),
                       ('sommeil et régénération',
                        'Rétablissement',
                        "Le sommeil n'est pas une taille restante, mais un facteur médical propre."),
                       ('Le stress et la psychologie',
                        'La charge',
                        'La charge chronique modifie le cours et la traitabilité de nombreuses maladies.'),
                       ('Prévention et détection précoce',
                        'Précautions',
                        'Les mesures les plus efficaces sont connues depuis des décennies. ils viennent '
                        "d'abord."),
                       ('Environnement et vie quotidienne',
                        'Exposition',
                        'Le lieu de travail, le terrain de vie et les modèles de mouvement appartiennent à '
                        "l'histoire."),
                       ('Relations et sens',
                        'Facteurs sociaux',
                        'L’intégration sociale est l’un des facteurs de santé les plus cohérents.')],
 'LONGEVITY_MESSEN': [('Risques cardiométabolisants',
                       'La pression artérielle, les lipides, le sucre dans le sang, les niveaux rénales et '
                       'hépatiques, la formation sanguine: la base de données la plus chargée.'),
                      ('Composition et fonction du corps',
                       'Le cours de poids, la force et la charge disent souvent plus que une valeur de '
                       'laboratoire unique.'),
                      ('Inflammation et micro-aliments',
                       'Une valeur sans référence clinique crée une incertitude.'),
                      ('Résultat au lieu de moment',
                       'La force d’expression se produit par la répétition dans des conditions '
                       'comparables.')],
 'LONGEVITY_NICHT': [('Aucune promesse anti-aging',
                      'Aucune mesure médicale ne peut garantir une prolongation de la durée de vie en cas '
                      'particulier.'),
                     ('Pas d’interprétation de l’âge biologique',
                      'Les horloges épigénétiques ne sont pas validées pour les décisions de traitement '
                      'individuelles.'),
                     ('Aucun médicament Longevity sans indication',
                      "Il est prescrit uniquement en cas d'indication confirmée et selon l'évaluation du "
                      'risque-benefit.'),
                     ('Aucun programme à haute dose sur doute',
                      'Les infusions et les protocoles de supplément sans défaut prouvé ne sont pas '
                      'justifiés.')],
 'FAQ_LONGEVITY': [('Que signifie Longevity dans la médecine ?',
                    "<p>La médecine de longévité se concentre sur le domaine de la santé, c'est-à-dire sur "
                    'les années que vous passez fonctionnellement et indépendamment, et non seulement sur la '
                    'durée de vie.</p>'),
                   ('Une longévité peut-elle prolonger ma vie ?',
                    '<p>Pour les mesures individuelles (telles que le contrôle de la pression artérielle et '
                    "des lipides, l'absence de nicotine, l'activité physique et la détection précoce du "
                    'cancer), il y a des données chargées au niveau de la population.</p>'),
                   ('Est-ce que mon âge biologique est déterminé ?',
                    "<p>Les tests commerciaux sur l'âge biologique ou les horloges épigénétiques ne sont pas "
                    'suffisamment validés pour les décisions de traitement individuelles et ne sont pas '
                    'utilisés ici comme base thérapeutique.</p>'),
                   ("Est-ce que j'ai des infusions ou des vitamines hautes doses?",
                    '<p>Seulement avec des indications médicales confirmées. un défaut démontré peut être '
                    "traité de manière ciblée. Cela ne suit pas l'utilité générale des doses élevées; selon "
                    'la substance, la surdosage et les interactions sont possibles.</p>'),
                   ('Qu’est-ce qui diffère d’un check-up ?',
                    "<p>Un check-up est une réception de moment. L'heure de conversation Longevity complète "
                    "la précaution de base par l'historique fonctionnelle, la fonction et la charge, ainsi "
                    'que par un cours avec quelques objectifs vérifiables. Les offres légales de précaution '
                    'et de précaution ne sont pas remplacées.</p>'),
                   ('Pour qui la lecture n’est pas adaptée ?',
                    "<p>En cas de maladies aiguës, de signes d'alerte ou d'une maladie non expliquée, la "
                    'clarification régulière est première. la prévention ne remplacera pas le diagnostic et '
                    'ne doit pas le retarder.</p>')],
 'SPEKTRUM': [('Diagnostic & Ordonnance',
               [('Anamnèse fonctionnelle',
                 'Au début, il y a une préhistoire détaillée: le cours des douleurs sur le temps, les '
                 'déclencheurs, les phases de la vie, les maladies précoce, les opérations, les médicaments, '
                 "les suppléments alimentaires, la nutrition, le sommeil, l'exercice et les charges. Les "
                 'résultats présents sont observés et classés. Cette histoire est le principal élément de '
                 "base diagnostique et ne remplacera pas l'examen physique ou le diagnostic apparatif."),
                ('Diagnostic de laboratoire ciblé',
                 'Les essais de laboratoire sont justifiés et liés à la question. Une valeur individuelle '
                 'permet rarement une décision: le moment de mesure, les fluctuations naturelles, les '
                 'médicaments et les troubles cliniques influencent son importance. Les paquets de test '
                 'individuels produisent souvent des résultats sans conséquence de traitement. Les '
                 'procédures de test non validées ne sont pas utilisées comme base de diagnostic.'),
                ('Statut alimentaire et nutritif',
                 'Les habitudes alimentaires, les tolérances, le cours de poids et les indices possibles '
                 "d'une fourniture insuffisante sont capturés. Un défaut démontré peut être traité de "
                 "manière ciblée. Cela ne suit pas l'utilité générale des doses élevées, et même les "
                 'préparations en vente libre peuvent causer des effets secondaires et des interactions.'),
                ('L’instrument médical environnemental',
                 'La médecine environnementale étudie si les douleurs peuvent être liées à des influences '
                 "provenant du lieu de vie, du lieu de travail ou d'autres expositions. Les conseils "
                 "comprennent une histoire précise de la maladie et de l'exposition, des résultats existants "
                 "et un examen général de cause médicale. La cause et l'effet ne peuvent pas toujours être "
                 'clairement indiqués. Les tests non validés et les mesures de désintoxication passives ne '
                 'remplacent pas un diagnostic compréhensible.')]),
              ('Nutrition, digestion et régulation',
               [('Thérapie nutritionnelle',
                 'La thérapie alimentaire est un conseil médicalement fondé, personnalisé pour les maladies '
                 'qui sont affectées par la nutrition ou nécessitent des formes de régime spécifiques. Au '
                 'début, le diagnostic, les habitudes alimentaires, les troubles, les médicaments et les '
                 'résultats existants sont inclus. La nutrition peut compléter sensiblement un traitement '
                 'médical, mais ne guérit pas toute maladie. Les régimes unilatérales, les interdictions non '
                 "fondées et les tests d'intolérance pauvres doivent être évités."),
                ("F.X. Médecine de Mayr et l'accompagnement du fast",
                 'Les concepts selon F.X. Mayr traitent, entre autres, le comportement alimentaire, la '
                 'digestion et une alimentation ajustée à temps. Avant un changement alimentaire éventuel, '
                 'les troubles, les maladies précoce et les médicaments sont examinés. La fermeture stricte '
                 "peut affecter la circulation, l'approvisionnement en nutriments, les électrolytes et les "
                 "effets médicaux. Pour une élimitation pauvretée des toxines présumées, il n'y a pas de "
                 'base scientifique convaincante.'),
                ('Santé intestinale et microbiome',
                 "Le terme «dématuration» n'est pas définie en médecine de manière uniforme. Les problèmes "
                 "digestifs persistants nécessitent d'abord une explication médicale de la cause. Pour les "
                 "promesses générales de nettoyage ou de détoxification, il n'y a pas de preuve chargée. Les "
                 'tests de microbiome commerciaux fournissent souvent des valeurs sans conséquence claire du '
                 'traitement; si un examen est utile, cela dépend de la question concrète.'),
                ('Thérapie hydrocoloniale',
                 'La thérapie hydrocolonale est une pulvérisation intestinale dans laquelle le liquide est '
                 "introduit et redirigé par l'intestin. pulvérisation intestinale peut causer des spasmes, "
                 "des problèmes circulatoires, des infections, des déplacements d'électrolytes et des "
                 'blessures rares. Avec des maladies intestinales, des opérations antérieures ainsi que des '
                 'maladies cardiaques ou rénales, le risque peut être augmenté.'),
                ('Médecine ortomoléculique',
                 "La médecine ortomoléculique s'occupe de vitamines, de minéraux et d'autres substances "
                 "physiques ou nutritionnelles. Une consultation sérieuse commence par l'anamnèse "
                 'alimentaire, les maladies, les médicaments et, avec un doute raisonnable de diagnostic '
                 'approprié. Pour des programmes à grande dose pour la prévention ou le traitement de '
                 'diverses maladies, les preuves sont limitées. Une prise selon le principe de « beaucoup '
                 "aide beaucoup » n'est pas médicalement justifiée."),
                ('Thérapie à haute dose de vitamines',
                 'Une thérapie à haute dose augmente les vitamines individuelles dans des quantités qui '
                 "peuvent dépasser l'alimentation habituelle. Avant une application possible, il faut "
                 "vérifier l'indication, la nutrition, les valeurs de laboratoire, la fonction des organes, "
                 'les médicaments et autres préparations. Selon la vitamine, la surdosage, les dommages aux '
                 'reins ou au foie, les risques de saignement et les interactions sont possibles. Pendant le '
                 "traitement du cancer, les préparations à haute dose ne peuvent être utilisées qu'après "
                 "consultation avec l'équipe oncologique.")]),
              ('Méthodes manuelles et réglementaires',
               [('Osteopathie',
                 "L'ostéopathie comprend des techniques d'examen manuels et de traitement dans lesquelles la "
                 'mobilité, les tissus et les connexions fonctionnelles sont évalués. Une date commence par '
                 'une histoire et un examen physique; ensuite, des techniques de mobilisation ou de légèreté '
                 "appropriées peuvent être prises. Les domaines d'utilisation possibles sont "
                 "particulièrement dans les troubles sélectionnés de l'appareil de mouvement. Les blessures "
                 "aiguës, les défauts neurologiques ou d'autres signes d'alerte doivent d'abord être "
                 'clarifiés médicamenteux.'),
                ('Chirothérapie',
                 "Chirothérapie désigne des techniques manuelles médicales pour l'étude et le traitement de "
                 "certaines troubles du système de mouvement. Après la conversation et l'examen, des "
                 'mobilisations contrôlées ou, si médicalement représentables, des impulsions ciblées '
                 'peuvent être utilisées. En particulier, les manipulations dans la colonne vertébrale '
                 "peuvent rarement causer des complications graves. Les fractures, l'osteoporose grave, les "
                 'maladies vasculaires ou les nouveaux symptômes neurologiques nécessitent une attention '
                 'particulière ou une autre explication.'),
                ('Acupuncture et TCM',
                 "Lors de l'acupuncture, des ongles fines et stériles sont placés sur les endroits du corps "
                 "sélectionnés. l'acupuncture peut être complétée selon une évaluation médicale "
                 'individuelle, par exemple, avec certains symptômes de douleur. Les preuves scientifiques '
                 "varient en fonction de l'image d'affection et les modèles traditionnels de TCM ne peuvent "
                 'pas être identiques à des structures anatomiquement prouvées.'),
                ('Neurothérapie par Dr. Huneke',
                 'Lors de la thérapie neurale, les médicaments locaux sont injectés dans des zones '
                 'sélectionnées de la peau, des muscles ou des nerfs. Avant toute application possible, le '
                 'diagnostic, les médicaments, les allergies, les risques de saignement et le lieu exact '
                 "d'injection doivent être examinés. En tant que procédures invasives, il peut provoquer, "
                 'entre autres, des saignements, des infections, des réactions allergiques, des dommages '
                 "nerveux ou vasculaires et rarement une réaction systématique sur l'esthétique locale."),
                ('Thérapie du sang propre',
                 'Dans les formes de thérapie auto-bloqueuse, le sang est pris et ensuite remis sans '
                 'modification ou réparé. quelle variante est menée doit être clairement clarifiée à '
                 "l'avance. Pour de nombreuses applications proposées, un avantage fiable n'est pas "
                 'scientifiquement prouvé. Les risques possibles sont la douleur, les gaz sanguins, les '
                 'infections, les contaminations et les réactions aux substances supplémentaires utilisées.'),
                ("Thérapie de l'ozone et de l'oxygène",
                 "Dans le cadre de la thérapie à l'ozone et à l'oxygène, différentes applications sont "
                 "combinées avec l'oxygène ou un mélange d'oxygène à l'ozone. Pour les déclarations pauvres "
                 "sur le traitement des maladies chroniques ou l'amélioration des performances, il n'y a pas "
                 "de base scientifique lourde. l'ozone ne doit pas être inhalé, et les applications "
                 "invasives peuvent entraîner des risques supplémentaires tels que l'infection, la blessure "
                 'vasculaire ou les réactions indésirables.'),
                ('Homéopathie',
                 "L'homéopathie est basée sur un concept de traitement historique et utilise généralement "
                 'des préparations fortement diluées, sélectionnées après une conversation détaillée. Une '
                 "efficacité spécifique des médicaments homéopathiques au-delà des effets placebo n'est pas "
                 "scientifiquement prouvée. l'homéopathie ne remplace pas les vaccins ni le traitement "
                 'diagnostique, médicamenteux ou chirurgical nécessaire.'),
                ('Hypnotherapie et médecine mentale',
                 "Hypnotherapy utilise un état d'attention focalisée pour traiter thérapeutiquement les "
                 'idées, les perceptions et les réactions pratiquées. Au début, les préoccupations, '
                 "l'historique de la santé, le but et les limites sont discutés; la personne concernée reste "
                 "interrogable et maintient le contrôle. L'établissement d'étude diffère considérablement "
                 "selon le domaine d'application. Il ne remplacera pas le diagnostic et le traitement "
                 'psychiatriques, psychothérapeutiques ou physiologiques nécessaires.')]),
              ('Hours de conversation spécialisés',
               [('Médecine hormonale et métabolique',
                 'Les hormones bio-identes ont la même structure moléculaire que les hormones corporelles '
                 'correspondantes. Avant un traitement possible, des troubles, des phases de vie, des '
                 'maladies précoce, des risques familiaux, des médicaments et des résultats appropriés sont '
                 "prescrits. Une application n'est demandée qu'avec des indications médicales confirmées et "
                 'selon une évaluation de risque d\'intérêt individuel. "bio-ident" ou "naturel" ne signifie '
                 'pas automatiquement plus sûr.'),
                ('Oncologie intégrative accompagnée',
                 'Nombre collectif pour les éventuelles mesures complémentaires pendant ou après un cancer. '
                 'Une consultation implique le diagnostic, le plan de thérapie oncologique, les plaintes, '
                 'les médicaments et tous les suppléments alimentaires. Les procédures complémentaires ne '
                 'guérissent pas le cancer de manière prouvée et ne doivent jamais remplacer ou retarder '
                 "l'opération, la radiation ou la thérapie standard médicamenteuse."),
                ('Mistel thérapie',
                 'Lors de la thérapie des mythes, les préparations des extraits de mythes sont généralement '
                 'administrées par injection. Avant une application complémentaire possible, le type de '
                 'cancer, la phase thérapeutique, les valeurs sanguines, les médicaments et les risques '
                 "spéciaux doivent être ajustés avec l'oncologie traitant. L'étude sur la qualité de vie et "
                 "les troubles est inégale; un effet cancérigène ou de réduction du tumor n'est pas prouvé."),
                ('Médecine de douleur',
                 'La thérapie de la douleur commence par une histoire détaillée, un examen physique et, le '
                 "cas échéant, un diagnostic supplémentaire. Après l'arrêt médical, des pierres médicinales "
                 'et non médicinales ainsi que des stratégies de gestion actives peuvent être combinées. les '
                 'objectifs peuvent être une meilleure fonction, le sommeil et la participation, pas '
                 'nécessairement une totale libération de la douleur. Nouvelles gonflements, douleur dans le '
                 "sein, respiration ou autres signes d'alerte nécessitent une explication immédiate."),
                ('Voyage et médecine aérienne',
                 'Les conseils médicaux de voyage et de vol sont axés sur les destinations, la route, la '
                 'durée, la saison, les activités prévues et les risques individuels pour la santé. Dans la '
                 'conversation personnelle, les maladies préalables, la grossesse, les médicaments, les '
                 'allergies et le statut complet du vaccin sont examinées. Les règles nationales et les '
                 'recommandations médicales peuvent changer et sont actuellement examinées.'),
                ("L'installation médicale sportive",
                 "La charge, la régénération, la tolérance à l'entraînement et les troubles de l'appareil "
                 "musculaire sont considérés en association avec le reste de l'image de la santé. Si une "
                 "enquête spécifique est significative ou nécessaire dépend de l'âge, des maladies précoce, "
                 'des facteurs de risque et de la charge planifiée. Une libération passive à la charge '
                 "sportive n'est pas possible sans évaluation personnelle.")])],
 'SERVICES': {'ernaehrungsmedizin.html': {'nav': 'Nutrition et médecine Mayr',
                                          'subtitle': 'Nutrition et digestion',
                                          'card': 'Nutrition, digestion et microbiome comme système propre: '
                                                  'accompagné par un médecin, sans promesses de '
                                                  'détoxification.',
                                          'title': 'Nutrition et médecine Mayr | Dr. Muhle, Baden-Baden',
                                          'desc': 'Médicalement accompagné de la nutrition et de la médecine '
                                                  'F.X. Mayr Baden-Baden: la digestion, les microbiomes et '
                                                  'les nutriments fonctionnellement ordonner, sans promesses '
                                                  'de détox.',
                                          'h1': 'Nutrition et médecine Mayr Baden-Baden',
                                          'lede': 'Un accompagnement médical organise la nutrition, la '
                                                  'digestion et les risques personnels. Une détoxication '
                                                  'garantie ou une perte de poids ne peut pas être retirée.',
                                          'kurz': [('La digestion comme chaîne',
                                                    "Le comportement alimentaire, l'acide gastrique, les "
                                                    'enzymes, la gale, la muqueuse et le microbiome sont '
                                                    'liés ensemble. La vue sur la chaîne aide à demander '
                                                    'plus ciblé quelle explication est utile.'),
                                                   ('« Détox » sans promesses',
                                                    '« Detox » n’est pas un terme médical défini. Il n’y a '
                                                    'pas de base chargée pour l’élimination pauvre des « '
                                                    'toxines » non désignées.'),
                                                   ('F.X. Mayr, médicalement ordonné',
                                                    'Le concept de Franz Xaver Mayr se concentre sur le '
                                                    'comportement alimentaire et une alimentation ajustée à '
                                                    'temps. Quels éléments sont sensibles et tolérants, sont '
                                                    'examinés individuellement.')],
                                          'ablauf_h': 'Examen médical et éventuel déroulement',
                                          'ablauf': [('Prévisions et enquêtes',
                                                      'Avant une alimentation fortement modifiée, il '
                                                      'convient de discuter des troubles, des maladies '
                                                      'précoce, du développement de poids, du comportement '
                                                      'alimentaire, des médicaments et des résultats '
                                                      'existants.'),
                                                     ('Planification individuelle',
                                                      "Ce n'est qu'après l'arrêt médical que vous pouvez "
                                                      'décider si et dans quelle forme un changement '
                                                      'alimentaire est représentatif. le cours et la '
                                                      'tolérance doivent être observés. une procédure pauvre '
                                                      "n'est pas appropriée à tous les individus.")],
                                          'anwendung_h': 'Rôle de la nutrition et de la digestion',
                                          'anwendung': ['Une alimentation équilibrée, un apport suffisant de '
                                                        'liquide et un comportement alimentaire adapté '
                                                        'peuvent favoriser la santé. Cependant, les troubles '
                                                        'du système digestif peuvent avoir de nombreuses '
                                                        'causes et nécessiter une explication médicale '
                                                        "lorsqu'ils sont persistants ou inhabituels.",
                                                        'Le corps dispose principalement du foie, des reins, '
                                                        'des poumons et de ses propres processus '
                                                        "métaboliques et d'excrétion. Un régime alimentaire "
                                                        'ne peut pas « nettoyer » ces organes en permanence '
                                                        "et ne remplacera pas le traitement d'une maladie "
                                                        "d'organes."],
                                          'anwendung_note': ('L’organisation réaliste',
                                                             "Il n'y a pas de garantie pour la perte de "
                                                             'poids ou pour une amélioration des troubles '
                                                             'chroniques. les objectifs et les risques '
                                                             'doivent être discutés individuellement.'),
                                          'prep_h': 'Préparation et suivi',
                                          'prep': [('Avant un changement alimentaire',
                                                    ["Pré-maladies, grossesse, troubles de l'alimentation et "
                                                     'problèmes circulatoires antérieurs.',
                                                     'Tous les médicaments et les suppléments alimentaires '
                                                     'sont mentionnés complètement.',
                                                     'En cas de diabète ou de maladies du foie, des reins ou '
                                                     "du cœur, consulter un médecin à l'avance."]),
                                                   ('Au cours et après',
                                                    ['Prendre soin de la consommation suffisante et de '
                                                     "l'apport alimentaire convenu.",
                                                     'Surveiller et signaler les plaintes et les réactions '
                                                     'circulaire.',
                                                     'Un régime alimentaire limité ne peut pas être prolongé '
                                                     'ou renforcé sans consultation.'])],
                                          'risk_h': 'Risques possibles',
                                          'risks': [('Alimentation rapide et limitée',
                                                     'Il est possible que la faim, la douleur de tête, la '
                                                     'faiblesse, la démangeaisons, les problèmes de '
                                                     'concentration, la dégradation musculaire, la '
                                                     'constipation ou la diarrhée. Une consommation '
                                                     'insuffisante de nutriments peut être pertinente pour '
                                                     'la santé.'),
                                                    ('Circuit, électrolytes et médicaments',
                                                     "Les transferts de liquides et d'électrolytes peuvent "
                                                     "affecter la circulation. l'apport alimentaire et le "
                                                     'développement du poids modifiés peuvent affecter '
                                                     "l'effet ou la dose des médicaments, en particulier "
                                                     'dans le diabète ou les maladies de la pression '
                                                     'artérielle.')],
                                          'contra_h': 'Contra-annonces et prudence particulière',
                                          'contra': ['Un fast strict ou une alimentation très restreinte '
                                                     'peut être inapproprié, entre autres, pendant la '
                                                     "grossesse et l'allaitement, dans l'enfance et "
                                                     "l'adolescence, pour les troubles de l'alimentation, le "
                                                     'sous-poids, la fragilité et certaines maladies '
                                                     'métaboliques, hépatiques, rénales ou cardiaques.',
                                                     "L'impuissance, la confusion, la vomissements "
                                                     'persistants, la faiblesse intense, les troubles du '
                                                     'rythme cardiaque, la douleur dans le sein ou '
                                                     "l'extrémité exige une explication médicale rapide."],
                                          'contra_note': ('Ne pas modifier les médicaments vous-même',
                                                          'Les médicaments prescrits ne doivent pas être '
                                                          'suspendus ou ajustés de manière indépendante en '
                                                          "raison d'un traitement. les modifications sont à "
                                                          'la main du médecin.'),
                                          'evidence_h': 'Les frontières scientifiques',
                                          'evidence': 'Pour les programmes de détoxisation ou de nettoyage '
                                                      "commerciaux, il n'y a pas de preuves convaincantes "
                                                      "pour l'élimination des toxines présumées. Les "
                                                      'changements de poids à court terme ne prouvent pas de '
                                                      'détoxisation et ne sont pas automatiquement durables. '
                                                      'Une intervention alimentaire médicalement motivée '
                                                      'doit être distinguée des promesses générales de '
                                                      'détoxisation.',
                                          'faqs': [('Un F.X. Mayr-Cure détoxifie-t-il le corps ?',
                                                    'Une distance passive de « toxines » non plus connues '
                                                    'n’est pas scientifiquement prouvée. le corps possède '
                                                    'ses propres organes métaboliques et sécréatifs.'),
                                                   ('La fête est-elle adaptée à tous ?',
                                                    "Les pré-maladies, les médicaments, l'âge, l'état "
                                                    'alimentaire et les risques personnels doivent être pris '
                                                    'en compte.'),
                                                   ('Est-ce que je peux perdre en toute sécurité ?',
                                                    'Une perte de poids et sa durabilité ne peuvent pas être '
                                                    'garanties.'),
                                                   ('Dois-je faire un test microbiome ?',
                                                    'Non automatiquement. les tests de siège commerciaux '
                                                    'fournissent souvent des valeurs sans conséquence claire '
                                                    'du traitement. si une enquête est significative, cela '
                                                    'dépend de la question concrète.'),
                                                   ('Combien de temps dure la guérison?',
                                                    'Sans une offre de pratique confirmée et un examen '
                                                    "médical individuel, aucune date sérieuse n'est "
                                                    'possible.')],
                                          'closing': "Ces informations ne remplacent pas l'étude, le "
                                                     'diagnostic ou les recommandations personnelles de la '
                                                     'nutrition et du traitement. une alimentation '
                                                     'strictement limitée ne devrait être effectuée que avec '
                                                     'un accompagnement médical en cas de risque pour la '
                                                     'santé.'},
              'hormonmedizin.html': {'nav': 'Médecine hormonale et métabolique',
                                     'subtitle': 'Hormones et métabolisme',
                                     'card': 'Les hormones agissent dans les cercles de règles. '
                                             "l'interaction est jugée, pas la valeur individuelle.",
                                     'title': 'Médecine hormonale et métabolique | Dr. Muhle',
                                     'desc': 'médecine hormonale et métabolique en Baden-BadenComprendre les '
                                             'règles, évaluer les valeurs de laboratoire en relation, '
                                             'hormones bioidentes seulement avec une indication claire.',
                                     'h1': 'médecine hormonale et métabolique en Baden-Baden',
                                     'lede': 'Les hormones sont évaluées dans le contexte: avec les '
                                             'troubles, la phase de la vie et les risques. « biodynamique » '
                                             'ne dit rien sur la nécessité ou la sécurité.',
                                     'kurz': [('Règles au lieu de valeurs individuelles',
                                               'Les thyroïdes, les reins, les hormones sexuelles et '
                                               "l'insuline agissent ensemble. Une valeur remarquable "
                                               'individuelle permet rarement une décision.'),
                                              ('Ce que signifie « bio-identité »',
                                               'Les hormones bio-identes ont la même structure que celles du '
                                               'corps. « bio-identes » ou « naturels » ne signifient pas '
                                               'automatiquement plus tolérants ou plus sûrs.'),
                                              ('Admission et réception',
                                               'Les médicaments autorisés sont vérifiés dans une procédure '
                                               "réglementée. les recettes individuelles n'ont pas "
                                               'automatiquement la même base de données.')],
                                     'ablauf_h': 'Anamnèse et diagnostic approprié',
                                     'ablauf': [('Anamnèse médicale',
                                                 'Les problèmes, le cycle ou la ménopause, les maladies '
                                                 'précoce, les opérations chirurgicales, les risques '
                                                 'familiaux, les traitements hormonaux antérieurs et tous '
                                                 'les médicaments sont discutés. Les informations sur les '
                                                 "thromboses ainsi que les maladies du sein, de l'utérus, du "
                                                 'foie et du cardiovasculaire sont particulièrement '
                                                 'importantes.'),
                                                ('L’installation diagnostique',
                                                 "L'étude nécessaire est axée sur les troubles, la phase de "
                                                 'vie et les indications possibles. les valeurs de '
                                                 'laboratoire individuelles ne doivent pas être traitées à '
                                                 "l'isolement. le temps de mesure, les fluctuations "
                                                 'naturelles, les médicaments et les troubles cliniques '
                                                 'affectent leur importance.')],
                                     'anwendung_h': "Possible utilisation uniquement en cas d'indication "
                                                    'médicale',
                                     'anwendung': ['Une thérapie hormonal peut être conçue pour certains '
                                                   'dysfonctionnements médicaux diagnostiqués ou pertes '
                                                   "hormonales. S'il est approprié dépend des avantages, des "
                                                   "risques, de l'âge, du moment, des maladies de compagnie "
                                                   'et des préférences personnelles.',
                                                   "Il n'y a pas d'effets promis pour la jeunesse, la perte "
                                                   'de poids sûre, une amélioration générale des '
                                                   'performances ou une amélioration de la sexualité.'],
                                     'anwendung_note': ('Décision commune',
                                                        'Le but du traitement, les alternatives, la forme de '
                                                        'dosage, la dose appropriée la plus faible et la '
                                                        'durée comprennent une conversation personnelle avec '
                                                        'un médecin.'),
                                     'prep_h': 'Avant et pendant la date',
                                     'prep': [('Pour la première date, apporter',
                                               ['Résultats actuels, lettres médicales et valeurs de '
                                                'laboratoire hormonaux antérieures.',
                                                'Liste complète de tous les médicaments et les suppléments '
                                                'alimentaires.',
                                                'Données sur les thromboses, les maladies cancéreuses et les '
                                                'risques familiaux.']),
                                              ('Contrôles de cours',
                                               ["Evaluer régulièrement l'efficacité, les douleurs et les "
                                                'effets secondaires.',
                                                "Vérifier à plusieurs reprises l'objectif et la durée du "
                                                'traitement.',
                                                "Les paquets de test partagés ne remplacent pas l'évaluation "
                                                'clinique.'])],
                                     'risk_h': 'Effets secondaires et risques possibles',
                                     'risks': [('Possibles plaintes',
                                                "En fonction de l'hormone et de l'application, il peut y "
                                                'avoir, entre autres, des saignements, des tensions dans le '
                                                'sein, des maux de tête, des réactions cutanées, des '
                                                "fluctuations d'humeur, des stockages de liquide ou de la "
                                                'maladie.'),
                                               ('Risques sérieux',
                                                'En fonction de la préparation, de la dose, de la forme de '
                                                'dosage et du profil de risque personnel, des événements '
                                                'cardiovasculaires, tels que les thromboses, les accident '
                                                'vasculaire cérébral, ainsi que les changements dans le '
                                                "risque de cancer du sein ou de l'utérus peuvent être "
                                                'pertinents.')],
                                     'contra_h': 'Contra-annonces et prudence particulière',
                                     'contra': ['Un traitement hormonal peut être inapproprié, entre autres, '
                                                'pour certains cancers hormonaux, saignements non clarifiés, '
                                                'thromboses antérieures, maladies hépatiques graves ou '
                                                'certains risques cardiovasculaires. Quels '
                                                "contre-indications sont applicables dépendent de l'hormone "
                                                "spécifique et de la forme d'application.",
                                                'De nouvelles douleurs de tête graves, une fracturation '
                                                'unilatérale des jambes, une souffrance respiratoire, une '
                                                'douleur du sein, des défauts neurologiques ou des '
                                                'saignements inhabituellement forts doivent être rapidement '
                                                'clarifiés médicalement.'],
                                     'contra_note': ('Ne pas se doser soi-même',
                                                     'Les hormones ne doivent pas être initiées, combinées, '
                                                     'augmentées, réduites ou suspendues de manière '
                                                     'indépendante. Les recettes individuellement préparées '
                                                     'nécessitent également une ordonnance et un contrôle '
                                                     'médical.'),
                                     'evidence_h': 'Les frontières scientifiques',
                                     'evidence': 'Pour les thérapies hormonaux autorisées, il existe des '
                                                 'lignes directrices et des informations sur le produit '
                                                 "examinées selon l'indication. Pour les recettes "
                                                 'individuellement mélangées, il manque souvent des données '
                                                 "comparables sur l'efficacité, la précision de la dosage et "
                                                 'la sécurité à long terme. Le terme "bioident" n\'est donc '
                                                 'pas une preuve de qualité ou de sécurité.',
                                     'faqs': [('Les hormones bio-identes sont-elles plus sûres ?',
                                               'La sécurité dépend de la substance active, de la dose, de la '
                                               'forme de dosage, de la durée du traitement et du profil de '
                                               'risque personnel.'),
                                              ('Un test hormonal suffit-il à la décision thérapeutique ?',
                                               "Les valeurs de laboratoire ne font qu'une partie du "
                                               'diagnostic et doivent être évaluées avec les troubles, la '
                                               'phase de vie et les risques médicaux.'),
                                              ('Les recettes individuellement préparées sont-elles '
                                               'meilleures ?',
                                               'Ils ne sont pas automatiquement plus efficaces ou plus sûrs '
                                               'que les médicaments autorisés et nécessitent une '
                                               'justification médicale claire.'),
                                              ('Combien de temps est-il traité ?',
                                               "Une durée fixe n'est pas sérieuse. les indications, les "
                                               'avantages et les risques doivent être réévalués '
                                               'régulièrement.')],
                                     'closing': "Ces informations ne remplacent pas l'examen personnel ou la "
                                                'décision de traitement individuelle. Un traitement hormonal '
                                                'nécessite une indication médicale confirmée, une '
                                                'information et une évaluation régulière des '
                                                'avantages-risques.'},
              'schmerzmedizin.html': {'nav': 'Médecine de la douleur',
                                      'subtitle': 'Comprendre la douleur',
                                      'card': 'Diagnostic soigneux, objectifs réalistes et les facteurs qui '
                                              'sont réellement changables.',
                                      'title': 'Médecine de la douleur à Baden-Baden | Dr. Muhle',
                                      'desc': 'Médecine de la douleur en Baden-Baden: un diagnostic '
                                              'soigneux, une mise en place biopsychosociale et des objectifs '
                                              'réalistes plutôt que des promesses de salut.',
                                      'h1': 'Médecine de douleur en Baden-Baden',
                                      'lede': 'La douleur a de nombreuses causes possibles. un diagnostic '
                                              'soigneux et des objectifs réalistes sont avant tout '
                                              'traitement.',
                                      'kurz': [('Aiguë et chronique',
                                                "La douleur aiguë a souvent une fonction d'alerte. la "
                                                'douleur chronique dépasse le temps de guérison attendu, '
                                                'souvent plus de trois mois.'),
                                               ('Plus qu’une découverte',
                                                'Dans les douleurs chroniques, le corps, le système nerveux, '
                                                "le sommeil, l'exercice et la charge agissent ensemble. ce "
                                                "n'est pas que les troubles sont « uniquement psychologiques "
                                                '».'),
                                               ('La vue fonctionnelle',
                                                'Le sommeil, les modèles d’exercice, la nutrition, le '
                                                'métabolisme et les effets médicamenteux sont inclus dans la '
                                                'mesure où ils sont pertinents pour l’image de '
                                                'l’affection.')],
                                      'ablauf_h': 'Anamnèse, étude et diagnostic',
                                      'ablauf': [('Une conversation détaillée',
                                                  'On enregistre la place, la force, la qualité, le cours du '
                                                  'temps, les déclencheurs, les symptômes de '
                                                  "l'accompagnement et les effets sur le sommeil, la vie "
                                                  "quotidienne et l'exercice. Les diagnostics antérieurs, "
                                                  'les traitements, les médicaments et leurs avantages ou '
                                                  'effets secondaires sont également inclus.'),
                                                 ('Examen physique',
                                                  "L'étude est axée sur l'image de l'affection et peut "
                                                  'inclure la mobilité, la force, le sentiment, les réflexes '
                                                  "et d'autres fonctions organiques ou fonctionnelles. "
                                                  "laboratoire, l'imagerie ou le diagnostic professionnel "
                                                  'sont utilisés ciblés et non automatiquement.')],
                                      'anwendung_h': 'Les bases de traitement possibles',
                                      'anwendung': ['Selon un diagnostic sécurisé, une formation '
                                                    'compréhensible, une activité adaptée, une thérapie de '
                                                    'mouvement, une auto-administration, des procédures '
                                                    "psychologiques ainsi que des médicaments ou d'autres "
                                                    'mesures non médicales peuvent être prises.',
                                                    'Les méthodes complémentaires ne doivent pas remplacer '
                                                    'le diagnostic et le traitement nécessaires. La '
                                                    'sélection concrète doit être faite en commun, '
                                                    'compréhensible et en tenant compte des risques.'],
                                      'anwendung_note': ('Objectifs réalistes',
                                                         'Les objectifs possibles sont une plus grande '
                                                         'mobilité, un meilleur sommeil, un traitement sûr '
                                                         'des troubles et une plus grande participation à la '
                                                         'vie quotidienne.'),
                                      'prep_h': 'Possibilités médicinales et non médicinales',
                                      'prep': [('Traitement médicamenteux',
                                                ['Les médicaments peuvent être pertinents temporairement ou '
                                                 'à long terme, en fonction de la douleur.',
                                                 'Les avantages, les effets secondaires, les interactions et '
                                                 'les risques de dépendance sont régulièrement examinés.',
                                                 'Plus ou plus, ce n’est pas automatiquement mieux.']),
                                               ('Traitement non médicamenteux',
                                                ["L'activité, la physiothérapie, les procédures de "
                                                 'relaxation et psychologiques peuvent jouer un rôle.',
                                                 "L'équité et la preuve diffèrent selon l'image de plainte.",
                                                 'Le sommeil, la charge et la structure quotidienne sont '
                                                 'pris en compte.'])],
                                      'risk_h': 'Risques et limites',
                                      'risks': [('Risques des traitements',
                                                 'Les médicaments peuvent affecter les fonctions des '
                                                 'organes, la capacité à réagir et la dépendance. procédures '
                                                 'physiques ou manuelles peuvent aggraver temporairement les '
                                                 'douleurs. Chaque action nécessite une instruction '
                                                 'personnelle.'),
                                                ('Les limites de la douleur thérapeutique',
                                                 'Les douleurs chroniques ne peuvent souvent pas être '
                                                 'expliquées par une seule cause ou méthode. Si le bénéfice '
                                                 'reste ou que de nouveaux symptômes apparaissent, le '
                                                 'diagnostic et le plan de traitement doivent être '
                                                 'réexaminés.')],
                                      'contra_h': 'Avertissement pour une clarification urgente',
                                      'contra': ['Une douleur soudaine plus forte, une douleur dans le sein, '
                                                 'une maladie respiratoire, un trouble de la conscience, une '
                                                 "nouvelle vertigine ou un trouble de la langue, l'obscurité "
                                                 'au pied, une perte de contrôle des pattes ou intestines, '
                                                 'une fièvre élevée, une blessure grave ou une détérioration '
                                                 'rapide doivent être immédiatement clarifiées '
                                                 'médicamenteusement.',
                                                 'De nouvelles douleurs avec une maladie tumorale connue, '
                                                 'une perte de poids sévère, une faiblesse immunitaire ou '
                                                 'des troubles augmentant la nuit nécessitent également une '
                                                 'consultation médicale précoce.'],
                                      'contra_note': ('En cas d’urgence 112',
                                                      'En cas de symptômes menacant la vie, appelez-vous '
                                                      '112Les médicaments prescrits ne doivent pas être '
                                                      'commencés, augmentés, réduits ou suspendus '
                                                      'indépendamment.'),
                                      'evidence_h': 'Orientation scientifique',
                                      'evidence': 'Les lignes directrices recommandent généralement pour les '
                                                  'douleurs chroniques un traitement individuel, actif et '
                                                  'interdisciplinaire si nécessaire. Les preuves dépendent '
                                                  "de la cause et de l'action de la douleur. Objectifs, "
                                                  'effets et effets secondaires doivent être vérifiés '
                                                  'régulièrement.',
                                      'faqs': [('Est-ce que la douleur chronique signifie que les tissus '
                                                'continuent à être endommagés?',
                                                "Non toujours. l'intensité de la douleur et les dommages "
                                                'tissus peuvent se résoudre dans le cas de troubles '
                                                "existants plus longtemps. de nouveaux signes d'alerte "
                                                'doivent néanmoins être étudiés.'),
                                               ('Le mouvement est-il dangereux en cas de douleur ?',
                                                "Après ordonnance médicale, l'activité adaptée est un "
                                                'élément important dans de nombreux troubles chroniques, '
                                                'mais doit être dosée individuellement.'),
                                               ('La liberté de douleur peut-elle être garantie ?',
                                                'Les objectifs réalistes sont fixés ensemble et peuvent '
                                                'également concerner la fonction, le sommeil et la vie '
                                                'quotidienne.'),
                                               ('Puis-je réduire les médicaments de douleur moi-même?',
                                                'Les médicaments particulièrement pris plus longtemps '
                                                'doivent être vérifiés par un médecin et, le cas échéant, '
                                                'ajustés progressivement.')],
                                      'closing': 'Cette page ne présente pas de diagnostic ni de '
                                                 'recommandation personnelle du traitement. De nouvelles '
                                                 'douleurs, graves ou inhabituelles et des défauts '
                                                 'neurologiques nécessitent une déclaration médicale '
                                                 'immédiate ou urgente.'},
              'osteopathie.html': {'nav': 'Ostéopathie et médecine manuelle',
                                   'subtitle': 'Médecine manuelle',
                                   'card': 'Examen manuel et traitement avec une indication claire et des '
                                           'limites de sécurité claires.',
                                   'title': 'Ostéopathie et médecine manuelle | Dr. Muhle',
                                   'desc': 'Osteopathie médicale et médecine manuelle Baden-Baden: Examen, '
                                           'mobilisation et chirurgie avec une indication claire et un '
                                           'examen de sécurité.',
                                   'h1': 'Osteopathie et médecine manuelle Baden-Baden',
                                   'lede': 'Les procédures manuelles nécessitent un ordre médical, des '
                                           'objectifs réalistes et des limites de sécurité claires.',
                                   'kurz': [('Qu’est-ce que l’osteopathie',
                                             "Méthodes manuelles d'examen et de traitement qui permettent "
                                             "d'évaluer la mobilité et les tissus. ils ne remplacent pas le "
                                             'diagnostic nécessaire.'),
                                            ('techniques manuelles',
                                             'La mobilisation douce, les techniques de la matière douce et '
                                             'de la détention ou les impulsions ciblées, sélectionnées selon '
                                             "le diagnostic et le risque personnel. Un bruit n'est pas une "
                                             'preuve de succès.'),
                                            ('Même pour les enfants',
                                             "Les enfants ont besoin d'un diagnostic, d'accord et de "
                                             "technique adaptés à l'âge. la prévention et le traitement des "
                                             'enfants ne sont pas remplacés.')],
                                   'ablauf_h': 'Prévision, enquête et déroulement',
                                   'ablauf': [('Consultation médicale et enquête',
                                               'Les débats sur le début et le cours des douleurs, les '
                                               'blessures, les opérations, les maladies, les médicaments et '
                                               'les résultats présents. Selon la situation, la mobilité, la '
                                               "force, la sensation et d'autres résultats physiques peuvent "
                                               'être examinés.'),
                                              ('Possibles traitements',
                                               "Après l'évaluation et le consentement, une technique "
                                               'manuelle appropriée est sélectionnée. la réaction et la '
                                               'tolérance sont observées. la durée, la portée et la '
                                               'répétition ne peuvent pas être fixées par étape.')],
                                   'anwendung_h': "Objets d'application possibles",
                                   'anwendung': ['Les procédures manuelles sont étudiées principalement pour '
                                                 "les troubles sélectionnés de l'appareil musculaire, par "
                                                 'exemple pour certaines formes de douleur de dos ou de cou. '
                                                 'Si un traitement osteopathique est approprié dépend du '
                                                 'diagnostic, du cours et des risques individuels.',
                                                 'Pour les effets sur les maladies intérieures ou les '
                                                 "problèmes de santé généraux, il n'y a pas de fondement "
                                                 'fixé. guérison ou succès de traitement sécurisé ne sont '
                                                 'pas promis.'],
                                   'anwendung_note': ('Les frontières médicales',
                                                      "L'osteopathie ne remplace pas l'imagerie nécessaire, "
                                                      "le diagnostic de laboratoire, l'évaluation médicale "
                                                      'ou le traitement aigu.'),
                                   'prep_h': 'Préparation et comportement après',
                                   'prep': [('Avant la date',
                                             ['Donner les résultats actuels, les diagnostics et les '
                                              'médicaments complètement.',
                                              "signaler les accidents, les opérations, l'osteoporose, les "
                                              'risques de saignement et les maladies vasculaires.',
                                              'Les problèmes nouveaux ou rapidement croissants doivent être '
                                              'préalablement clarifiés par un médecin.']),
                                            ('Après le traitement',
                                             ['Surveiller les plaintes provisoires et leur déroulement.',
                                              'Ajuster la charge selon les recommandations personnelles du '
                                              'médecin.',
                                              'Les symptômes inhabituellement forts, persistants ou '
                                              'neurologiques peuvent être rapidement détectés.'])],
                                   'risk_h': 'Effets secondaires et risques',
                                   'risks': [('Réactions provisoires',
                                              'Il est possible de souffrir de douleur, de sensibilité à la '
                                              'pression, de rigidité, de maux de tête, de fatigue ou de '
                                              'tendresse.'),
                                             ('Rares événements graves',
                                              'Dans la manipulation de la colonne vertébrale, des '
                                              'complications neurologiques, gonflantes ou liées à la vessie '
                                              'ont rarement été décrites. le risque personnel doit être '
                                              "examiné à l'avance.")],
                                   'contra_h': "contre-annonces et signes d'avertissement",
                                   'contra': ["Les blessures aiguës, les fractures, l'ostéoporose grave, les "
                                              'infections, les maladies tumorales dans le domaine du '
                                              'traitement, les risques élevés de saignement ou certaines '
                                              'maladies vasculaires peuvent exclure ou modifier les '
                                              'techniques manuelles.',
                                              "De nouvelles vertiges, de l'épaisseur au fil du temps, de la "
                                              'perte de contrôle des poumons ou intestins, de la douleur '
                                              "dans le sein, de l'insuffisance respiratoire, du trouble de "
                                              "la conscience, de la fièvre élevée ou de l'inquiétude après "
                                              "un accident grave doivent d'abord être clarifiés médicalement "
                                              'urgent.'],
                                   'contra_note': ('Osteopathie chez les enfants',
                                                   'Les enfants ne sont pas de petits adultes. le '
                                                   'diagnostic, le consentement et la technique manuelle '
                                                   "doivent être adaptées à l'âge. Pour de nombreuses "
                                                   'applications chez les enfants, le stock de données est '
                                                   "limité à l'efficacité et à la sécurité. le diagnostic "
                                                   'pédiatrique, la précaution et le traitement nécessaire '
                                                   'ne doivent pas être remplacés ou retardés.'),
                                   'evidence_h': 'Evidence scientifique et limites',
                                   'evidence': "Les preuves diffèrent en fonction de l'image de la plainte "
                                               'et de la technique appliquée. Pour certains '
                                               'dysfonctionnements musculo-squelettiques, il y a des indices '
                                               "sur les avantages possibles. Beaucoup d'explications "
                                               "supplémentaires et de promesses d'application ne sont pas "
                                               'suffisamment documentées.',
                                   'faqs': [("Est-ce que l'osteopathie est adaptée à tout type de douleur?",
                                             "Non. la douleur a des causes différentes. Tout d'abord, "
                                             "l'établissement médical décide si un traitement manuel est "
                                             'utile et acceptable.'),
                                            ('Faut-il briser un traitement ?',
                                             'Il existe différentes techniques manuelles. Un bruit ne prouve '
                                             'pas le succès du traitement.'),
                                            ('Combien de dates sont nécessaires ?',
                                             "Un chiffre faux n'est pas sérieux. le diagnostic, le cours et "
                                             'la réaction doivent être évalués individuellement.'),
                                            ('Est-ce que l’osteopathie peut remplacer un traitement '
                                             'spécialisé ?',
                                             'Le diagnostic et le traitement nécessaires ne doivent pas être '
                                             'retardés ou remplacés.')],
                                   'closing': "Ces informations ne remplacent pas l'examen, le diagnostic ou "
                                              'la recommandation personnelle du traitement. Pour les signes '
                                              "d'alerte aiguës, une assistance médicale est immédiate "
                                              'nécessaire.'},
              'akupunktur-tcm.html': {'nav': 'Acupuncture et MTC',
                                      'subtitle': 'Acupuncture médicale',
                                      'card': 'Une procédure complémentaire ordonnée par un médecin avec des '
                                              'limites ouvertes.',
                                      'title': 'Acupuncture et MTC | Dr. Muhle, Baden-Baden',
                                      'desc': 'Acupuncture médicale et TCM Baden-Baden en tant que procédé '
                                              'complémentaire : cours, champ d’application, risques et '
                                              'l’établissement scientifique.',
                                      'h1': 'Acupuncture et TCM Baden-Baden',
                                      'lede': "L'acupuncture peut être complémentaire dans les problèmes "
                                              'sélectionnés. les avantages, les risques et les limites sont '
                                              "discutés à l'avance.",
                                      'kurz': [('Qu’est-ce que l’acupuncture',
                                                'Des ongles fines, stériles à la fois sur les endroits du '
                                                "corps sélectionnés. Les mécanismes d'action exacts ne sont "
                                                'pas complètement clarifiés.'),
                                               ('Ce que signifie TCM',
                                                'Un système médical historiquement développé. les termes '
                                                'tels que Qi ou Meridians appartiennent à son modèle '
                                                "d'explication, pas à l'anatomie confirmée."),
                                               ('Complémentaire, après le diagnostic',
                                                "L'acupuncture peut être complémentaire dans un plan médical "
                                                'fondé: après le diagnostic, jamais à sa place.')],
                                      'ablauf_h': 'Comment se déroule une date ?',
                                      'ablauf': [('Consultation médicale et enquête',
                                                  'Des plaintes, des maladies précoce, des médicaments, des '
                                                  'traitements antérieurs et des résultats présents sont '
                                                  'discutés. Une enquête aide à déterminer si un diagnostic '
                                                  "supplémentaire est nécessaire et si l'acupuncture semble "
                                                  'médicalement représentative.'),
                                                 ('Exécution du traitement',
                                                  "Après l'éducation et le consentement, les points "
                                                  'appropriés sont sélectionnés individuellement. '
                                                  "l'acupuncture spécialisée utilise des nœuds stériles. la "
                                                  'durée et la fréquence ne sont pas fixées par étape.')],
                                      'anwendung_h': 'Possibles applications médicales',
                                      'anwendung': ['Pour certaines formes de douleur chronique, comme '
                                                    'certaines douleurs de dos, de cou ou de cou, ainsi que '
                                                    'pour la tension de la tête et la prévention des '
                                                    "migraines, il y a des indices d'un avantage possible. "
                                                    'la force et la sécurité des preuves diffèrent selon '
                                                    "l'image de l'inconfort.",
                                                    "Si l'acupuncture est utile dans un cas particulier, il "
                                                    "ne peut être jugé qu'après ordonnance médicale. Un "
                                                    'succès du traitement ne peut pas être prévu ou '
                                                    'garanti.'],
                                      'anwendung_note': ('Complémentaire, non remplaçant',
                                                         "L'acupuncture ne remplace pas les diagnostics ou "
                                                         'traitements de direction nécessaires et ne doit '
                                                         'pas les retarder.'),
                                      'prep_h': 'Avant et après le traitement',
                                      'prep': [('Préparation à la date',
                                                ['Donner les diagnostics actuels, les résultats et les '
                                                 'médicaments complètement.',
                                                 'Rapporter la tendance à la saignement, les médicaments '
                                                 'antidépresseurs, la grossesse, les infections ou les '
                                                 'problèmes circulatoires.',
                                                 "En cas d'incertitude sur la préparation personnelle, "
                                                 "demandez à l'avance la pratique."]),
                                               ('Comportement après le traitement',
                                                ['Attention aux plaintes inhabituellement fortes ou '
                                                 'persistantes.',
                                                 'En cas de défaillance, il faut d’abord s’asseoir ou se '
                                                 'coucher et ne pas participer immédiatement au trafic '
                                                 'routier.',
                                                 'En cas de souffrance respiratoire, de douleur dans le '
                                                 "sein, de signes de gonflement ou d'une sensation grave de "
                                                 "maladie, demandez immédiatement l'aide médicale."])],
                                      'risk_h': 'Effets secondaires et risques possibles',
                                      'risks': [('Plus fréquemment et souvent temporairement',
                                                 'Il est possible que la douleur dans le lieu '
                                                 "d'accouchement, de petites saignements, des saignements "
                                                 'sanguins, de la fatigue, de la vertigine ou des réactions '
                                                 'circulatoires.'),
                                                ('Rares mais sérieux',
                                                 "En cas d'exécution inappropriée, des infections peuvent "
                                                 'survenir ainsi que des blessures des nerfs, des vaisseaux '
                                                 'ou des organes. respiration ou douleur dans la poitrine '
                                                 'après un traitement doivent être immédiatement '
                                                 'clarifiées.')],
                                      'contra_h': 'Contra-annonces et prudence particulière',
                                      'contra': ['Un examen de risque-benefit individuel est '
                                                 'particulièrement important pour les troubles de la '
                                                 'coagulation sanguine, les médicaments antidépresseurs, les '
                                                 'infections aiguës, les changements de peau dans le domaine '
                                                 "du traitement, la grossesse, l'instabilité circulaire "
                                                 'éclatée ou les maladies fondamentales graves.',
                                                 "Les signes d'alerte aiguë, les troubles en croissance "
                                                 'rapide ou les nouveaux défauts neurologiques sont des '
                                                 'indications médicales immédiates.'],
                                      'contra_note': ('En cas d’urgence',
                                                      'En cas de plainte menacée par la vie, appelez-vous '
                                                      '112Pour les plaintes urgentes et non menacées par la '
                                                      'vie, le service de préparation médicale est 116117 '
                                                      'accessible .'),
                                      'evidence_h': 'Les frontières scientifiques',
                                      'evidence': 'Les études démontrent des résultats différents selon la '
                                                  "maladie. Comparé à l'uponction lumineuse, les différences "
                                                  "sont partiellement petites. Cela ne permet pas d'obtenir "
                                                  'une efficacité générale ni un bénéfice personnel sûr. Les '
                                                  'concepts traditionnels de TCM ne peuvent pas être '
                                                  "équivalents aux mécanismes d'action scientifiquement "
                                                  'confirmés.',
                                      'faqs': [('L’acupuncture est-elle adaptée à tout type de douleur ?',
                                                'Non. la douleur peut avoir des causes différentes. Avant un '
                                                'traitement supplémentaire, le diagnostic, les signes '
                                                "d'alerte et les alternatives possibles doivent être prises "
                                                'en compte.'),
                                               ('L’acupuncture est-elle garantie ?',
                                                'Pour les plaintes sélectionnées, il y a des indications '
                                                "d'un avantage possible, mais aucune garantie de succès."),
                                               ('Combien de dates sont nécessaires ?',
                                                "Un chiffre fixé n'est pas sérieux sans évaluation "
                                                'personnelle. la portée et le déroulement sont discutés '
                                                'individuellement.'),
                                               ('Puis-je arrêter les médicaments ?',
                                                'Les médicaments prescrits ne doivent pas être modifiés ou '
                                                'suspendus indépendamment.')],
                                      'closing': "Ces informations servent à l'orientation générale. ils ne "
                                                 "remplacent pas l'examen médical, le diagnostic ou la "
                                                 'recommandation de traitement individuelle. Pour les '
                                                 'nouvelles plaintes, graves ou inexplicables, une '
                                                 'déclaration médicale personnelle est nécessaire.'},
              'integrative-onkologie.html': {'nav': 'Oncologie intégrative',
                                             'subtitle': "accompagnement dans l'oncologie",
                                             'card': 'accompagnement supplémentaire pendant et après une '
                                                     "maladie cancéreuse, conformément à l'oncologie.",
                                             'title': 'Oncologie intégrative à Baden-Baden | Dr. Muhle',
                                             'desc': 'Assistance médicale complémentaire en cas de cancer '
                                                     'Baden-BadenQualité de vie, nutrition et vérification '
                                                     "de sécurité, toujours coordonnée avec l'équipe "
                                                     'oncologique.',
                                             'h1': 'Oncologie intégrative en Baden-Baden',
                                             'lede': "L'accompagnement complémentaire prend en considération "
                                                     "les inconvénients et la qualité de vie. il n'est "
                                                     'jamais une alternative au traitement oncologique.',
                                             'kurz': [('accompagnement supplémentaire',
                                                       'Les objectifs possibles sont la gestion des '
                                                       'troubles, le soutien dans la vie quotidienne et la '
                                                       'qualité de vie, en fonction du type de cancer et de '
                                                       'la phase de traitement.'),
                                                      ('Aucune alternative',
                                                       'Les procédures destinées à remplacer un traitement '
                                                       'oncologique efficace peuvent aggraver les chances de '
                                                       'guérison ou de réduction des tumeurs ne sont pas '
                                                       'promises.'),
                                                      ("Compatible avec l'oncologie",
                                                       'Toute mesure complémentaire, y compris les produits '
                                                       'librement vendus et les vitamines hautes doses, est '
                                                       "préalablement coordonnée avec l'équipe "
                                                       'oncologique.')],
                                             'ablauf_h': 'Vote et ordonnance médicale',
                                             'ablauf': [('Le traitement oncologique reste crucial',
                                                         'Le diagnostic, le plan thérapeutique et les '
                                                         'contrôles de cours appartiennent aux mains de '
                                                         "l'équipe oncologique traitant. découvertes, "
                                                         'médicaments, rayonnement, opérations et problèmes '
                                                         'actuels doivent être connus pour une consultation '
                                                         'complémentaire.'),
                                                        ('Vérification de sécurité conjointe',
                                                         'Chaque mesure complémentaire doit être coordonnée '
                                                         "avec l'oncologie traitante avant le début. Cela "
                                                         "s'applique également aux produits librement "
                                                         'vendus, aux médicaments végétaux, aux vitamines '
                                                         'hautes doses et aux régimes alimentaires '
                                                         'spéciaux.')],
                                             'anwendung_h': 'Objectifs de soutien possibles',
                                             'anwendung': ['Selon la situation, les mesures de soutien '
                                                           'peuvent être ciblées pour mieux identifier les '
                                                           'symptômes et les effets secondaires, adapter '
                                                           "l'exercice et la nutrition ou aider à faire face "
                                                           'aux stress.',
                                                           'Ces objectifs concernent les soins de soutien et '
                                                           'la qualité de vie. ils ne permettent pas de '
                                                           'déclaration sur la croissance tumorale, la '
                                                           'guérison ou la durée de survie.'],
                                             'anwendung_note': ('Décision individuelle',
                                                                'Une action complémentaire bien conçue peut '
                                                                'également être inappropriée. les avantages, '
                                                                'les risques, les efforts et les '
                                                                'interactions possibles doivent être '
                                                                'équilibrés pour la situation concrète.'),
                                             'prep_h': 'Apporter à la conversation',
                                             'prep': [('Documents',
                                                       ['Les lettres actuelles du médecin et le plan de '
                                                        'thérapie oncologique.',
                                                        'Liste complète des médicaments, y compris les '
                                                        'médicaments de besoin.',
                                                        'Liste de tous les compléments alimentaires et les '
                                                        'produits végétaux.']),
                                                      ('Questions qui aident',
                                                       ['Quels sont les problèmes les plus touchés dans la '
                                                        'vie quotidienne ?',
                                                        'Quels objectifs sont réalistes et personnels '
                                                        'importants?',
                                                        'Quelles mesures ont déjà été discutées avec '
                                                        "l'équipe oncologique?"])],
                                             'risk_h': 'Interactions et risques spéciaux',
                                             'risks': [('Les médicaments contre le cancer et autres '
                                                        'thérapies',
                                                        'Les ingrédients végétaux, les suppléments '
                                                        'alimentaires ou les vitamines élevés peuvent '
                                                        "affecter l'absorption, la dégradation ou l'effet "
                                                        'des médicaments cancéreux. Certains produits '
                                                        'peuvent également modifier les risques de '
                                                        "saignement, les valeurs du foie ou l'effet d'une "
                                                        'radiation.'),
                                                       ('« Naturellement » ne signifie pas sans risque',
                                                        'La composition et la dose peuvent varier. '
                                                        'contaminations, effets secondaires et interactions '
                                                        "sont possibles. Un produit n'est pas sûr seul parce "
                                                        "qu'il est végétal ou librement vendu.")],
                                             'contra_h': "Limites de sécurité et signes d'alerte",
                                             'contra': ['Une mesure complémentaire peut être inappropriée '
                                                        'pour les dysfonctionnements des organes, les '
                                                        "changements dans le sang, l'augmentation du risque "
                                                        'de saignement, les infections ou autour des '
                                                        'opérations.',
                                                        'La fièvre pendant le traitement du cancer, '
                                                        "l'insuffisance respiratoire, la douleur dans le "
                                                        'sein, le trouble de la conscience, le sang fort, la '
                                                        'nouvelle flambée, une faiblesse éclatante ou une '
                                                        'détérioration rapide nécessitent une assistance '
                                                        'médicale immédiate.'],
                                             'contra_note': ('Le cancer ne change jamais de façon autonome',
                                                             'Une opération prescrite, une radiation ou une '
                                                             'thérapie contre le cancer médicamenteuse ne '
                                                             'doivent pas être suspendues, retardées ou '
                                                             "modifiées en raison d'une procédure "
                                                             'complémentaire. 112.'),
                                             'evidence_h': 'Evidence scientifique et limites',
                                             'evidence': 'Les données diffèrent considérablement selon la '
                                                         "procédure et l'objectif du traitement. Pour chaque "
                                                         'action de soutien, des recommandations ou des '
                                                         "indications peuvent exister. Cela n'a pas "
                                                         "d'efficacité générale contre le cancer. Les "
                                                         'déclarations doivent toujours être liées à la '
                                                         'mesure concrète, la maladie et la phase de '
                                                         'traitement.',
                                             'faqs': [('Est-ce que l’accompagnement peut remplacer mon '
                                                       'cancer ?',
                                                       'Elle ne doit pas remplacer ou retarder le diagnostic '
                                                       'ou le traitement oncologique nécessaires.'),
                                                      ('Les suppléments alimentaires sont-ils sans danger '
                                                       'pendant la thérapie?',
                                                       'Non. Les produits librement vendus peuvent également '
                                                       'avoir des effets secondaires et interactifs. '
                                                       "l'équipe oncologique devrait les vérifier à "
                                                       "l'avance."),
                                                      ('Est-ce que mon système immunitaire est activé contre '
                                                       'le tumor ?',
                                                       'Le système immunitaire et les thérapies modernes '
                                                       'contre le cancer sont complexes; les déclarations '
                                                       'chargées doivent se référer à une mesure concrète, '
                                                       'vérifiée.'),
                                                      ('Que dois-je apporter à la conversation ?',
                                                       'Les lettres médicales actuelles, le plan '
                                                       "thérapeutique, la liste des médicaments ainsi qu'une "
                                                       'liste de tous les compléments alimentaires et les '
                                                       "produits végétaux aident à l'examen de sécurité.")],
                                             'closing': 'Ces informations ne sont pas des conseils '
                                                        "individuels pour le cancer. l'accompagnement "
                                                        'complémentaire ne remplacera ou ne retarde jamais '
                                                        'un diagnostic oncologique nécessaire ou un '
                                                        'traitement orienté. Toutes les mesures doivent être '
                                                        "coordonnées avec l'oncologie traitant."}},
 'kontakt.sprachen_platzhalter': 'Langues parlées en consultation',
 'kontakt.barriere_platzhalter': 'Accès, étage, ascenseur : informations à compléter',
 'bild.platzhalter': 'Emplacement de l’image : {motiv}',
 'team.name_platzhalter': 'Nom de la collaboratrice',
 'team.rolle_platzhalter': 'Fonction, par exemple accueil et rendez-vous',
 'flug.ame_platzhalter': 'Numéro et champ de l’agrément',
 'flug.datum_platzhalter': 'MM/AAAA',
 'quellen.ernaehrungsmedizin.html': ('NCCIH : cures détox et de purification', 'DGE : régimes détox'),
 'quellen.hormonmedizin.html': ('AWMF : recommandations S3 sur la périménopause et la postménopause', 'ACOG : hormonothérapie bio-identique en préparation magistrale', 'NICE : recommandations sur la ménopause'),
 'quellen.schmerzmedizin.html': ('AWMF et DEGAM : douleur chronique', 'NICE : recommandations sur la douleur chronique', 'WHO : douleur chronique'),
 'quellen.osteopathie.html': ('NCCIH : manipulations vertébrales et sécurité', 'NCCIH : approches complémentaires chez l’enfant'),
 'quellen.akupunktur-tcm.html': ('NCCIH : efficacité et sécurité de l’acupuncture', 'NCCIH : médecine traditionnelle chinoise'),
 'quellen.integrative-onkologie.html': ('Krebsinformationsdienst : médecines complémentaires et alternatives en cancérologie', 'Leitlinienprogramm Onkologie : médecine complémentaire', 'Krebsinformationsdienst : compléments alimentaires et cancer')}
