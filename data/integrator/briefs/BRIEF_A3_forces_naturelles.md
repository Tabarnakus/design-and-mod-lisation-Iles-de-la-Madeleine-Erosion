# Brief A3 — Les forces naturelles : vagues, dérive, vent, glace, niveau de la mer

Date : 2026-12-09 · Branche A3 · Tâche : **chiffrer les forces qui déplacent le sable autour des Îles, cellule par cellule.**

## Contexte commun (identique dans les cinq briefs)

**Projet :** érosion et submersion côtières aux Îles-de-la-Madeleine (Québec). Défi de design et de modélisation : protéger la côte **en se servant de la nature**, c'est-à-dire en remettant en marche le cycle naturel du sable (mer → plage → dune → retour à la plage en tempête) au lieu de le bloquer.

**Ce qui est déjà connu (à vérifier, pas à recopier) :**
- Recharges réalisées : La Grave (gravier, 2021, environ 75 000 t sur 640 m) ; Cap-aux-Meules (gravier sur noyau de grès local, 2022) ; Pointe-aux-Loups, route 199 (sable dragué dans le chenal de la Grande Entrée, plus d'un kilomètre, 37,3 M$ annoncés en 2023) ; recharges annuelles le long de la route 199 avec du sable de dragage portuaire.
- À venir : La Martinique, route 199, environ 2 km (tubes en géotextile, enrochements, recharge, reprofilage de dune, clôtures à sable), début prévu d'ici l'automne 2026.
- Un mémoire de l'UQAR (2025) conclut que les recharges peuvent être efficaces au Québec, mais que l'absence d'état de référence et le manque de suivi après les travaux limitent leur évaluation.
- Les bilans gouvernementaux publient des montants engagés, pas des dépenses réelles ni des résultats mesurés.

**Idée de design à tester (hypothèse, pas conclusion) :** un dépôt unique et plus gros placé en amont de la dérive littorale (« moteur de sable »), combiné à des clôtures à sable et à la végétalisation des dunes pour capter le sable que le vent pousse aujourd'hui sur la route 199. Source de sable : le dragage déjà nécessaire des ports et chenaux.

**Organisation :** cinq branches indépendantes (A0 à A4) travaillent en parallèle sans se voir. Chacune a sa propre tâche. A0 intègre et vérifie. Les résultats de chaque branche sont gardés tels quels.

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

Rassembler les données physiques nécessaires à un bilan de sable par cellule de côte :

1. **Cellules sédimentaires** : découpage existant de la côte des Îles en cellules ou segments (UQAR, Ouranos, ministère), limites, type de côte (plage sableuse, cordon de galets, falaise de grès, dune).
2. **Vagues** : hauteur, période et surtout **direction** (rose des vagues) par secteur ; part des vagues arrivant avec un angle supérieur à 45° par rapport à l'orientation de la côte ; tempêtes de référence (dont Fiona 2022). Sources : bouées et modèles de Pêches et Océans Canada, réanalyses, études UQAR.
3. **Dérive littorale** : direction et taux (m³/an) par cellule, mesurés ou modélisés, avec méthode ; points de divergence et de convergence ; sources et puits de sable.
4. **Vent et transport éolien** : régime des vents (station de l'aéroport des Îles ou autre), directions dominantes et saisons ; ensablement de la route 199 (volumes enlevés par an si publiés) ; taux de croissance des dunes.
5. **Glace** : durée du couvert de glace et du pied de glace, tendance historique, projections.
6. **Niveaux d'eau** : marée, surcotes de tempête, niveau marin relatif actuel et projeté (avec affaissement du sol), scénarios régionaux.
7. **Sédiments** : granulométrie des plages et des fonds par site ; granulométrie des sables dragués (ports, chenal de la Grande Entrée).
8. **Taux de recul historique** de la ligne de rivage par segment (séries UQAR) et marges projetées.

## Livrables

- `L3_cellules.csv`, `L3_vagues.csv` (par secteur : statistiques et rose des vagues), `L3_derive.csv`, `L3_vent.csv`, `L3_glace.csv`, `L3_niveaux.csv`, `L3_granulometrie.csv`, `L3_recul_historique.csv`.
- `L3_parametres_modele.csv` : pour chaque paramètre physique utile au modèle, min / central / max, unité, source, niveau de preuve.
- `lacunes.md`, `conflits.md`, `synthese.md`, `README.md`.

## Critères d'acceptation

- Pour chaque cellule retenue : direction et ordre de grandeur de la dérive, ou « introuvable » explicite.
- La part des vagues à angle élevé est donnée ou déclarée introuvable pour chaque secteur (elle conditionne le risque de points d'érosion aux extrémités d'un gros dépôt).
- Toutes les séries temporelles indiquent leur période et leur station.
