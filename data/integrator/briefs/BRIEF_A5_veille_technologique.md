# Brief A5 — Veille technologique complète : érosion et protection côtières

Date : 2026-12-09 · Branche A5 · Tâche : **recenser toutes les technologies, nouvelles et annonces, disponibles ou à venir, dans le domaine de l'érosion et de la protection côtières.**

## Contexte commun (identique dans tous les briefs)

**Projet :** érosion et submersion côtières aux Îles-de-la-Madeleine (Québec). Défi de design et de modélisation : protéger la côte **en se servant de la nature**, c'est-à-dire en remettant en marche le cycle naturel du sable (mer → plage → dune → retour à la plage en tempête) au lieu de le bloquer.

**Ce qui est déjà connu (à vérifier, pas à recopier) :**
- Recharges réalisées : La Grave (gravier, 2021, environ 75 000 t sur 640 m) ; Cap-aux-Meules (gravier sur noyau de grès local, 2022) ; Pointe-aux-Loups, route 199 (sable dragué dans le chenal de la Grande Entrée, plus d'un kilomètre, 37,3 M$ annoncés en 2023) ; recharges annuelles le long de la route 199 avec du sable de dragage portuaire.
- À venir : La Martinique, route 199, environ 2 km (tubes en géotextile, enrochements, recharge, reprofilage de dune, clôtures à sable), début prévu d'ici l'automne 2026.
- Un mémoire de l'UQAR (2025) conclut que les recharges peuvent être efficaces au Québec, mais que l'absence d'état de référence et le manque de suivi après les travaux limitent leur évaluation.
- Les bilans gouvernementaux publient des montants engagés, pas des dépenses réelles ni des résultats mesurés.

**Idée de design à tester (hypothèse, pas conclusion) :** un dépôt unique et plus gros placé en amont de la dérive littorale (« moteur de sable »), combiné à des clôtures à sable et à la végétalisation des dunes pour capter le sable que le vent pousse aujourd'hui sur la route 199. Source de sable : le dragage déjà nécessaire des ports et chenaux.

**Organisation :** plusieurs branches indépendantes (A0, A1, …) travaillent en parallèle sans se voir. Chacune a sa propre tâche. A0 intègre et vérifie. Les résultats de chaque branche sont gardés tels quels.

## Règles de travail (obligatoires)

1. **Aucune invention.** Une valeur introuvable s'écrit « introuvable » et va au registre des lacunes. Ne jamais estimer de mémoire.
2. **Chaque valeur chiffrée** porte : unité, source (titre, auteur ou organisme, année, URL ou DOI), page ou tableau, date de consultation, et un niveau de preuve : **A** (document officiel, données d'un organisme public, revue à comité de lecture), **B** (rapport technique, mémoire ou thèse, document municipal), **C** (média, site commercial, témoignage).
3. **Séparer faits et interprétations.** Annoncé n'est pas réalisé ; engagé n'est pas dépensé ; prévu n'est pas construit. Toujours préciser lequel.
4. **Plages** (min / central / max) pour toute valeur destinée au modèle, avec le contexte d'origine.
5. **Conflits entre sources :** les garder tous les deux, avec leurs sources, dans le registre des conflits.
6. **Aucun nom d'outil d'IA** dans les fichiers livrés. Si une attribution est nécessaire, utiliser l'étiquette de branche.
7. **Droits d'auteur :** citations de moins de 15 mots, une par source ; sinon paraphrase. Les images ne sont pas recopiées : on donne leur lien, leur date et leur source.
8. **Ne contacter personne.** Lister seulement les organismes et la donnée à leur demander.
9. **Livraison :** un dossier `Iles_<branche>/` zippé, avec un `README.md` de provenance, les fichiers de données (CSV en UTF-8, séparateur virgule, une ligne d'en-tête), un `lacunes.md` et un `conflits.md`, plus une synthèse de 2 pages maximum (`synthese.md`).

## Ta tâche

Faire un balayage **le plus large possible**, dans le monde entier, des technologies et nouveautés touchant l'érosion et la submersion côtières, de 2020 à aujourd'hui, plus tout ce qui est annoncé pour les prochaines années. Couvrir au minimum les familles suivantes, et en ajouter si tu en trouves d'autres :

1. **Mesure et surveillance** : drones et photogrammétrie, LiDAR aéroporté et terrestre, extraction automatique de la ligne de rivage par satellite (par exemple CoastSat), caméras vidéo fixes (systèmes de type Argus) et suivi citoyen par photos (type CoastSnap), capteurs de vagues et de pression à bas coût, bouées, radar côtier, bathymétrie par satellite.
2. **Intelligence artificielle et modélisation** : apprentissage automatique pour détecter la ligne de rivage, prévoir l'érosion ou la submersion, jumeaux numériques côtiers, modèles morphodynamiques (XBeach, Delft3D, modèles de ligne de rivage) et leurs nouveautés, systèmes d'alerte de tempête.
3. **Solutions qui se servent de la nature** : gros dépôts de sable laissés à la dérive, recharges d'avant-côte, reconstruction et végétalisation de dunes, clôtures à sable, marais et herbiers (zostère), récifs d'huîtres ou de moules, varech, « rivages vivants », récifs artificiels imprimés en 3D, plages de galets dynamiques.
4. **Matériaux et ouvrages nouveaux** : biocimentation (précipitation de calcite par des bactéries) pour stabiliser le sable, géotextiles et tubes de sable, blocs à faible carbone, brise-lames flottants ou submergés, ouvrages combinés à des récupérateurs d'énergie des vagues, sable de verre recyclé, réutilisation des sédiments de dragage.
5. **Climats froids et glace** : technologies ou études sur le pied de glace, la glace de mer et leur rôle protecteur, ouvrages adaptés au gel-dégel, retours d'expérience nordiques (Canada atlantique, Arctique, Baltique, Alaska).
6. **Gestion, finance et politique** : retrait planifié et ses outils, assurance paramétrique, obligations bleues ou vertes pour la côte, crédits carbone bleu, plateformes de données ouvertes, cadres réglementaires récents favorables aux solutions naturelles.
7. **À venir** : projets pilotes annoncés, brevets récents, appels à projets, programmes de recherche financés, conférences et publications attendues (2026–2028), entreprises en démarrage du domaine.

Pour chaque élément, indiquer :
- nom, famille, description en deux phrases ;
- **maturité** : recherche / prototype / pilote / commercial, et niveau de maturité technologique (TRL 1 à 9) s'il est donné ou défendable avec une source ;
- lieux de déploiement, date de la nouvelle ou de la publication, organisme ou entreprise ;
- coûts publiés, performance mesurée (pas seulement promise) ;
- **pertinence pour les Îles-de-la-Madeleine** : sable et galets, vagues, glace, éloignement et transport, coût ; note de 0 à 3 avec une phrase de justification ;
- niveau de preuve A, B ou C de la source.

**Séparer l'annonce de la preuve.** Une nouvelle d'entreprise ou un communiqué est de niveau C tant qu'aucune mesure indépendante n'existe. Le dire explicitement.

## Livrables

- `L5_catalogue_technologies.csv` : une ligne par technologie ou nouveauté, avec tous les champs ci-dessus.
- `L5_a_venir.csv` : calendrier des pilotes, appels, conférences et publications annoncés (date, quoi, qui, lien).
- `L5_pertinence_iles.md` : les 15 éléments les plus pertinents pour les Îles, classés, avec ce qu'il faudrait vérifier avant d'y croire.
- `L5_hype_vs_preuve.md` : les technologies très médiatisées dont la performance n'est pas démontrée, avec ce qui manque.
- `lacunes.md`, `conflits.md`, `synthese.md`, `README.md`.

## Critères d'acceptation

- Les sept familles sont toutes couvertes, ou l'absence de résultat est expliquée.
- Chaque élément a une date et une source ; aucun élément sans lien vérifiable.
- La maturité et le niveau de preuve sont donnés pour chaque élément ; aucune performance n'est rapportée sans dire si elle est mesurée ou annoncée.
