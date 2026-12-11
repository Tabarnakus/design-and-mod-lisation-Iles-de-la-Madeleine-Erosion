# Brief A4 — Solutions qui se servent de la nature, sable disponible et cadre légal

Date : 2026-12-09 · Branche A4 · Tâche : **ce qui a marché ailleurs en laissant la nature travailler, combien ça coûte, et si le sable et les règles le permettent aux Îles.**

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

1. **Cas analogues** de gros dépôts de sable laissés à la dérive (« moteur de sable » ou « mega-nourishment ») : Zandmotor (Pays-Bas, 2011), Bacton–Walcott (Angleterre, 2019) et tout autre cas documenté (États-Unis, Danemark, Allemagne, Australie). Pour chacun : volume, longueur influencée, coût total et par m³, durée de vie prévue et observée, comportement réel (étalement, points d'érosion), effets écologiques, conditions de vagues et de marée.
2. **Climats froids et glace** : retours d'expérience de recharges, de dunes reconstruites et de clôtures à sable dans des milieux avec glace de mer (Canada atlantique, Grands Lacs, Baltique, Alaska, Scandinavie).
3. **Dunes et végétation** : efficacité des clôtures à sable et de la plantation d'ammophile (taux de captage, coûts, durée de vie), espèces indigènes des Îles, contraintes de protection des milieux dunaires.
4. **Gravier contre roc** : comportement des cordons de galets rechargés contre l'enrochement (performance, entretien, effets sur la plage voisine).
5. **Sable de dragage aux Îles** : volumes dragués par an (ports, chenal de la Grande Entrée, marinas), qualité et contamination, qui drague (fédéral, provincial, municipal), coût du dragage et du transport, destination actuelle du sable.
6. **Cadre légal** : règles actuelles sur l'utilisation des sédiments de dragage pour recharger des plages au Québec et au fédéral ; autorisations nécessaires (évaluation environnementale, décrets de soustraction, Pêches et Océans) ; délais observés sur des projets réels des Îles.
7. **Financement** : programmes admissibles (Cadre pour la prévention de sinistres, Plan pour une économie verte, programmes fédéraux d'adaptation), taux, plafonds, échéances.

## Livrables

- `L4_cas_analogues.csv` (une ligne par cas, avec les champs ci-dessus) et `L4_cas_analogues.md` (leçons, limites de transposition).
- `L4_froid_glace.md`, `L4_dunes_vegetation.csv`, `L4_gravier_vs_roc.md`.
- `L4_sable_dragage.csv` (site, volume annuel, qualité, coût, destination).
- `L4_cadre_legal.md`, `L4_financement.csv`.
- `L4_couts_unitaires.csv` : coûts par m³ ou par mètre, avec année et pays, convertis en dollars canadiens d'une même année de référence (indiquer le taux et l'indice utilisés).
- `lacunes.md`, `conflits.md`, `synthese.md`, `README.md`.

## Critères d'acceptation

- Pour chaque cas analogue : au moins une source de niveau A ou B sur le comportement observé, pas seulement sur l'annonce.
- Les limites de transposition aux Îles (vagues, marée, glace, granulométrie) sont écrites pour chaque cas.
- Le statut légal actuel de la recharge avec sable de dragage au Québec est tranché ou déclaré incertain, avec sources.
