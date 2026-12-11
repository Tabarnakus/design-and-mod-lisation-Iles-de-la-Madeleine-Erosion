# Brief A2 — Mesurer la côte avec des images datées

Date : 2026-12-09 · Branche A2 · Tâche : **mesurer nous-mêmes ce que les recharges ont donné, à partir d'images aériennes et satellites datées.**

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

1. **Recenser les sources d'images** couvrant les Îles-de-la-Madeleine, avec leur résolution, leurs dates disponibles, leur licence et leur accès : orthophotos du gouvernement du Québec, photographies aériennes historiques, imagerie historique de Google Earth, Sentinel-2, Landsat, levés LiDAR (Données Québec, Forêt ouverte ou autres), imagerie Planet si accessible publiquement, images publiées par la Municipalité et par le ministère des Transports.
2. **Pour chaque site d'intervention** (au minimum La Grave, Cap-aux-Meules, Pointe-aux-Loups, La Martinique) **et pour au moins deux plages témoins sans intervention** de même exposition : choisir des transects perpendiculaires à la côte (espacement constant, par exemple 25 m), et mesurer pour chaque date disponible la position de la ligne de rivage et, si possible, la largeur de plage sèche et la position du pied de dune.
3. **Méthode reproductible :** indiquer pour chaque mesure l'image (source, date, heure si connue), l'indicateur de ligne de rivage utilisé (ligne de végétation, limite de la plage mouillée, pied de dune), l'erreur de géoréférencement et l'erreur de mesure estimées. Ne pas mélanger des indicateurs différents dans une même série.
4. **Avant / après :** pour chaque recharge, la position la plus proche avant travaux, juste après, puis à chaque date ultérieure. Ne rien conclure quand l'erreur dépasse le changement mesuré.

## Livrables

- `L2_sources_images.csv` (source, couverture, résolution, dates, licence, lien d'accès).
- `L2_transects.csv` (identifiant, site, coordonnées de début et de fin, orientation).
- `L2_mesures.csv` (transect, date, indicateur, distance à une ligne de base fixe en m, erreur en m, source de l'image).
- `L2_avant_apres.md` : par site, tableau des distances avant et après chaque recharge, avec erreurs, et liens vers les images utilisées.
- `lacunes.md`, `conflits.md`, `synthese.md`, `README.md` (avec la méthode complète, pour qu'un tiers refasse les mesures).

## Critères d'acceptation

- Au moins deux plages témoins mesurées avec la même méthode que les sites rechargés.
- Chaque mesure a une erreur estimée ; aucune tendance annoncée sous le seuil d'erreur.
- Aucune image recopiée dans les livrables : liens et références seulement.
