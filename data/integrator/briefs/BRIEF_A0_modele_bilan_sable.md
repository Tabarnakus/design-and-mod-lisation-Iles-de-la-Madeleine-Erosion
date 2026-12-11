# Brief A0 — Modèle du bilan de sable, intégration et vérification

Date : 2026-12-09 · Branche A0 · Tâche : **bâtir le modèle fermé du bilan de sable et vérifier les livrables des autres branches.**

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

1. **Modèle de bilan de sable par cellule** : stocks (plage, dune, avant-côte), flux entrants (dérive amont, apport éolien, dépôts de dragage), flux sortants (dérive aval, pertes vers le large en tempête, sable soufflé sur la route et retiré). Bilan fermé à chaque pas de temps, aucune création ni perte non expliquée.
2. **Modèle de ligne de rivage** (« one-line » ou équivalent) pour simuler l'étalement d'un gros dépôt selon le climat de vagues de chaque cellule, y compris le cas des vagues à angle élevé (points d'érosion aux extrémités).
3. **Scénarios** : statu quo ; recharges répétées actuelles ; dépôt unique en amont de la dérive ; dépôt plus clôtures à sable et végétalisation ; enrochement ; variantes de niveau marin et de glace.
4. **Critères pass/fail** (à chiffrer avec les données) : années sans nouvelle recharge ; coût par mètre de côte et par année de protection ; fraction du sable gardée dans la cellule ; aucun point d'érosion créé hors de la zone ; largeur de plage minimale devant les infrastructures.
5. **Calibration et validation** sur les mesures avant/après de la branche A2 (Pointe-aux-Loups, La Grave) et sur les plages témoins.
6. **Vérification croisée** : contrôle au hasard d'au moins 10 % des sources de chaque branche ; tout écart est documenté.
7. **Livrable final** : papier de design et de modélisation et dépôt public (code, données, tests, DOI), comme pour les projets précédents.

## Livrables intermédiaires

- `A0_structure_modele.md` (avant réception des données).
- `A0_revue_A1_A4.md` (vérifications et décisions après réception).
- Code, résultats, figures et tests de non-régression.

## Critères d'acceptation

- Le bilan de sable se ferme à la précision machine.
- Le modèle reproduit les mesures avant/après d'au moins un site rechargé dans les erreurs de mesure, ou l'écart est expliqué.
- Chaque paramètre a une source ou est déclaré non contraint, avec une plage large.
